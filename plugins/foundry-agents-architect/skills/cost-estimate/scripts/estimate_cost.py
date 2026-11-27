#!/usr/bin/env python3
"""Structure a Microsoft Foundry cost estimate and flag every quote-needed line.

Usage:
  python3 estimate_cost.py scenario.json [--price key=value ...] [--json]
  python3 estimate_cost.py --example     # print an example scenario
  python3 estimate_cost.py --keys        # list the price keys this script understands

What it computes, per month:
  - Model token volumes per deployment: requests, input, cached input, output and
    reasoning tokens (reasoning tokens bill as output tokens), including the
    tokens that evaluation judge models consume.
  - Model router routing-fee input tokens.
  - Hosted agent compute in vCPU-hours and GiB-hours from concurrent sessions.
  - Tool meters: Code Interpreter sessions, web and custom search transactions,
    file search vector storage in GB-days.
  - Foundry IQ dedicated search unit hours (replicas x partitions x hours).
  - Content Understanding pages and Application Insights ingestion.
  - Provisioned throughput lines, always marked calculator needed.

Microsoft publishes Foundry rates on pricing pages that vary by region, currency
and agreement, so pricing.json holds only fixed published figures. Every other
rate must come from the Azure pricing calculator or a customer quote, passed with
--price. A line without a rate is reported as QUOTE NEEDED and is excluded from
the priced subtotal; the script never guesses a rate.
"""
import argparse
import json
import os
import re
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_KEY = re.compile(r"^model:([A-Za-z0-9._-]+):(input_1m|cached_input_1m|output_1m)$")

