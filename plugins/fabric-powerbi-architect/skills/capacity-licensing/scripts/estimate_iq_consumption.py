#!/usr/bin/env python3
"""Estimate daily Fabric capacity unit (CU) consumption of data agents, operations agents,
planning sessions and graph, and compare it with an F SKU's daily CU budget.

Usage:
  python3 estimate_iq_consumption.py --sku F64 \
      [--data-agent-questions 500 --da-input-tokens 2000 --da-cached-tokens 0 --da-output-tokens 500] \
      [--operations-agents 2 --ops-hours 24 --ops-conditions 20 --ops-input-tokens 3000 --ops-output-tokens 800] \
      [--planners 3 --stakeholders 20 --viewers 50] \
      [--graph-uptime-hours 2]

Rates come from iq_consumption_rates.json (Microsoft Learn, checked on the date in the file).
Token counts per request are inputs, not facts: measure them on a pilot. The defaults for the
data agent (2,000 input and 500 output tokens) are Microsoft's own worked example.

Not included, measure separately in the Capacity Metrics app:
  * the SQL, DAX or KQL each agent generates, billed to the engine that runs it
  * eventhouse queries that operations agent rules run every five minutes
  * ontology AI reasoning (dynamic) and ontology child item usage
  * Copilot in Fabric while configuring agents, OneLake storage, Power Automate licensing
Background operations are smoothed over 24 hours, so the daily total is the useful comparison.
This is a sizing input, not a price: multiply by the customer's quoted F SKU price yourself.
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


def token_cu_seconds(rate, n_in, n_cached, n_out):
    return (n_in * rate["cu_seconds_per_1000_input_tokens"]
            + n_cached * rate["cu_seconds_per_1000_cached_input_tokens"]
            + n_out * rate["cu_seconds_per_1000_output_tokens"]) / 1000.0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sku", required=True, help="F SKU to compare against, for example F64")
    ap.add_argument("--data-agent-questions", type=int, default=0, help="questions per day across all data agents")
    ap.add_argument("--da-input-tokens", type=int, default=2000, help="input tokens per question (instructions, examples, history count)")
    ap.add_argument("--da-cached-tokens", type=int, default=0, help="cached input tokens per question")
    ap.add_argument("--da-output-tokens", type=int, default=500)
    ap.add_argument("--operations-agents", type=int, default=0, help="operations agents started")
    ap.add_argument("--ops-hours", type=float, default=24.0, help="hours per day each agent runs")
    ap.add_argument("--ops-conditions", type=int, default=0, help="conditions met per day across all agents")
    ap.add_argument("--ops-input-tokens", type=int, default=0, help="input tokens per condition met (measure on a pilot)")
    ap.add_argument("--ops-cached-tokens", type=int, default=0)
    ap.add_argument("--ops-output-tokens", type=int, default=0)
    ap.add_argument("--planners", type=int, default=0, help="users with an active Planner session")
    ap.add_argument("--stakeholders", type=int, default=0)
    ap.add_argument("--viewers", type=int, default=0)
    ap.add_argument("--graph-uptime-hours", type=float, default=0.0, help="graph CPU uptime hours per day")
    a = ap.parse_args()

    rates_doc = load("iq_consumption_rates.json")
    r = rates_doc["rates"]
    skus = load("pricing.json")["f_skus"]["capacity_units"]
    if a.sku not in skus:
        ap.error("unknown SKU {}; use one of {}".format(a.sku, ", ".join(skus)))
    budget = skus[a.sku] * 24.0  # CU hours per day
    rows = []

    if a.data_agent_questions:
        per_q = token_cu_seconds(r["data_agent"], a.da_input_tokens, a.da_cached_tokens, a.da_output_tokens)
        rows.append(("Data agent (AI Query)",
                     "{} questions x {:.1f} CU s".format(a.data_agent_questions, per_q),
                     a.data_agent_questions * per_q / 3600.0, r["data_agent"]["source"]))
    if a.operations_agents:
        hrs = min(a.ops_hours, 24.0)
        rate = r["operations_agent_compute"]["cu_hours_per_hour_running"]
        rows.append(("Operations agent compute",
                     "{} agents x {:g} h x {} CU h/h".format(a.operations_agents, hrs, rate),
                     a.operations_agents * hrs * rate, r["operations_agent_compute"]["source"]))
    if a.ops_conditions:
        if not (a.ops_input_tokens or a.ops_output_tokens):
            rows.append(("Operations agent reasoning", "pass --ops-input-tokens and --ops-output-tokens from a pilot",
                         None, r["operations_agent_reasoning"]["source"]))
        else:
            per_c = token_cu_seconds(r["operations_agent_reasoning"], a.ops_input_tokens, a.ops_cached_tokens, a.ops_output_tokens)
            rows.append(("Operations agent reasoning",
                         "{} conditions x {:.1f} CU s".format(a.ops_conditions, per_c),
                         a.ops_conditions * per_c / 3600.0, r["operations_agent_reasoning"]["source"]))
    p = r["planning"]
    for role, n in (("planner", a.planners), ("stakeholder", a.stakeholders), ("viewer", a.viewers)):
        if n:
            per_day = p["cu_hours_per_session"][role] * 24.0 / p["session_hours"]
            rows.append(("Planning {} sessions".format(role),
                         "{} x {} CU h per 730 h session".format(n, p["cu_hours_per_session"][role]),
                         n * per_day, p["source"]))
    if a.graph_uptime_hours:
        g = r["graph"]
        rows.append(("Graph uptime", "{:g} h x {} CU s per s".format(a.graph_uptime_hours, g["cu_seconds_per_second_of_uptime"]),
                     a.graph_uptime_hours * g["cu_seconds_per_second_of_uptime"], g["source"]))

    print("# Fabric IQ and agent consumption estimate")
    print()
    print("{} has {:,.0f} CU hours per day. Rates from Microsoft Learn (checked {}).".format(a.sku, budget, rates_doc["checkedOn"]))
    print()
    print("| Component | Basis | CU hours per day | Share of {} | Source |".format(a.sku))
    print("|---|---|---|---|---|")
    total = 0.0
    for name, basis, cuh, src in rows:
        if cuh is None:
            print("| {} | {} | not estimated | | {} |".format(name, basis, src))
            continue
        total += cuh
        print("| {} | {} | {:,.2f} | {:.1%} | {} |".format(name, basis, cuh, cuh / budget, src))
    print("| **Total estimated** | | **{:,.2f}** | **{:.1%}** | |".format(total, total / budget if budget else 0))
    print()
    if not rows:
        print("Nothing to estimate. Pass at least one workload option; see --help.")
        return
    if total > budget:
        print("Warning: the estimate exceeds the daily CU budget of {}; sustained overload throttles and then"
              " rejects background work. Size up or reduce the workload, then measure.".format(a.sku))
    elif total > 0.8 * budget:
        print("Note: the estimate is above 80 percent of {} before any other workload.".format(a.sku))
    if a.data_agent_questions:
        per_q = token_cu_seconds(r["data_agent"], a.da_input_tokens, a.da_cached_tokens, a.da_output_tokens)
        print("At these token counts, the whole of {} would cover about {:,.0f} data agent questions a day"
              " before any other workload.".format(a.sku, budget * 3600.0 / per_q if per_q else 0))
    if a.planners or a.stakeholders or a.viewers:
        print("Planning: Microsoft suggests about a {:.0%} buffer for other Fabric workloads; F0 bills sessions at {}x.".format(
            p["suggested_buffer_for_other_workloads"], p["f0_multiplier"]))
    print("Not included: generated SQL, DAX and KQL query execution, eventhouse rule queries, ontology AI reasoning,"
          " Copilot in Fabric during configuration, OneLake storage. Measure them on a pilot in the Capacity Metrics app.")
    print("Costs: multiply by the customer's quoted F SKU price; this script does not price capacity.")


if __name__ == "__main__":
    main()
