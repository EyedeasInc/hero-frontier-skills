#!/usr/bin/env python3
"""Copilot Credits estimate for Microsoft 365 Copilot agents and Copilot Studio.

Usage:
  python3 calc_copilot_credits.py scenario.json [--price copilot_studio_pack=NNN] [--json]
  python3 calc_copilot_credits.py --example     # print an example scenario

Rates and prices come from pricing.json next to this script, which records the
date it was checked and the Microsoft Learn URL for each figure. Prices Learn
does not state (Copilot Studio capacity pack, prepurchase plan, Microsoft 365
Copilot license) must be passed with --price from the customer's quote; the
script never fills them in.

What it computes:
  * billable Copilot Credits per agent per month on the standard harness, from
    the published per-feature rates, excluding interactive use by Microsoft 365
    Copilot licensed users under their own identity (never for autonomous runs,
    external channels, computer use or voice);
  * credits for Microsoft Copilot harness agents and Work IQ from estimates the
    customer supplies (Learn publishes ranges, not unit rates), labelled as such;
  * pay-as-you-go cost, capacity packs needed, owned capacity versus need and
    the 125 percent enforcement point;
  * Windows 365 for Agents Cloud PC cost for computer use;
  * the per-user break-even between metered agent use and a Microsoft 365
    Copilot license, when the license price is supplied.
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

EXAMPLE = {
    "name": "Contoso agents",
    "owned_packs": 0,
    "agents": [
        {"name": "HR policy agent (Teams and Copilot Chat)", "harness": "standard",
         "mode": "interactive", "channel": "m365", "runs_per_month": 6000,
         "share_by_m365_copilot_users": 0.4,
         "per_run": {"classic_answer": 1, "generative_answer": 2, "agent_action": 1,
                     "tenant_graph_grounding": 0, "agent_flow_actions": 0,
                     "text_basic_responses": 0, "text_standard_responses": 0,
                     "premium_reasoning_tokens": 0, "content_pages": 0,
                     "computer_use_steps": 0, "computer_use_premium_steps": 0,
                     "voice_minutes": 0, "voice_tier": "genai"}},
        {"name": "Invoice intake (autonomous, email trigger)", "harness": "standard",
         "mode": "autonomous", "channel": "m365", "runs_per_month": 1500,
         "per_run": {"agent_action": 4, "agent_flow_actions": 12, "content_pages": 2,
                     "computer_use_steps": 6}},
        {"name": "Customer support website agent", "harness": "standard",
         "mode": "interactive", "channel": "external", "runs_per_month": 9000,
         "per_run": {"classic_answer": 3, "generative_answer": 2, "agent_action": 1}},
        {"name": "Account planning agent", "harness": "microsoft_copilot",
         "runs_per_month": 300, "estimated_credits_per_run": None,
         "estimate_source": "Copilot Credit Estimator run by the customer (pending)"}
    ],
    "work_iq": {"estimated_credits_per_month": None,
                "estimate_source": "Copilot Credit Estimator (pending)"},
    "computer_use_cloud_pc": {"payg_hours_per_month": 40, "always_available_pcs": 0},
    "license_comparison": [
        {"group": "Sales managers", "users": 60, "agent_credits_per_user_per_month": 900}
    ]
}

HARNESS_LABELS = {"microsoft_copilot": "Microsoft Copilot",
                  "customer_conversation": "Customer Conversation"}

FEATURES = (
    ("classic_answer", "classic_answer", 1.0),
    ("generative_answer", "generative_answer", 1.0),
    ("agent_action", "agent_action", 1.0),
    ("tenant_graph_grounding", "tenant_graph_grounding", 1.0),
    ("agent_flow_actions", "agent_flow_actions_per_100", 1 / 100.0),
    ("text_basic_responses", "text_basic_per_10_responses", 1 / 10.0),
    ("text_standard_responses", "text_standard_per_10_responses", 1 / 10.0),
    ("premium_reasoning_tokens", "premium_reasoning_per_1000_tokens", 1 / 1000.0),
    ("content_pages", "content_processing_per_page", 1.0),
)


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "price from quote" if x is None else "${:,.2f}".format(x)


def standard_agent(ag, pricing, flags, notes):
    rates = pricing["copilot_credit_rates"]
    cu = pricing["computer_use_rates"]
    pr = ag.get("per_run", {})
    includable = 0.0
    for key, rate_key, factor in FEATURES:
        includable += float(pr.get(key, 0)) * factor * rates[rate_key]
    never_included = (float(pr.get("computer_use_steps", 0)) * cu["standard_step"]
                      + float(pr.get("computer_use_premium_steps", 0)) * cu["premium_step"])
    minutes = float(pr.get("voice_minutes", 0))
    if minutes:
        tier = pr.get("voice_tier", "genai")
        key = "voice_{}_per_minute".format(tier)
        if key not in rates:
            sys.exit("Unknown voice_tier: {} (use classic, genai or premium)".format(tier))
        never_included += minutes * rates[key]
        notes.append("{}: voice minutes are counted as billed. Voice rates include core agent "
                     "activity; confirm channel licensing in the Copilot Studio Licensing Guide."
                     .format(ag.get("name")))
    runs = float(ag.get("runs_per_month", 0))
    mode = ag.get("mode", "interactive")
    channel = ag.get("channel", "m365")
    share = float(ag.get("share_by_m365_copilot_users", 0.0))
    if mode == "autonomous" and share:
        notes.append("{}: autonomous runs are always billed, so the Microsoft 365 Copilot share "
                     "was ignored.".format(ag.get("name")))
        share = 0.0
    if channel != "m365" and share:
        notes.append("{}: the Microsoft 365 Copilot inclusion applies only in Copilot Chat, "
                     "Teams or SharePoint under the licensed user's identity, so the share was "
                     "ignored for channel '{}'.".format(ag.get("name"), channel))
        share = 0.0
    if share:
        notes.append("{}: {:.0%} of runs treated as included (Microsoft 365 Copilot licensed "
                     "users, interactive, own identity). Agent flows are included only when "
                     "triggered by 'When an agent calls the flow' during that interaction. "
                     "Included use still appears as non-billed credits.".format(ag.get("name"), share))
    if pr.get("computer_use_steps") or pr.get("computer_use_premium_steps"):
        notes.append("{}: computer use is billed at the agent action rate per step and is not "
                     "included in the Microsoft 365 Copilot license. Cloud PC hours are extra."
                     .format(ag.get("name")))
    if pr.get("premium_reasoning_tokens"):
        notes.append("{}: reasoning model tokens are billed on top of the feature rate."
                     .format(ag.get("name")))
    per_run_total = includable + never_included
    billable = runs * (includable * (1 - share) + never_included)
    return {"agent": ag.get("name"), "harness": "standard", "mode": mode, "channel": channel,
            "runs_per_month": runs, "credits_per_run": round(per_run_total, 2),
            "m365_copilot_share": share, "billable_credits": round(billable),
            "basis": "Microsoft Learn per-feature rates"}


def usage_agent(ag, flags):
    runs = float(ag.get("runs_per_month", 0))
    est = ag.get("estimated_credits_per_run")
    harness = ag.get("harness")
    if est is None:
        flags.append("{}: {} harness agents use usage-based billing (tokens, tools and the "
                     "harness, from the first build). Learn publishes ranges, not unit rates. "
                     "Add estimated_credits_per_run from Microsoft's Copilot Credit Estimator; "
                     "this agent is excluded from the total until then."
                     .format(ag.get("name"), HARNESS_LABELS[harness]))
        billable = None
    else:
        billable = round(runs * float(est))
        flags.append("{}: credits come from a customer-supplied estimate ({}), not a published "
                     "rate. Label it as an assumption.".format(
                         ag.get("name"), ag.get("estimate_source", "source not given")))
    return {"agent": ag.get("name"), "harness": harness, "mode": ag.get("mode", "n/a"),
            "channel": ag.get("channel", "n/a"), "runs_per_month": runs,
            "credits_per_run": est, "m365_copilot_share": 0.0, "billable_credits": billable,
            "basis": "customer estimate (usage-based billing)"}


def estimate(s, pricing):
    flags, notes, rows = [], [], []
    for ag in s.get("agents", []):
        h = ag.get("harness", "standard")
        if h == "standard":
            rows.append(standard_agent(ag, pricing, flags, notes))
        elif h in ("microsoft_copilot", "customer_conversation"):
            rows.append(usage_agent(ag, flags))
        else:
            sys.exit("Unknown harness for {}: {} (use standard, microsoft_copilot or "
                     "customer_conversation)".format(ag.get("name"), h))

    wiq = s.get("work_iq") or {}
    wiq_credits = None
    if wiq:
        if wiq.get("estimated_credits_per_month") is None:
            flags.append("Work IQ API use is billed in Copilot Credits from a shared pool, with no "
                         "published per-call rate. Add estimated_credits_per_month from Microsoft's "
                         "Copilot Credit Estimator; excluded from the total until then.")
        else:
            wiq_credits = float(wiq["estimated_credits_per_month"])
            flags.append("Work IQ credits come from a customer-supplied estimate ({}).".format(
                wiq.get("estimate_source", "source not given")))

    known = [r["billable_credits"] for r in rows if r["billable_credits"] is not None]
    credits = float(sum(known)) + (wiq_credits or 0.0)
    incomplete = any(r["billable_credits"] is None for r in rows) or (
        bool(wiq) and wiq_credits is None)

    payg_rate = pricing["items"]["copilot_credit_payg"]["price"]
    payg = credits * payg_rate
    pack = pricing["items"]["copilot_studio_pack"]
    packs = math.ceil(credits / pack["credits_per_unit"]) if credits else 0
    pack_cost = None if pack["price"] is None else packs * pack["price"]
    if pack["price"] is None and credits:
        flags.append("Copilot Studio capacity pack price is not on Microsoft Learn. Pass the "
                     "customer's quote with --price copilot_studio_pack=NNN to compare packs "
                     "with pay-as-you-go. The prepurchase plan also needs a quote.")

    owned = int(s.get("owned_packs", 0))
    capacity = owned * pack["credits_per_unit"]
    enforcement = capacity * pricing["enforcement"]["tenant_overage_enforcement_percent"] / 100.0
    capacity_out = None
    if owned:
        over = max(0.0, credits - capacity)
        capacity_out = {"owned_packs": owned, "owned_credits": capacity,
                        "enforcement_at_credits": enforcement,
                        "shortfall_credits": round(over),
                        "shortfall_payg_cost": over * payg_rate}
        if credits > enforcement:
            flags.append("Estimated use ({:,.0f}) exceeds the 125 percent enforcement point "
                         "({:,.0f}) of owned capacity. Agents can be denied service unless an "
                         "environment is linked to pay-as-you-go.".format(credits, enforcement))
        elif credits > capacity:
            flags.append("Estimated use exceeds owned capacity. You are out of compliance above "
                         "100 percent even before enforcement at 125 percent; adjust quantity or "
                         "link pay-as-you-go.")
    notes.append("Prepaid capacity is enforced monthly and unused credits do not carry over. "
                 "Copilot Cowork, Copilot Studio agents and the Work IQ API can share one tenant "
                 "pool; capacity allocated to Power Platform environments reduces what the "
                 "Microsoft 365 admin center services can use.")

    lines = []
    if credits:
        lines.append(("Copilot Credits, pay-as-you-go", round(credits), payg_rate, payg))
    cpc = s.get("computer_use_cloud_pc") or {}
    hours = float(cpc.get("payg_hours_per_month", 0))
    pcs = int(cpc.get("always_available_pcs", 0))
    if hours:
        p = pricing["items"]["windows365_agents_payg"]["price"]
        lines.append(("Windows 365 for Agents Cloud PC hours (US)", hours, p, hours * p))
        notes.append("Cloud PC hours are counted per hourly window, rounded up to the next full "
                     "hour, and prices vary by geography.")
    if pcs:
        p = pricing["items"]["windows365_agents_always_available"]["price"]
        lines.append(("Windows 365 for Agents always-available Cloud PCs (US)", pcs, p, pcs * p))

    comparisons = []
    lic = pricing["items"]["m365_copilot"]["price"]
    for g in s.get("license_comparison", []):
        users = int(g.get("users", 0))
        per_user = float(g.get("agent_credits_per_user_per_month", 0))
        metered = users * per_user * payg_rate
        row = {"group": g.get("group"), "users": users,
               "agent_credits_per_user_per_month": per_user,
               "metered_monthly": metered, "license_monthly": None,
               "break_even_credits_per_user": None}
        if lic is not None:
            row["license_monthly"] = users * lic
            row["break_even_credits_per_user"] = round(lic / payg_rate)
        comparisons.append(row)
    if comparisons:
        notes.append("License comparison counts only metered agent use. A Microsoft 365 Copilot "
                     "license also brings Copilot in the apps, Copilot Analytics and SharePoint "
                     "Advanced Management, and it never covers autonomous runs, computer use or "
                     "the Microsoft Copilot harness.")
        if lic is None:
            flags.append("Microsoft 365 Copilot license price is not on Microsoft Learn. Pass the "
                         "customer's quote with --price m365_copilot=NNN for a break-even.")

    total = sum(l[3] for l in lines)
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "agents": rows, "work_iq_credits": wiq_credits,
            "billable_credits_per_month": round(credits), "incomplete": incomplete,
            "payg_monthly": payg, "packs_needed": packs, "packs_monthly": pack_cost,
            "capacity": capacity_out,
            "lines": [{"item": l[0], "quantity": l[1], "unit_price": l[2], "monthly": l[3]}
                      for l in lines],
            "monthly_total": total, "annual_total": total * 12,
            "license_comparison": comparisons, "flags": flags, "notes": notes}


def render(r):
    out = ["# Copilot Credits estimate: {}".format(r["scenario"]), "",
           "Rates and US list prices checked against Microsoft Learn on {}. Excludes discounts "
           "and negotiated agreements. This is an estimate, not a quote.".format(
               r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Rates are {} days old. Re-check the Learn sources in pricing.json before "
                "sharing this estimate.".format(age), ""]
    if r["incomplete"]:
        out += ["> **Incomplete:** some agents or Work IQ have no estimate yet and are excluded "
                "from the totals. See Check before sharing.", ""]
    out += ["## Credits by agent", "",
            "| Agent | Harness | Mode | Channel | Runs/month | Credits/run | M365 Copilot share | Billable credits | Basis |",
            "|---|---|---|---|---|---|---|---|---|"]
    for a in r["agents"]:
        out.append("| {} | {} | {} | {} | {:,.0f} | {} | {:.0%} | {} | {} |".format(
            a["agent"], a["harness"], a["mode"], a["channel"], a["runs_per_month"],
            "n/a" if a["credits_per_run"] is None else a["credits_per_run"],
            a["m365_copilot_share"],
            "excluded" if a["billable_credits"] is None else "{:,}".format(a["billable_credits"]),
            a["basis"]))
    if r["work_iq_credits"] is not None:
        out.append("| Work IQ API | n/a | n/a | n/a | n/a | n/a | 0% | {:,.0f} | customer estimate |"
                   .format(r["work_iq_credits"]))
    out += ["", "Billable credits per month: **{:,}**. Pay-as-you-go: **{}**. Capacity packs "
            "needed: {} ({}).".format(r["billable_credits_per_month"], money(r["payg_monthly"]),
                                      r["packs_needed"], money(r["packs_monthly"])), ""]
    if r["capacity"]:
        c = r["capacity"]
        out += ["Owned capacity: {} packs ({:,} credits); enforcement at {:,.0f} credits; "
                "shortfall {:,} credits ({} at pay-as-you-go).".format(
                    c["owned_packs"], c["owned_credits"], c["enforcement_at_credits"],
                    c["shortfall_credits"], money(c["shortfall_payg_cost"])), ""]
    if r["lines"]:
        out += ["## Monthly cost (pay-as-you-go view)", "",
                "| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
        for l in r["lines"]:
            out.append("| {} | {:,} | {} | {} |".format(l["item"], l["quantity"],
                                                     money(l["unit_price"]), money(l["monthly"])))
        out += ["| **Total** | | | **{}** |".format(money(r["monthly_total"])), "",
                "Annual: **{}**".format(money(r["annual_total"])), ""]
    if r["license_comparison"]:
        out += ["## Metered agent use versus Microsoft 365 Copilot licenses", "",
                "| Group | Users | Agent credits/user/month | Metered monthly | License monthly | Break-even credits/user |",
                "|---|---|---|---|---|---|"]
        for g in r["license_comparison"]:
            out.append("| {} | {} | {:,.0f} | {} | {} | {} |".format(
                g["group"], g["users"], g["agent_credits_per_user_per_month"],
                money(g["metered_monthly"]), money(g["license_monthly"]),
                "needs quote" if g["break_even_credits_per_user"] is None
                else "{:,}".format(g["break_even_credits_per_user"])))
        out.append("")
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?")
    ap.add_argument("--price", action="append", default=[],
                    help="key=value from the customer's quote, for example copilot_studio_pack=NNN")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--example", action="store_true", help="print an example scenario")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    if not args.scenario:
        ap.error("pass a scenario file, or --example to see one")
    pricing = load_pricing()
    for kv in args.price:
        if "=" not in kv:
            sys.exit("Use --price key=value")
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: " + k)
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer quote (passed with --price)"
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing)
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
