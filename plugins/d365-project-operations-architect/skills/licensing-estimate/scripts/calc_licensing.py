#!/usr/bin/env python3
"""Dynamics 365 Project Operations licensing estimate from Microsoft published prices.

Usage:
  python3 calc_licensing.py scenario.json [--price key=value ...] [--json]
  python3 calc_licensing.py --example     # print an example scenario
  python3 calc_licensing.py --prices      # list price keys and where each comes from

Every price comes from pricing.json next to this script, which records the date
it was checked and a source URL for each figure. Three kinds of line appear:

  list price  Microsoft publishes the price (pricing page or Learn).
  quote       you passed the customer's price with --price key=value.
  needs quote Microsoft publishes no price (for example attach licenses, Team
              Members, Finance, Business Central, the Copilot Studio
              capacity pack). The line is
              excluded from the total and the total is marked incomplete.

The script never fills a missing price in.
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

LICENSE_KEYS = {
    "project_operations": "d365_project_operations",
    "project_operations_attach": "d365_project_operations_attach",
    "team_members": "d365_team_members",
    "finance": "d365_finance",
    "supply_chain": "d365_supply_chain",
    "business_central_essentials": "business_central_essentials",
    "business_central_premium": "business_central_premium",
}

EXAMPLE = {
    "name": "Contoso consulting",
    "deployment": "integrated_with_erp",
    "user_groups": [
        {"group": "Project managers", "license": "project_operations", "users": 35},
        {"group": "Resource managers", "license": "project_operations", "users": 6},
        {"group": "Salespeople building project quotes", "license": "project_operations", "users": 12},
        {"group": "Consultants (time, expenses, approvals only)", "license": "team_members", "users": 400},
        {"group": "Project accountants in Finance", "license": "finance", "users": 5}
    ],
    "agents": [
        {"name": "Time Entry Agent (production-ready preview)", "credits_per_month": None,
         "note": "Measure credits in a pilot."},
        {"name": "Approvals Agent (production-ready preview)", "conversations_per_month": 6000,
         "per_conversation": {"agent_action": 1}, "share_by_m365_copilot_users": 0.0}
    ],
    "custom_build_comparison": {"users": 53}
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "n/a" if x is None else "${:,.2f}".format(x)


def resolve(pricing, key):
    """Return (unit_price, status, source) for a price key."""
    item = pricing["items"][key]
    if item.get("price") is not None:
        status = "quote" if item.get("from_quote") else "list price"
        return item["price"], status, item.get("source")
    pub = item.get("published_list_price")
    if pub and pub.get("price") is not None:
        return pub["price"], "list price", pub.get("source")
    return None, "needs quote", item.get("source")


def credits_for(agent, rates):
    if agent.get("credits_per_month") is not None:
        return float(agent["credits_per_month"])
    pc = agent.get("per_conversation")
    if not pc:
        return None
    per = (pc.get("classic_answer", 0) * rates["classic_answer"]
           + pc.get("generative_answer", 0) * rates["generative_answer"]
           + pc.get("agent_action", 0) * rates["agent_action"]
           + pc.get("tenant_graph_grounding", 0) * rates["tenant_graph_grounding"]
           + pc.get("agent_flow_actions", 0) / 100.0 * rates["agent_flow_actions_per_100"]
           + pc.get("premium_reasoning_tokens", 0) / 1000.0 * rates["premium_reasoning_per_1000_tokens"]
           + pc.get("content_pages", 0) * rates["content_processing_per_page"])
    share = float(agent.get("share_by_m365_copilot_users", 0.0))
    return per * float(agent.get("conversations_per_month", 0)) * (1 - share)


def estimate(s, pricing):
    lines, flags, notes = [], [], []

    def add(label, qty, key):
        unit, status, source = resolve(pricing, key)
        monthly = None if unit is None else qty * unit
        lines.append({"item": label, "quantity": qty, "unit_price": unit,
                      "monthly": monthly, "status": status, "source": source})
        if unit is None:
            flags.append("{}: Microsoft publishes no list price. Ask for the customer's quote and "
                         "pass it with --price {}=NNN.".format(label, key))

    # 1. User licenses.
    full_users = 0
    groups = s.get("user_groups", [])
    for g in groups:
        lic = g.get("license")
        if lic not in LICENSE_KEYS:
            sys.exit("Unknown license '{}' in group '{}'. Use one of: {}".format(
                lic, g.get("group"), ", ".join(LICENSE_KEYS)))
        n = int(g.get("users", 0))
        if n:
            add("{}: {}".format(pricing["items"][LICENSE_KEYS[lic]]["label"], g.get("group")), n, LICENSE_KEYS[lic])
        if lic.startswith("project_operations"):
            full_users += n
    lics = {g.get("license") for g in groups}
    if "team_members" in lics:
        notes.append("Team Members cover the Project Operations Team Member app only (time, expenses in "
                     "Core, material usage, approvals). Anyone who manages projects, resources, quotes or "
                     "contracts needs a full Project Operations license.")
    if "project_operations_attach" in lics:
        notes.append("Attach pricing needs a qualifying Dynamics 365 base license assigned first. "
                     "Confirm eligibility in the Dynamics 365 Licensing Guide.")
    dep = s.get("deployment")
    if dep == "integrated_with_erp" and "finance" not in lics:
        flags.append("Integrated with ERP deployment, but no Finance users are listed. Project "
                     "accountants and anyone posting in Finance need Finance licenses.")
    if dep == "core" and ("finance" in lics or "supply_chain" in lics):
        notes.append("Core deployment does not use Finance for Project Operations; check why Finance "
                     "licenses are in this scenario.")
    if dep in ("core", "integrated_with_erp", "manufacturing", None):
        pass
    else:
        sys.exit("Unknown deployment '{}'. Use core, integrated_with_erp or manufacturing.".format(dep))

    # 3. Agents and Copilot Credits.
    rates = pricing["copilot_credit_rates"]
    credits_total, agent_rows = 0.0, []
    for ag in s.get("agents", []):
        c = credits_for(ag, rates)
        agent_rows.append({"agent": ag.get("name"),
                           "credits_per_month": None if c is None else round(c)})
        if c is None:
            flags.append("{}: no credit estimate. Microsoft bills it in Copilot Credits; measure "
                         "usage in a pilot and add credits_per_month.".format(ag.get("name")))
        else:
            credits_total += c
    copilot = None
    if credits_total:
        unit, _, src = resolve(pricing, "copilot_credit_payg")
        payg = credits_total * unit
        pack = pricing["items"]["copilot_studio_pack"]
        packs = math.ceil(credits_total / pack["credits_per_unit"])
        pack_cost = None if pack["price"] is None else packs * pack["price"]
        copilot = {"credits_per_month": round(credits_total), "payg_monthly": payg,
                   "packs_needed": packs, "packs_monthly": pack_cost}
        if pack_cost is not None and pack_cost <= payg:
            lines.append({"item": "Copilot Studio capacity packs", "quantity": packs,
                          "unit_price": pack["price"], "monthly": pack_cost, "status": "quote",
                          "source": pack.get("source")})
        else:
            lines.append({"item": "Copilot Credits, pay-as-you-go (estimate)",
                          "quantity": round(credits_total), "unit_price": unit, "monthly": payg,
                          "status": "list price", "source": src})
            if pack_cost is None:
                flags.append("Copilot Studio capacity pack price is not on Microsoft Learn. Pass "
                             "--price copilot_studio_pack=NNN to compare packs with pay-as-you-go.")
        notes.append("Prepaid Copilot Credit packs are consumed before pay-as-you-go; both can "
                     "be linked to the same environment.")

    priced = [l for l in lines if l["monthly"] is not None]
    total = sum(l["monthly"] for l in priced)
    incomplete = len(priced) != len(lines)

    # 5. Custom build comparison (not added to the total).
    comparison = None
    cb = s.get("custom_build_comparison")
    if cb and cb.get("users"):
        unit, status, src = resolve(pricing, "power_apps_premium")
        po_unit, _, _ = resolve(pricing, "d365_project_operations")
        n = int(cb["users"])
        comparison = {"users": n, "power_apps_premium_monthly": n * unit,
                      "project_operations_monthly": None if po_unit is None else n * po_unit}
        notes.append("Custom build comparison counts licenses only. Add the cost to build and "
                     "maintain pricing, resourcing, approvals and invoicing yourself, and check use "
                     "rights for Project Operations tables in the Licensing Guide.")

    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "lines": lines, "monthly_total": total, "annual_total": total * 12,
            "total_is_incomplete": incomplete, "full_project_operations_users": full_users,
            "agents": agent_rows, "copilot": copilot, "custom_build_comparison": comparison,
            "flags": flags, "notes": notes}


def render(r):
    out = ["# Project Operations licensing estimate: {}".format(r["scenario"]), "",
           "US list prices from Microsoft's pricing pages and Microsoft Learn, checked on {}. "
           "Excludes discounts and negotiated agreements. This is an estimate, not a quote.".format(
               r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the sources in pricing.json before sharing "
                "this estimate.".format(age), ""]
    out += ["| Item | Quantity | Unit price | Monthly | Price status |", "|---|---|---|---|---|"]
    for l in r["lines"]:
        out.append("| {} | {:,} | {} | {} | {} |".format(l["item"], l["quantity"],
                                                     money(l["unit_price"]), money(l["monthly"]), l["status"]))
    label = "Total of priced lines" if r["total_is_incomplete"] else "Total"
    out += ["| **{}** | | | **{}** | |".format(label, money(r["monthly_total"])), "",
            "Annual: **{}**{}".format(money(r["annual_total"]),
                                      " (incomplete: some lines need a quote)" if r["total_is_incomplete"] else ""), ""]
    c = r["custom_build_comparison"]
    if c:
        out += ["## Custom build comparison (licenses only)", "",
                "{} users on Power Apps Premium: {} per month. The same users on Project Operations: {} per month.".format(
                    c["users"], money(c["power_apps_premium_monthly"]), money(c["project_operations_monthly"])), ""]
    if r["copilot"]:
        k = r["copilot"]
        out += ["## Copilot Credits", "",
                "Billable credits per month: **{:,}**. Pay-as-you-go: {}. Capacity packs needed: {} ({}).".format(
                    k["credits_per_month"], money(k["payg_monthly"]), k["packs_needed"], money(k["packs_monthly"])), ""]
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    out += ["## Sources", ""] + sorted({"- " + l["source"] for l in r["lines"] if l.get("source")}) + [""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?")
    ap.add_argument("--price", action="append", default=[], help="key=value from the customer's quote")
    ap.add_argument("--json", action="store_true", help="print machine-readable output")
    ap.add_argument("--example", action="store_true", help="print an example scenario")
    ap.add_argument("--prices", action="store_true", help="list price keys and sources")
    args = ap.parse_args()
    pricing = load_pricing()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    if args.prices:
        for k in pricing["items"]:
            unit, status, src = resolve(pricing, k)
            print("{:34} {:>10}  {:12} {}".format(k, money(unit), status, src))
        return
    if not args.scenario:
        ap.error("pass a scenario file, or --example to see one")
    for kv in args.price:
        if "=" not in kv:
            sys.exit("Use --price key=value")
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: " + k + " (see --prices)")
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["from_quote"] = True
        pricing["items"][k]["source"] = "customer quote (passed with --price)"
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing)
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
