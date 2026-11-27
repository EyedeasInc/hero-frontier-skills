#!/usr/bin/env python3
"""AI governance licensing estimate from Microsoft published prices.

Usage:
  python3 calc_licensing.py scenario.json [--price key=value ...] [--json]
  python3 calc_licensing.py --example     # print an example scenario
  python3 calc_licensing.py --prices      # list price keys, prices and sources

What it computes:
  1. Microsoft Agent 365 licenses per user group, after removing users already
     covered by Agent 365 or Microsoft 365 E7.
  2. Optionally, for groups marked compare_e7, Microsoft 365 E7 versus the
     add-on path (E5 + Microsoft 365 Copilot + Agent 365). E5 has no published
     price in pricing.json, so the comparison runs only when you pass the
     customer's quoted price with --price m365_e5=NN. Microsoft 365 Copilot
     uses its $30 US list price unless a quote is passed with --price
     m365_copilot=NN.
  3. Copilot Credit pay-as-you-go cost for a monthly credit estimate.
  4. Metered items (Purview pay-as-you-go for non-Microsoft 365 AI,
     Defender for AI Services, Security Copilot SCUs) only when a quoted or
     calculator figure is passed; otherwise they are listed as quote needed.
  5. Rule checks: eligible base, Entra ID P1 for Conditional Access for
     agents, at least one licensed user, per user (not per agent) model,
     Restricted SharePoint Search retirement.

Every price comes from pricing.json next to this script, which records the
date it was checked and a source URL for each figure. Prices Microsoft does not
publish stay null and must come from the customer's quote. The script never
fills them in.
"""
import argparse
import json
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

EXAMPLE = {
    "name": "Contoso AI governance rollout",
    "agents_in_scope": 140,
    "user_groups": [
        {"group": "Agent owners and makers", "users": 120, "roles": ["own", "manage"],
         "license_agent_365": True, "already_agent_365_or_e7": 0, "eligible_base": True,
         "compare_e7": False},
        {"group": "Sponsors and approvers", "users": 35, "roles": ["sponsor"],
         "license_agent_365": True, "already_agent_365_or_e7": 5, "eligible_base": True,
         "compare_e7": True},
        {"group": "Employees using managed agents", "users": 2400, "roles": ["interact"],
         "license_agent_365": None, "already_agent_365_or_e7": 0, "eligible_base": True,
         "compare_e7": False}
    ],
    "conditional_access_for_agents": True,
    "entra_id_p1_confirmed": None,
    "copilot_credits_per_month": 150000,
    "metered": {"purview_payg_ai": True, "defender_ai_services": False},
    "security_copilot_scu": 0,
    "uses_restricted_sharepoint_search": False
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "quote needed" if x is None else "${:,.2f}".format(x)


def estimate(s, pricing):
    items = pricing["items"]
    p = {k: v["price"] for k, v in items.items()}
    lines, flags, notes, quote_needed, groups = [], [], [], [], []

    # 1. Agent 365 per user group.
    licensed_total = 0
    for g in s.get("user_groups", []):
        users = int(g.get("users", 0))
        covered = int(g.get("already_agent_365_or_e7", 0))
        need = max(0, users - covered)
        decision = g.get("license_agent_365")
        row = {"group": g.get("group"), "users": users, "already_covered": covered,
               "roles": g.get("roles", []), "decision": decision, "licenses": 0, "monthly": 0}
        if decision is True:
            row["licenses"] = need
            row["monthly"] = need * p["agent_365"]
            licensed_total += need + covered
            lines.append(("Microsoft Agent 365: " + str(g.get("group")), need, p["agent_365"],
                          need * p["agent_365"]))
        elif decision is None:
            flags.append("{}: no decision on Agent 365 licensing for this group (roles: {}). "
                         "Microsoft recommends a license for users who interact with, own, "
                         "manage or sponsor Agent 365 managed agents, and Entra requires one per "
                         "user to extend Entra security features to agents. Record the "
                         "customer's decision; this estimate leaves the group out."
                         .format(g.get("group"), ", ".join(g.get("roles", [])) or "unknown"))
        else:
            licensed_total += covered
        if g.get("eligible_base") is not True:
            flags.append("{}: eligible base not confirmed. Agent 365 is an add-on to Microsoft "
                         "E5/A5/Business Premium (or Defender Suite plus Purview Suite), or "
                         "included in Microsoft 365 E7.".format(g.get("group")))

        # 2. E7 comparison.
        if g.get("compare_e7"):
            e7 = users * p["m365_e7"]
            if p["m365_e5"] is None or p["m365_copilot"] is None:
                row["e7_comparison"] = {"e7_monthly": e7, "addon_path_monthly": None}
                missing = [k for k in ("m365_e5", "m365_copilot") if p[k] is None]
                quote_needed.append("{} (to compare E7 for {})"
                                    .format(" and ".join(missing), g.get("group")))
            else:
                addon = users * (p["m365_e5"] + p["m365_copilot"] + p["agent_365"])
                row["e7_comparison"] = {"e7_monthly": e7, "addon_path_monthly": addon,
                                        "cheaper": "Microsoft 365 E7" if e7 <= addon else
                                        "E5 + Copilot + Agent 365"}
                notes.append("{}: E7 also includes Microsoft Entra Suite, which the add-on path "
                             "does not. Compare on capability, not only price.".format(g.get("group")))
        groups.append(row)

    if licensed_total == 0:
        flags.append("No user holds or is planned to hold Agent 365 or E7. At least one licensed "
                     "user is needed to enable Agent 365 in the tenant.")
    if s.get("agents_in_scope"):
        notes.append("{} agents in scope do not need their own licenses: at general "
                     "availability Agent 365 is licensed per user, and agents managed or owned "
                     "by a licensed user are covered. The per agent instance model applied only "
                     "in the Frontier preview.".format(s["agents_in_scope"]))
    if s.get("conditional_access_for_agents") and s.get("entra_id_p1_confirmed") is not True:
        flags.append("Conditional Access for agents needs Microsoft Entra ID P1 (P2 for agent "
                     "risk policies) in addition to Agent 365. Confirm the customer's Entra "
                     "licensing.")
    if s.get("uses_restricted_sharepoint_search"):
        flags.append("Restricted SharePoint Search is retiring: new enablement is blocked from "
                     "July 31, 2026. Plan Restricted Content Discovery (included with Microsoft "
                     "365 Copilot through SharePoint Advanced Management) instead.")

    # 3. Copilot Credits.
    credits = s.get("copilot_credits_per_month")
    if credits:
        cost = float(credits) * p["copilot_credit_payg"]
        lines.append(("Copilot Credits pay-as-you-go (estimate)", int(credits),
                      p["copilot_credit_payg"], cost))
        notes.append("Copilot Credit volumes should come from the agent design (use the "
                     "estimate-licensing skill in power-platform-architect for per agent "
                     "rates). Prepaid capacity packs have no published price here.")

    # 4. Metered items.
    metered = s.get("metered", {})
    for key in ("purview_payg_ai", "defender_ai_services"):
        if metered.get(key):
            if p[key] is None:
                quote_needed.append("{} ({})".format(key, items[key]["label"]))
                lines.append((items[key]["label"], 1, None, None))
            else:
                lines.append((items[key]["label"], 1, p[key], p[key]))
    scu = int(s.get("security_copilot_scu", 0) or 0)
    if scu:
        if p["security_copilot_scu"] is None:
            quote_needed.append("security_copilot_scu")
            lines.append((items["security_copilot_scu"]["label"], scu, None, None))
        else:
            lines.append((items["security_copilot_scu"]["label"], scu, p["security_copilot_scu"],
                          scu * p["security_copilot_scu"]))

    known = sum(l[3] for l in lines if l[3] is not None)
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "lines": [{"item": l[0], "quantity": l[1], "unit_price": l[2], "monthly": l[3]}
                      for l in lines],
            "monthly_total_known": known, "annual_total_known": known * 12,
            "total_is_partial": any(l[3] is None for l in lines),
            "user_groups": groups, "flags": flags, "notes": notes,
            "quote_needed": sorted(set(quote_needed)),
            "sources": {k: items[k]["source"] for k in items}}