EXAMPLE = {
    "name": "Contoso claims assistant",
    "region": "<region>",
    "deployments": [
        {"deployment": "chat-main", "model": "<model from the catalog>",
         "deployment_type": "GlobalStandard",
         "interactions_per_month": 40000, "model_calls_per_interaction": 3,
         "avg_input_tokens": 3500, "cached_input_share": 0.4,
         "avg_output_tokens": 450, "avg_reasoning_tokens": 0},
        {"deployment": "router", "model": "model-router", "deployment_type": "GlobalStandard",
         "interactions_per_month": 10000, "model_calls_per_interaction": 1,
         "avg_input_tokens": 1200, "cached_input_share": 0.0,
         "avg_output_tokens": 300, "avg_reasoning_tokens": 200, "model_router": True},
        {"deployment": "batch-summaries", "model": "<model from the catalog>",
         "deployment_type": "GlobalBatch", "apply_batch_discount": True,
         "interactions_per_month": 200000, "model_calls_per_interaction": 1,
         "avg_input_tokens": 2000, "cached_input_share": 0.0,
         "avg_output_tokens": 250, "avg_reasoning_tokens": 0}
    ],
    "provisioned": [
        {"deployment": "ptu-peak", "model": "<model>", "ptu": 0,
         "note": "Size with the capacity calculator before entering PTU"}
    ],
    "evaluations": {"judge_deployment": "chat-main", "runs_per_month": 8, "rows_per_run": 200,
                    "evaluators_per_row": 4, "avg_judge_input_tokens": 1800,
                    "avg_judge_output_tokens": 200},
    "hosted_agents": [
        {"agent": "claims-orchestrator", "vcpu_per_session": 1, "memory_gib_per_session": 2,
         "avg_concurrent_sessions": 3, "active_hours_per_month": 300}
    ],
    "tools": {"code_interpreter_sessions": 1500, "web_search_transactions": 8000,
              "custom_search_transactions": 0, "file_search_gb_average": 4},
    "foundry_iq": {"mode": "dedicated", "tier": "<tier>", "replicas": 2, "partitions": 1},
    "content_understanding": {"pages_per_month": 25000, "analyzer": "prebuilt-documentSearch"},
    "observability": {"app_insights_gb_per_month": 30},
    "standard_agent_setup": {"cosmos_db": True, "storage": True}
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "QUOTE NEEDED" if x is None else "${:,.2f}".format(x)


def num(x):
    if isinstance(x, float) and not x.is_integer():
        return "{:,.2f}".format(x)
    return "{:,}".format(int(x))


class Estimate:
    def __init__(self, pricing, quoted):
        self.pricing = pricing
        self.quoted = quoted  # key -> price from --price
        self.lines, self.flags, self.notes = [], [], []

    def rate(self, key):
        if key in self.quoted:
            return self.quoted[key], "quote (--price)"
        item = self.pricing["items"].get(key)
        if item and item.get("price") is not None:
            return item["price"], item["source"]
        return None, (item or {}).get("source", "Azure pricing calculator")

    def add(self, item, qty, unit, key, divisor=1.0, factor=1.0):
        price, source = self.rate(key)
        qty = qty / divisor
        monthly = None if price is None else qty * price * factor
        if factor != 1.0:
            item += " (batch discount applied)"
        self.lines.append({"item": item, "quantity": qty, "unit": unit, "price_key": key,
                           "unit_price": price, "monthly": monthly,
                           "status": "priced" if price is not None else "quote needed",
                           "source": source})


def run(s, pricing, quoted):
    e = Estimate(pricing, quoted)
    hours = pricing["rules"]["hours_per_month"]["value"]
    batch = pricing["rules"]["batch_discount_vs_standard"]["value"]
    token_rows = []

    deployments = {d["deployment"]: d for d in s.get("deployments", [])}

    def model_lines(name, label, requests, inp, cached, out, d):
        factor = batch if d.get("apply_batch_discount") else 1.0
        uncached = inp - cached
        e.add(label + ": input tokens", uncached, "M tokens", "model:{}:input_1m".format(name), 1e6, factor)
        if cached:
            e.add(label + ": cached input tokens", cached, "M tokens",
                  "model:{}:cached_input_1m".format(name), 1e6, factor)
        e.add(label + ": output tokens (incl. reasoning)", out, "M tokens",
              "model:{}:output_1m".format(name), 1e6, factor)
        token_rows.append({"deployment": name, "source": label, "requests": requests,
                           "input_tokens": inp, "cached_input_tokens": cached, "output_tokens": out})

    for d in s.get("deployments", []):
        name = d["deployment"]
        requests = float(d.get("interactions_per_month", 0)) * float(d.get("model_calls_per_interaction", 1))
        inp = requests * float(d.get("avg_input_tokens", 0))
        cached = inp * float(d.get("cached_input_share", 0))
        out = requests * (float(d.get("avg_output_tokens", 0)) + float(d.get("avg_reasoning_tokens", 0)))
        dtype = d.get("deployment_type", "")
        model_lines(name, "{} ({})".format(name, dtype or "type not set"), requests, inp, cached, out, d)
        if d.get("model_router"):
            e.add("{}: model router routing fee".format(name), inp, "M input tokens",
                  "foundry_model_router_input_1m", 1e6)
            e.notes.append("{}: model router bills its routing fee on input tokens plus the rates of the "
                           "model it selects for each request. Pass the selected models' rates, or use "
                           "the deployment's Monitor tab after a pilot to get the real model mix."
                           .format(name))
        if "Batch" in dtype and not d.get("apply_batch_discount"):
            e.flags.append("{}: batch deployment. Pass the batch rate directly, or pass the standard rate and "
                           "set apply_batch_discount to true (Learn: 50 percent discount).".format(name))
        if d.get("avg_reasoning_tokens"):
            e.notes.append("{}: reasoning tokens are billed as output tokens; cap them with max_output_tokens "
                           "or max_completion_tokens.".format(name))
        if not dtype:
            e.flags.append("{}: deployment type not set. Residency and price depend on it.".format(name))

    ev = s.get("evaluations")
    if ev:
        judge = ev.get("judge_deployment")
        calls = float(ev.get("runs_per_month", 0)) * float(ev.get("rows_per_run", 0)) * float(ev.get("evaluators_per_row", 1))
        inp = calls * float(ev.get("avg_judge_input_tokens", 0))
        out = calls * float(ev.get("avg_judge_output_tokens", 0))
        model_lines(judge, "evaluation judge on {}".format(judge), calls, inp, 0.0, out, deployments.get(judge, {}))
        e.notes.append("Composite evaluators (Output Quality, Tool Use Quality) batch several metrics into one judge "
                       "call; using them lowers evaluators_per_row.")

    for p in s.get("provisioned", []):
        ptu = float(p.get("ptu", 0))
        e.add("{}: provisioned throughput ({} PTU)".format(p.get("deployment"), num(ptu)), ptu * hours,
              "PTU-hour", "foundry_ptu_hour")
        e.flags.append("{}: provisioned throughput must be sized with Microsoft's capacity calculator and priced "
                       "hourly or by reservation for the region and deployment type. Reservations do not appear "
                       "on Foundry cost pages.".format(p.get("deployment")))
        if ptu == 0:
            e.flags.append("{}: PTU count is 0. Size it before sharing.".format(p.get("deployment")))

    for h in s.get("hosted_agents", []):
        sess_hours = float(h.get("avg_concurrent_sessions", 0)) * float(h.get("active_hours_per_month", 0))
        vcpu_h = sess_hours * float(h.get("vcpu_per_session", 0))
        gib_h = sess_hours * float(h.get("memory_gib_per_session", 0))
        e.add("{}: hosted agent vCPU".format(h.get("agent")), vcpu_h, "vCPU-hour", "foundry_hosted_agent_vcpu_hour")
        e.add("{}: hosted agent memory".format(h.get("agent")), gib_h, "GiB-hour", "foundry_hosted_agent_memory_gib_hour")
        e.notes.append("{}: hosted agents bill allocated CPU and memory per session while compute runs, "
                       "including idle time until the session is suspended. active_hours_per_month must include "
                       "that idle time.".format(h.get("agent")))

    t = s.get("tools", {})
    if t.get("code_interpreter_sessions"):
        e.add("Code Interpreter", float(t["code_interpreter_sessions"]), "session", "foundry_code_interpreter_session")
    if t.get("web_search_transactions"):
        e.add("Web search", float(t["web_search_transactions"]), "thousand transactions", "foundry_web_search_1k", 1000)
    if t.get("custom_search_transactions"):
        e.add("Custom search", float(t["custom_search_transactions"]), "thousand transactions", "foundry_custom_search_1k", 1000)
    if t.get("file_search_gb_average"):
        gb_days = max(0.0, float(t["file_search_gb_average"]) - 1.0) * 30
        e.add("File search vector storage above 1 GB free", gb_days, "GB-day", "foundry_file_search_storage_gb_day")

    iq = s.get("foundry_iq")
    if iq:
        if iq.get("mode") == "dedicated":
            su = float(iq.get("replicas", 1)) * float(iq.get("partitions", 1))
            e.add("Foundry IQ dedicated, tier {} ({} SU)".format(iq.get("tier"), num(su)), su * hours,
                  "SU-hour", "foundry_iq_search_unit_hour")
        else:
            e.add("Foundry IQ serverless", 1, "month", "foundry_iq_serverless")
        e.notes.append("Agentic retrieval also bills model tokens for query planning and answer synthesis. Add "
                       "those tokens to the deployment that the knowledge base uses.")

    cu = s.get("content_understanding")
    if cu and cu.get("pages_per_month"):
        e.add("Content Understanding ({})".format(cu.get("analyzer", "analyzer not set")),
              float(cu["pages_per_month"]), "page", "foundry_content_understanding_page")
        e.notes.append("Content Understanding meters differ by analyzer (content extraction versus field "
                       "extraction with a model); check the pricing explainer for the analyzer chosen.")

    ob = s.get("observability", {})
    if ob.get("app_insights_gb_per_month"):
        e.add("Application Insights ingestion", float(ob["app_insights_gb_per_month"]), "GB", "foundry_app_insights_gb")

    st = s.get("standard_agent_setup", {})
    if st.get("cosmos_db"):
        e.add("Cosmos DB (standard agent setup)", 1, "month", "foundry_cosmos_db_month")
    if st.get("storage"):
        e.add("Storage (standard agent setup)", 1, "month", "foundry_storage_month")

    e.add("Agent Service platform charge for prompt agents and workflows", 1, "month", "foundry_prompt_agent_platform")

    priced = [l for l in e.lines if l["monthly"] is not None]
    missing = [l for l in e.lines if l["monthly"] is None]
    subtotal = sum(l["monthly"] for l in priced)
    if missing:
        e.flags.insert(0, "{} line(s) have no rate. The priced subtotal is NOT a total. Run the Azure pricing "
                          "calculator ({}) for region {} and the customer's agreement, or get a quote, then pass "
                          "each rate with --price.".format(len(missing), pricing.get("calculator"), s.get("region", "<region>")))
    return {"scenario": s.get("name"), "region": s.get("region"), "pricing_checked_on": pricing["checkedOn"],
            "lines": e.lines, "token_volumes": token_rows, "priced_subtotal_monthly": subtotal,
            "quote_needed_lines": len(missing), "complete": not missing,
            "flags": e.flags, "notes": e.notes}


def render(r):
    out = ["# Foundry cost estimate: {}".format(r["scenario"]), "",
           "Region: {}. Fixed published figures checked on {}. Every other rate comes from the Azure pricing "
           "calculator or a quote. This is an estimate, not a quote.".format(r["region"], r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> pricing.json is {} days old. Re-check its sources before sharing.".format(age), ""]
    out += ["## Token volumes per month", "",
            "| Deployment | Source | Requests | Input tokens | Cached input | Output (incl. reasoning) |",
            "|---|---|---|---|---|---|"]
    for t in r["token_volumes"]:
        out.append("| {} | {} | {} | {} | {} | {} |".format(t["deployment"], t["source"], num(t["requests"]),
                   num(t["input_tokens"]), num(t["cached_input_tokens"]), num(t["output_tokens"])))
    out += ["", "## Lines", "", "| Item | Quantity | Unit | Rate | Monthly | Status | Price key |",
            "|---|---|---|---|---|---|---|"]
    for l in r["lines"]:
        rate = "QUOTE NEEDED" if l["unit_price"] is None else "${:,.4f}".format(l["unit_price"]).rstrip("0").rstrip(".")
        out.append("| {} | {} | {} | {} | {} | {} | `{}` |".format(l["item"], num(l["quantity"]), l["unit"], rate,
                   money(l["monthly"]), l["status"], l["price_key"]))
    label = "Total" if r["complete"] else "Priced subtotal (incomplete)"
    out += ["", "**{}: ${:,.2f} per month, ${:,.2f} per year.** Lines still needing a rate: {}.".format(
        label, r["priced_subtotal_monthly"], r["priced_subtotal_monthly"] * 12, r["quote_needed_lines"]), ""]
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in dict.fromkeys(r["notes"])] + [""]
    return "\n".join(out)


def parse_prices(pairs, pricing):
    quoted = {}
    for kv in pairs:
        if "=" not in kv:
            sys.exit("--price expects key=value, got: " + kv)
        k, v = kv.split("=", 1)
        if k not in pricing["items"] and not MODEL_KEY.match(k):
            sys.exit("Unknown price key: {} (run --keys)".format(k))
        try:
            quoted[k] = float(v)
        except ValueError:
            sys.exit("Price for {} is not a number: {}".format(k, v))
    return quoted


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?")
    ap.add_argument("--price", action="append", default=[],
                    help="key=value from the Azure pricing calculator or a customer quote (repeatable)")
    ap.add_argument("--json", action="store_true", help="print machine-readable output")
    ap.add_argument("--example", action="store_true", help="print an example scenario")
    ap.add_argument("--keys", action="store_true", help="list price keys")
    args = ap.parse_args()
    pricing = load_pricing()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    if args.keys:
        for k, v in pricing["items"].items():
            print("{:42} {:24} {}".format(k, v["unit"], "published" if v["price"] is not None else "quote or calculator"))
        print("model:<deployment>:input_1m | cached_input_1m | output_1m   per 1M tokens   quote or calculator")
        return
    if not args.scenario:
        ap.error("pass a scenario file, or --example to see one")
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = run(scenario, pricing, parse_prices(args.price, pricing))
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
