#!/usr/bin/env python3
"""Dynamics 365 Sales licensing estimate that never invents a price.

Usage:
  python3 calc_sales_licensing.py scenario.json [--price key=value ...]
                                  [--use-pricing-page] [--json]
  python3 calc_sales_licensing.py --example     # print an example scenario

Prices come from pricing.json next to this script. Dynamics 365 Sales seats
use the US list prices shown on Microsoft's Sales pricing page, which says they
may not reflect the actual list price for every country; the customer's quote,
passed with --price, always overrides them. Prices Microsoft does not publish
(Team Members, Relationship Sales, LinkedIn) show "quote needed". Copilot
Credit rates and Power Apps prices come from Microsoft Learn. --use-pricing-page
is kept for older scenarios and changes nothing now that items hold the prices.

The script also checks the scenario against licensing rules that change the
design: Sales Professional versus Sales Hub features, the Sales Enterprise
monthly capacity for sequences and predictive scoring, Team Members limits,
restricted tables for Power Apps users, Sales agent data access, LinkedIn
Sales Navigator requirements and Copilot Credit consumption by agents.
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

SALES_LICENSES = ("d365_sales_professional", "d365_sales_enterprise",
                  "d365_sales_premium", "relationship_sales")
HUB_LICENSES = ("d365_sales_enterprise", "d365_sales_premium", "relationship_sales")
POWER_APPS = ("power_apps_premium", "power_apps_payg")
GROUP_LICENSES = SALES_LICENSES + ("d365_team_members",) + POWER_APPS
NEEDS = ("forecasting", "sequences", "predictive_scoring", "conversation_intelligence",
         "relationship_insights_from_exchange", "sales_agent_crm_only", "linkedin",
         "custom_tables_only", "goal_management", "write_sales_records")

EXAMPLE = {
    "name": "Contoso B2B sales",
    "user_groups": [
        {"group": "Account executives", "users": 40, "license": "d365_sales_premium",
         "m365_copilot_users": 40,
         "needs": ["forecasting", "sequences", "predictive_scoring",
                   "conversation_intelligence", "linkedin"]},
        {"group": "Inside sales", "users": 25, "license": "d365_sales_enterprise",
         "m365_copilot_users": 0, "needs": ["sequences", "sales_agent_crm_only"]},
        {"group": "Partner managers", "users": 8, "license": "d365_sales_professional",
         "needs": ["forecasting"]},
        {"group": "Sales support", "users": 15, "license": "d365_team_members",
         "needs": ["write_sales_records"]},
        {"group": "Executives (dashboards only)", "users": 10, "license": "power_apps_premium",
         "apps_used": 1, "needs": []}
    ],
    "usage": {
        "sequence_connected_records_per_month": 2500,
        "predictive_scoring_records_per_month": 4000,
        "linkedin_licensed_users": 0
    },
    "agents": [
        {"name": "Sales Qualification Agent (research only)", "runs_per_month": 3000,
         "per_run": {"agent_action": 2, "generative_answer": 1,
                     "text_genai_basic_responses": 6},
         "share_by_m365_copilot_users": 0.0,
         "assumption": "Per-run feature counts are a planning assumption; measure them in a pilot."},
        {"name": "Custom deal desk agent (Copilot Studio)", "runs_per_month": 800,
         "per_run": {"generative_answer": 2, "agent_action": 1, "agent_flow_actions": 20},
         "share_by_m365_copilot_users": 0.5}
    ],
    "compare_custom_build": True
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "quote needed" if x is None else "${:,.2f}".format(x)


def unit_price(pricing, key, use_page):
    item = pricing["items"][key]
    if item["price"] is not None:
        return item["price"], item.get("source", "")
    page = pricing.get("pricing_page_reference", {})
    if use_page and key in page.get("prices", {}):
        return page["prices"][key], "Microsoft pricing page ({}), checked {}".format(
            page["source"], page["checkedOn"])
    return None, item.get("source", "")


def credits_per_run(per_run, rates):
    return (per_run.get("classic_answer", 0) * rates["classic_answer"]
            + per_run.get("generative_answer", 0) * rates["generative_answer"]
            + per_run.get("agent_action", 0) * rates["agent_action"]
            + per_run.get("tenant_graph_grounding", 0) * rates["tenant_graph_grounding"]
            + per_run.get("agent_flow_actions", 0) / 100.0 * rates["agent_flow_actions_per_100"]
            + per_run.get("premium_reasoning_tokens", 0) / 1000.0 * rates["premium_reasoning_per_1000_tokens"]
            + per_run.get("content_pages", 0) * rates["content_processing_per_page"]
            + per_run.get("text_genai_basic_responses", 0) / 10.0 * rates["text_genai_basic_per_10_responses"]
            + per_run.get("text_genai_standard_responses", 0) / 10.0 * rates["text_genai_standard_per_10_responses"])


def estimate(s, pricing, use_page):
    lines, flags, notes, checks = [], [], [], []
    groups = s.get("user_groups", [])
    usage = s.get("usage", {})
    licenses_used = set()
    premium_users = 0
    hub_users = 0
    m365_copilot_total = 0

    # 1. Seats per user group.
    for g in groups:
        lic = g.get("license")
        if lic not in GROUP_LICENSES:
            sys.exit("Unknown license '{}' in group '{}'. Use one of: {}".format(
                lic, g.get("group"), ", ".join(GROUP_LICENSES)))
        for n in g.get("needs", []):
            if n not in NEEDS:
                sys.exit("Unknown need '{}' in group '{}'. Use one of: {}".format(
                    n, g.get("group"), ", ".join(NEEDS)))
        users = int(g.get("users", 0))
        licenses_used.add(lic)
        label = pricing["items"][lic]["label"]
        if lic == "power_apps_payg":
            qty = int(g.get("monthly_active", users)) * max(1, int(g.get("apps_used", 1)))
        else:
            qty = users
        price, source = unit_price(pricing, lic, use_page)
        monthly = None if price is None else qty * price
        lines.append({"item": "{}: {}".format(label, g.get("group")), "quantity": qty,
                      "unit_price": price, "monthly": monthly, "source": source})
        if lic == "d365_sales_premium":
            premium_users += users
        if lic in HUB_LICENSES:
            hub_users += users
        m365_copilot_total += int(g.get("m365_copilot_users", 0))
        needs = set(g.get("needs", []))

        # Rules per group.
        if lic == "d365_sales_professional":
            missing = needs & {"forecasting", "sequences", "predictive_scoring",
                               "conversation_intelligence", "sales_agent_crm_only"}
            if missing:
                checks.append("{}: Sales Professional with needs {}. Learn lists the Forecast "
                              "Manager and Sequence Manager roles for Sales Enterprise and Sales "
                              "Premium only, and the Sales agent gives CRM-only access without "
                              "Microsoft 365 Copilot only to Sales Enterprise or Premium users. "
                              "Confirm Professional entitlements in the Licensing Guide or move "
                              "the group to Sales Enterprise.".format(g.get("group"), ", ".join(sorted(missing))))
        if lic == "d365_team_members":
            checks.append("{}: Team Members users work in the Sales Team Member app (read "
                          "contacts, accounts, leads and opportunities; add notes and "
                          "activities), up to 15 tables in that app, no custom apps, and no "
                          "per-user Dataverse capacity.".format(g.get("group")))
            if needs:
                checks.append("{}: needs {} go beyond typical Team Members use. Check the use "
                              "rights in the Licensing Guide and the Team Member conformance "
                              "report in the Power Platform admin center.".format(
                                  g.get("group"), ", ".join(sorted(needs)) or "none"))
        if lic in POWER_APPS:
            checks.append("{}: Power Apps users can read Sales data but cannot create, update or "
                          "delete restricted tables (Goal is the Sales one), and may not use Sales "
                          "Hub or Sales Professional.".format(g.get("group")))
            if needs & {"forecasting", "sequences", "predictive_scoring",
                        "conversation_intelligence", "goal_management", "write_sales_records"}:
                checks.append("{}: needs {} require a Dynamics 365 Sales license, not Power Apps.".format(
                    g.get("group"), ", ".join(sorted(needs))))
        if "linkedin" in needs and lic != "relationship_sales":
            checks.append("{}: the LinkedIn Sales Navigator integration needs Microsoft "
                          "Relationship Sales or a LinkedIn Sales Navigator Advanced Plus license "
                          "per user. Add a line with the LinkedIn quote.".format(g.get("group")))
        if "conversation_intelligence" in needs:
            notes.append("{}: conversation intelligence on Teams calls also needs Teams Phone "
                         "with a Calling Plan or Direct Routing, and phone numbers. Price from the "
                         "customer's quote.".format(g.get("group")))
        if "relationship_insights_from_exchange" in needs and lic != "d365_sales_premium":
            checks.append("{}: enhanced relationship insights and who knows whom from Exchange "
                          "data are Sales Premium; Sales Enterprise gets the basic Dynamics 365 "
                          "data version.".format(g.get("group")))

    if "d365_sales_professional" in licenses_used and licenses_used & set(HUB_LICENSES):
        checks.append("Mixed Sales Professional and Sales Hub licenses: each user may use only "
                      "the app their license includes (Sales Professional app or Sales Hub), even "
                      "if both are visible. Plan app access by security role.")

    linkedin_users = int(usage.get("linkedin_licensed_users", 0))
    if linkedin_users:
        price, source = unit_price(pricing, "linkedin_sales_navigator_advanced_plus", use_page)
        lines.append({"item": pricing["items"]["linkedin_sales_navigator_advanced_plus"]["label"],
                      "quantity": linkedin_users, "unit_price": price,
                      "monthly": None if price is None else price * linkedin_users, "source": source})

    # 2. Sales Enterprise monthly capacity versus Premium.
    cap = pricing["sales_enterprise_capacity"]
    seq = int(usage.get("sequence_connected_records_per_month", 0))
    score = int(usage.get("predictive_scoring_records_per_month", 0))
    if premium_users == 0 and hub_users:
        if seq > cap["sequence_connected_records_per_month"]:
            checks.append("{:,} sequence-connected records a month exceeds the {:,} that Learn "
                          "states for Sales Enterprise. Price Sales Premium for the sellers who "
                          "use sequences.".format(seq, cap["sequence_connected_records_per_month"]))
        if score > cap["predictive_scoring_records_per_month"]:
            checks.append("{:,} predictively scored records a month exceeds the {:,} that Learn "
                          "states for Sales Enterprise. Price Sales Premium.".format(
                              score, cap["predictive_scoring_records_per_month"]))
    if (seq or score) and premium_users and hub_users > premium_users:
        notes.append("Some Sales Hub users are on Sales Enterprise. Learn does not say how the "
                     "Enterprise monthly capacity combines with Premium users in one tenant; "
                     "confirm in the Licensing Guide.")

    # 3. Sales agent data access.
    if hub_users and m365_copilot_total < hub_users:
        notes.append("Sales agent: users without Microsoft 365 Copilot get CRM data only "
                     "(Sales Enterprise or Premium). Grounding in Outlook, Teams meetings and "
                     "Microsoft Graph needs a Microsoft 365 Copilot license per user.")
    if m365_copilot_total:
        price, source = unit_price(pricing, "m365_copilot", use_page)
        notes.append("{} users hold or will hold Microsoft 365 Copilot. It is a separate license "
                     "({}); add it as a line only if it is new cost for this project.".format(
                         m365_copilot_total, money(price)))

    # 4. Copilot Credits for agents.
    rates = pricing["copilot_credit_rates"]
    agent_rows, credits_total = [], 0.0
    for ag in s.get("agents", []):
        per = credits_per_run(ag.get("per_run", {}), rates)
        runs = float(ag.get("runs_per_month", 0))
        share = float(ag.get("share_by_m365_copilot_users", 0.0))
        billable = per * runs * (1 - share)
        credits_total += billable
        agent_rows.append({"agent": ag.get("name"), "credits_per_run": round(per, 2),
                           "runs_per_month": runs, "m365_copilot_share": share,
                           "billable_credits": round(billable)})
        if ag.get("assumption"):
            flags.append("{}: {}".format(ag.get("name"), ag["assumption"]))
        if share:
            notes.append("{}: the Microsoft 365 Copilot share is excluded only for interactive "
                         "use under the licensed user's identity. Autonomous runs are always "
                         "billed.".format(ag.get("name")))
    included = 0
    page = pricing.get("pricing_page_reference", {})
    per_premium = page.get("included_copilot_credits_per_user_month", {}).get("d365_sales_premium", 0)
    if premium_users and per_premium:
        included = premium_users * per_premium
        flags.append("Included Copilot Credits ({:,} a month = {} Sales Premium users x {:,}) come "
                     "from Microsoft's pricing page. Confirm the entitlement in the Copilot Credit "
                     "Entitlements section of the Licensing Guide, and allocate the credits to "
                     "the Sales environment so other agents in the tenant do not use them.".format(
                         included, premium_users, per_premium))
    copilot = None
    if credits_total:
        net = max(0.0, credits_total - included)
        payg_unit = pricing["items"]["copilot_credit_payg"]["price"]
        pack = pricing["items"]["copilot_studio_pack"]
        packs = math.ceil(net / pack["credits_per_unit"]) if net else 0
        pack_cost = None if pack["price"] is None else packs * pack["price"]
        copilot = {"billable_credits": round(credits_total), "included_credits": included,
                   "net_credits": round(net), "payg_monthly": net * payg_unit,
                   "packs_needed": packs, "packs_monthly": pack_cost}
        if net:
            if pack_cost is not None and pack_cost <= net * payg_unit:
                lines.append({"item": "Copilot Studio capacity packs", "quantity": packs,
                              "unit_price": pack["price"], "monthly": pack_cost,
                              "source": pack["source"]})
            else:
                lines.append({"item": "Copilot Credits pay-as-you-go (estimate)",
                              "quantity": round(net), "unit_price": payg_unit,
                              "monthly": net * payg_unit,
                              "source": pricing["items"]["copilot_credit_payg"]["source"]})
            if pack["price"] is None:
                flags.append("Copilot Studio capacity pack price is not on Microsoft Learn. Pass "
                             "the customer's quote with --price copilot_studio_pack=NNN to compare "
                             "packs with pay-as-you-go.")

    # 5. Custom model-driven build comparison.
    custom = None
    if s.get("compare_custom_build"):
        seats = sum(int(g.get("users", 0)) for g in groups
                    if g.get("license") in SALES_LICENSES)
        p = pricing["items"]["power_apps_premium"]["price"]
        all_needs = set()
        for g in groups:
            if g.get("license") in SALES_LICENSES:
                all_needs |= set(g.get("needs", []))
        lost = []
        for need, text in (("forecasting", "built-in forecasting (Forecast configuration, "
                                            "premium forecasting)"),
                           ("sequences", "sales accelerator and sequences"),
                           ("predictive_scoring", "predictive lead and opportunity scoring"),
                           ("conversation_intelligence", "conversation intelligence"),
                           ("relationship_insights_from_exchange", "relationship analytics and "
                                                                   "who knows whom"),
                           ("sales_agent_crm_only", "Sales agent access without Microsoft 365 "
                                                    "Copilot"),
                           ("goal_management", "goal management (Goal is a restricted table)"),
                           ("linkedin", "the LinkedIn Sales Navigator solution for Sales")):
            if need in all_needs:
                lost.append(text)
        custom = {"seats": seats, "power_apps_premium_monthly": seats * p,
                  "capabilities_to_rebuild_or_lose": lost}
        notes.append("Custom build: Power Apps Premium covers custom tables, model-driven apps, "
                     "Dataverse and premium connectors. The Sales tables (lead, opportunity, "
                     "quote, order, invoice) and their logic ship with Dynamics 365 Sales; a "
                     "custom build designs and maintains its own, plus everything Microsoft "
                     "updates in Sales Hub. Read-only use of Sales data from a custom app needs "
                     "only a Power Apps license.")
        if seats >= 2000:
            flags.append("2,000 or more seats: the Power Apps Premium volume price may apply. "
                         "Confirm with the licensing partner.")

    missing = [l["item"] for l in lines if l["monthly"] is None]
    known = sum(l["monthly"] for l in lines if l["monthly"] is not None)
    if missing:
        flags.insert(0, "Missing prices: {}. The total covers only priced lines. Ask for "
                        "the customer's quote and pass it with --price key=value.".format(
                            "; ".join(missing)))
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "used_pricing_page": use_page, "lines": lines,
            "monthly_total_priced_lines": known, "annual_total_priced_lines": known * 12,
            "complete": not missing, "agents": agent_rows, "copilot": copilot,
            "custom_build": custom, "checks": checks, "flags": flags, "notes": notes}


def render(r):
    out = ["# Dynamics 365 Sales licensing estimate: {}".format(r["scenario"]), "",
           "US prices checked on {}. Excludes discounts and negotiated agreements. This is an "
           "estimate, not a quote.".format(r["pricing_checked_on"]), ""]
    if r["used_pricing_page"] or any(l["item"].startswith("Dynamics 365 Sales")
                                     and "pricing" in l.get("source", "") for l in r["lines"]):
        out += ["> Dynamics 365 Sales prices are US list prices from Microsoft's Sales pricing "
                "page, which says they may not reflect the actual list price for every currency, "
                "country or region. The customer's quote overrides them.", ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the sources in pricing.json before sharing "
                "this estimate.".format(age), ""]
    out += ["| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
    for l in r["lines"]:
        out.append("| {} | {:,} | {} | {} |".format(l["item"], l["quantity"],
                                                    money(l["unit_price"]), money(l["monthly"])))
    label = "Total" if r["complete"] else "Total of priced lines (incomplete)"
    out += ["| **{}** | | | **{}** |".format(label, money(r["monthly_total_priced_lines"])), "",
            "Annual: **{}**{}".format(money(r["annual_total_priced_lines"]),
                                      "" if r["complete"] else " (incomplete)"), ""]
    if r["agents"]:
        out += ["## Copilot Credits by agent", "",
                "| Agent | Credits per run | Runs a month | Microsoft 365 Copilot share | Billable credits |",
                "|---|---|---|---|---|"]
        for a in r["agents"]:
            out.append("| {agent} | {credits_per_run} | {runs_per_month:,.0f} | {m365_copilot_share:.0%} | {billable_credits:,} |".format(**a))
        c = r["copilot"]
        if c:
            out += ["", "Billable {:,}, included {:,}, net {:,} credits a month. Pay-as-you-go: {}. "
                    "Capacity packs needed: {} ({}).".format(
                        c["billable_credits"], c["included_credits"], c["net_credits"],
                        money(c["payg_monthly"]), c["packs_needed"], money(c["packs_monthly"]))]
        out.append("")
    if r["custom_build"]:
        cb = r["custom_build"]
        out += ["## Custom Power Apps model-driven build instead of Sales", "",
                "{} Sales seats as Power Apps Premium: {} a month.".format(
                    cb["seats"], money(cb["power_apps_premium_monthly"]))]
        if cb["capabilities_to_rebuild_or_lose"]:
            out.append("Capabilities the groups need that a custom build must rebuild or give up: "
                       + "; ".join(cb["capabilities_to_rebuild_or_lose"]) + ".")
        out.append("")
    if r["checks"]:
        out += ["## Licensing rules checked", ""] + ["- " + c for c in r["checks"]] + [""]
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?", help="scenario JSON file")
    ap.add_argument("--price", action="append", default=[],
                    help="key=value from the customer's quote, for example d365_sales_enterprise=95")
    ap.add_argument("--use-pricing-page", action="store_true",
                    help="use the Dynamics 365 Sales prices shown on Microsoft's pricing page")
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
            sys.exit("Unknown price key: {}. Known keys: {}".format(k, ", ".join(pricing["items"])))
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer quote (passed with --price)"
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing, args.use_pricing_page)
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