def render(r):
    out = ["# AI governance licensing estimate: {}".format(r["scenario"]), "",
           "US list prices that Microsoft publishes, checked on {}. This is an estimate, not a "
           "quote.".format(r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the sources in pricing.json before sharing "
                "this estimate.".format(age), ""]
    out += ["| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
    for l in r["lines"]:
        out.append("| {} | {:,} | {} | {} |".format(l["item"], l["quantity"],
                                                   money(l["unit_price"]), money(l["monthly"])))
    label = "Known monthly total" + (" (partial: some items need a quote)"
                                     if r["total_is_partial"] else "")
    out += ["", "**{}: {}**, annual {}".format(label, money(r["monthly_total_known"]),
                                               money(r["annual_total_known"])), ""]
    cmp_rows = [g for g in r["user_groups"] if "e7_comparison" in g]
    if cmp_rows:
        out += ["## Microsoft 365 E7 comparison", "",
                "| Group | Users | E7 monthly | E5 + Copilot + Agent 365 monthly |", "|---|---|---|---|"]
        for g in cmp_rows:
            c = g["e7_comparison"]
            out.append("| {} | {:,} | {} | {} |".format(g["group"], g["users"],
                                                      money(c["e7_monthly"]),
                                                      money(c["addon_path_monthly"])))
        out.append("")
    if r["quote_needed"]:
        out += ["## Quote needed", ""] + ["- " + q for q in r["quote_needed"]] + [""]
    if r["flags"]:
        out += ["## Check before you share", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    out += ["List prices exclude enterprise agreements, education, nonprofit, government and "
            "negotiated discounts. Confirm with your Microsoft licensing partner before you "
            "budget."]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog=__doc__.split("\n\n", 1)[1])
    ap.add_argument("scenario", nargs="?", help="scenario JSON file")
    ap.add_argument("--example", action="store_true", help="print an example scenario and exit")
    ap.add_argument("--prices", action="store_true", help="list price keys and sources and exit")
    ap.add_argument("--price", action="append", default=[],
                    help="customer quote for a price key, for example m365_copilot=NN")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    a = ap.parse_args(argv)
    pricing = load_pricing()
    if a.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if a.prices:
        for k, v in pricing["items"].items():
            print("{:24} {:>14} {:16} {}".format(k, money(v["price"]), v["unit"], v["source"]))
        return 0
    if not a.scenario:
        ap.error("give a scenario file, or use --example")
    for kv in a.price:
        if "=" not in kv:
            ap.error("--price needs key=value")
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            ap.error("unknown price key {} (see --prices)".format(k))
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer quote"
    with open(a.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing)
    print(json.dumps(r, indent=2) if a.json else render(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
