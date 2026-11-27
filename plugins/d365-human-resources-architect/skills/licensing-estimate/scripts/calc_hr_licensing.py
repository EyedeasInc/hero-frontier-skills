#!/usr/bin/env python3
"""Dynamics 365 Human Resources licensing estimate from Microsoft published prices.

Usage:
  python3 calc_hr_licensing.py scenario.json [--price d365_team_members=NNN] [--json]
  python3 calc_hr_licensing.py --example     # print an example scenario

What it computes:
  - user licenses per group (Human Resources, Human Resources Self Service,
    Human Resources attach, Team Members), with a self service versus Team
    Members comparison when both prices are known;
  - Recruiting add-on extras (Power Automate Premium for flow owners, Power
    Pages pay-as-you-go when the careers site goes beyond included use rights);
  - Copilot Credits for HR agents (Onboarding agent, Employee Self-Service
    agent, custom Copilot Studio agents) and for Dynamics 365 ERP MCP tool
    calls from agent clients other than Copilot Studio;
  - the monthly and annual total of every line that has a published price,
    and a list of lines that still need the customer's quote.

Every price comes from pricing.json next to this script, which records the date
it was checked and the source URL for each figure. Prices Microsoft does not
publish (attach licenses, Team Members, Copilot Studio capacity packs) stay
empty until you pass the customer's quote with --price; the script never
fills them in.
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

LICENSE_KEYS = {
    "hr_full": "d365_human_resources_full",
    "hr_self_service": "d365_human_resources_self_service",
    "hr_attach": "d365_human_resources_attach",
    "team_members": "d365_team_members",
}

EXAMPLE = {
    "name": "Contoso HR on finance and operations",
    "user_groups": [
        {"group": "HR team (HR manager and HR assistant roles)", "count": 14, "license": "hr_full"},
        {"group": "Payroll and finance users who already hold Dynamics 365 Finance", "count": 4,
         "license": "hr_attach"},
        {"group": "Employees (Employee self service only)", "count": 2300, "license": "hr_self_service"},
        {"group": "People managers (Manager self service)", "count": 280, "license": "hr_self_service"}
    ],
    "system_administrators": 2,
    "recruiting": {
        "enabled": True,
        "power_automate_premium_users": 2,
        "careers_site_beyond_included_rights": False,
        "careers_site_authenticated_monthly": 0,
        "careers_site_anonymous_monthly": 0
    },
    "agents": [
        {"name": "Onboarding agent (preview) for HR and new hires", "conversations_per_month": 60,
         "per_conversation": {"classic_answer": 0, "generative_answer": 4, "agent_action": 6,
                              "tenant_graph_grounding": 0, "agent_flow_actions": 0},
         "share_by_m365_copilot_users": 0.0},
        {"name": "Ask HR agent (Copilot Studio, ERP MCP tools)", "conversations_per_month": 3000,
         "per_conversation": {"classic_answer": 1, "generative_answer": 2, "agent_action": 2,
                              "tenant_graph_grounding": 0, "agent_flow_actions": 0},
         "share_by_m365_copilot_users": 0.6}
    ],
    "erp_mcp_other_clients": {"tool_calls_per_month": 0}
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "quote needed" if x is None else "${:,.2f}".format(x)


def item(pricing, key):
    return pricing["items"][key]


def estimate(s, pricing):
    lines, quotes, flags, notes = [], [], [], []

    def add(label, qty, key=None, unit_price=None):
        p = unit_price if key is None else item(pricing, key)["price"]
        if p is None:
            quotes.append({"item": label, "quantity": qty, "price_key": key})
            lines.append({"item": label, "quantity": qty, "unit_price": None, "monthly": None})
        else:
            lines.append({"item": label, "quantity": qty, "unit_price": p, "monthly": qty * p})

    # 1. User licenses per group.
    counts = {k: 0 for k in LICENSE_KEYS}
    for g in s.get("user_groups", []):
        lic = g.get("license")
        if lic not in LICENSE_KEYS:
            sys.exit("Unknown license '{}' in group '{}'. Use one of: {}".format(
                lic, g.get("group"), ", ".join(LICENSE_KEYS)))
        n = max(0, int(g.get("count", 0)))
        counts[lic] += n
        key = LICENSE_KEYS[lic]
        add("{}: {}".format(item(pricing, key)["label"], g.get("group")), n, key)

    if counts["hr_attach"]:
        flags.append("Attach licenses need a qualifying base license on the same user (assign the "
                     "base first, then the attach). Confirm eligibility in the Dynamics 365 "
                     "Licensing Guide and pass the quoted price with --price "
                     "d365_human_resources_attach=NNN.")
    ss_users = counts["hr_self_service"] + counts["team_members"]
    p_ss = item(pricing, "d365_human_resources_self_service")["price"]
    p_tm = item(pricing, "d365_team_members")["price"]
    comparison = None
    if ss_users:
        comparison = {"self_service_users": ss_users,
                      "hr_self_service_monthly": None if p_ss is None else ss_users * p_ss,
                      "team_members_monthly": None if p_tm is None else ss_users * p_tm}
        if p_tm is None:
            notes.append("Self service versus Team Members: Team Members has no published price. "
                         "Pass the quote with --price d365_team_members=NNN to compare. Which "
                         "license fits depends on the roles the users hold and the Licensing Guide, "
                         "not on price alone.")
    if counts["hr_full"] and ss_users and counts["hr_full"] > ss_users:
        flags.append("More full Human Resources licenses than self service users. Check that "
                     "employees who only use Employee self service are not holding HR roles.")
    if int(s.get("system_administrators", 0)):
        notes.append("{} system administrators are exempt from license requirements and are not "
                     "counted. Do not use the System Administrator role to give HR staff "
                     "access.".format(int(s["system_administrators"])))

    # 2. Recruiting add-on extras.
    r = s.get("recruiting", {})
    if r.get("enabled"):
        if not (counts["hr_self_service"] or counts["hr_full"] or counts["hr_attach"]):
            flags.append("The Recruiting solutions need at least the Human Resources Self Service "
                         "license. None is counted.")
        pa = int(r.get("power_automate_premium_users", 0))
        if pa:
            add(item(pricing, "power_automate_premium")["label"] + ": Recruiting and Careers flows",
                pa, "power_automate_premium")
        elif counts["hr_self_service"] and not counts["hr_full"]:
            flags.append("Recruiting with only the Self Service license also needs a Power "
                         "Automate license. Add power_automate_premium_users or record why the "
                         "included rights are enough.")
        if r.get("careers_site_beyond_included_rights"):
            auth = int(r.get("careers_site_authenticated_monthly", 0))
            anon = int(r.get("careers_site_anonymous_monthly", 0))
            if auth:
                add("Power Pages authenticated: careers site", auth, "power_pages_payg_authenticated")
            if anon:
                add("Power Pages anonymous: careers site", anon, "power_pages_payg_anonymous")
            notes.append("Careers site priced pay-as-you-go above the included Power Pages rights. "
                         "Confirm the included capacity with the Licensing Guide; capacity packs "
                         "may be cheaper (use pp-licensing in the powerpages-non-spa-site plugin).")
        notes.append("LinkedIn job posting needs the customer's own LinkedIn Recruiter or job "
                     "posting contract, bought from LinkedIn. It is not in this total.")

    # 3. Copilot Credits.
    rates = pricing["copilot_credit_rates"]
    agent_rows, credits = [], 0.0
    for ag in s.get("agents", []):
        pc = ag.get("per_conversation", {})
        per = (pc.get("classic_answer", 0) * rates["classic_answer"]
               + pc.get("generative_answer", 0) * rates["generative_answer"]
               + pc.get("agent_action", 0) * rates["agent_action"]
               + pc.get("tenant_graph_grounding", 0) * rates["tenant_graph_grounding"]
               + pc.get("agent_flow_actions", 0) / 100.0 * rates["agent_flow_actions_per_100"])
        conv = float(ag.get("conversations_per_month", 0))
        share = min(1.0, max(0.0, float(ag.get("share_by_m365_copilot_users", 0.0))))
        billable = per * conv * (1 - share)
        credits += billable
        agent_rows.append({"agent": ag.get("name"), "credits_per_conversation": round(per, 2),
                           "conversations": conv, "m365_copilot_share": share,
                           "billable_credits": round(billable)})
        if share:
            notes.append("{}: the Microsoft 365 Copilot share is excluded only for interactive use "
                         "under the licensed user's own identity. Autonomous runs are always "
                         "billed.".format(ag.get("name")))
    mcp_calls = int(s.get("erp_mcp_other_clients", {}).get("tool_calls_per_month", 0))
    mcp_credits = mcp_calls * pricing["erp_mcp"]["credits_per_tool_call_other_clients"]
    if mcp_calls:
        credits += mcp_credits
        notes.append("ERP MCP tool calls from agent clients other than Copilot Studio bill 0.1 "
                     "Copilot Credit each, plus the client's own model costs (not included). The "
                     "premium exemption covers Finance Premium and Supply Chain Management Premium "
                     "users only.")
    copilot = None
    if credits:
        payg = credits * item(pricing, "copilot_credit_payg")["price"]
        pack = item(pricing, "copilot_studio_pack")
        packs = math.ceil(credits / pack["credits_per_unit"])
        pack_cost = None if pack["price"] is None else packs * pack["price"]
        copilot = {"credits_per_month": round(credits), "erp_mcp_credits": round(mcp_credits, 1),
                   "payg_monthly": payg, "packs_needed": packs, "packs_monthly": pack_cost}
        if pack_cost is not None and pack_cost <= payg:
            add("Copilot Studio capacity packs", packs, "copilot_studio_pack")
            notes.append("Prepaid packs are enforced at 125 percent of tenant credits. Link a "
                         "pay-as-you-go plan as overflow so HR agents are not blocked.")
        else:
            add("Copilot Studio pay-as-you-go (estimate)", round(credits), "copilot_credit_payg")
            if pack_cost is None:
                notes.append("Copilot Studio capacity pack price is not published. Pass the quote "
                             "with --price copilot_studio_pack=NNN to compare with pay-as-you-go.")
        notes.append("The Onboarding agent is in preview and needs a Copilot Studio license; the "
                     "Employee Self-Service agent needs Microsoft 365 Copilot for users or Copilot "
                     "Studio capacity.")

    notes.append("Additional sandbox environments and operations database or file capacity beyond "
                 "the subscription are not in this total; price them from the customer's quote.")
    priced = [l for l in lines if l["monthly"] is not None]
    total = sum(l["monthly"] for l in priced)
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "lines": lines, "monthly_total_published": total, "annual_total_published": total * 12,
            "complete": not quotes, "quotes_needed": quotes,
            "self_service_comparison": comparison, "agents": agent_rows, "copilot": copilot,
            "license_counts": counts, "flags": flags, "notes": notes,
            "sources": sorted({v["source"] for v in pricing["items"].values()})}


def render(r):
    out = ["# Licensing estimate: {}".format(r["scenario"]), "",
           "US prices from Microsoft's published pricing pages and Microsoft Learn, checked on {}. "
           "Excludes discounts and negotiated agreements. This is an estimate, not a quote."
           .format(r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the sources in pricing.json before sharing "
                "this estimate.".format(age), ""]
    out += ["| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
    for l in r["lines"]:
        out.append("| {} | {:,} | {} | {} |".format(l["item"], l["quantity"], money(l["unit_price"]),
                                                   money(l["monthly"])))
    label = "Total of published prices" if not r["complete"] else "Total"
    out += ["| **{}** | | | **{}** |".format(label, money(r["monthly_total_published"])), "",
            "Annual: **{}**".format(money(r["annual_total_published"])), ""]
    if not r["complete"]:
        out += ["**Incomplete:** {} line(s) need the customer's quote, so the total above is a floor, "
                "not the full cost.".format(len(r["quotes_needed"])), ""]
        out += ["## Quotes needed", ""]
        for q in r["quotes_needed"]:
            out.append("- {} (quantity {:,}): pass `--price {}=NNN`".format(q["item"], q["quantity"],
                                                                           q["price_key"]))
        out.append("")
    c = r["self_service_comparison"]
    if c:
        out += ["## Self service users", "",
                "{:,} users on self service: Human Resources Self Service {} per month; Team Members {} "
                "per month.".format(c["self_service_users"], money(c["hr_self_service_monthly"]),
                                    money(c["team_members_monthly"])), ""]
    if r["copilot"]:
        k = r["copilot"]
        out += ["## Copilot Credits", "",
                "Billable credits per month: **{:,}** (of which ERP MCP tool calls: {}). "
                "Pay-as-you-go: {}. Capacity packs needed: {} ({}).".format(
                    k["credits_per_month"], k["erp_mcp_credits"], money(k["payg_monthly"]),
                    k["packs_needed"], money(k["packs_monthly"])), ""]
        if r["agents"]:
            out += ["| Agent | Credits per conversation | Conversations | M365 Copilot share | Billable credits |",
                    "|---|---|---|---|---|"]
            for a in r["agents"]:
                out.append("| {agent} | {credits_per_conversation} | {conversations:,.0f} | "
                           "{m365_copilot_share} | {billable_credits:,} |".format(**a))
            out.append("")
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    out += ["## Sources", ""] + ["- " + s for s in r["sources"]] + [""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?", help="scenario JSON file")
    ap.add_argument("--price", action="append", default=[],
                    help="key=value from the customer's quote, for example d365_team_members=NNN")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--example", action="store_true", help="print an example scenario and exit")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    if not args.scenario:
        ap.error("pass a scenario file, or --example to see one")
    pricing = load_pricing()
    for kv in args.price:
        if "=" not in kv:
            sys.exit("--price needs key=value")
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: {}. Known keys: {}".format(k, ", ".join(pricing["items"])))
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer quote (passed with --price)"
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing)
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
