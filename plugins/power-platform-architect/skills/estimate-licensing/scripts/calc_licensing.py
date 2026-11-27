#!/usr/bin/env python3
"""Power Platform licensing estimate from Microsoft Learn list prices.

Usage:
  python3 calc_licensing.py scenario.json [--price copilot_studio_pack=NNN] [--json]
  python3 calc_licensing.py --example     # print an example scenario

Every price comes from pricing.json next to this script, which records the
date it was checked and the Learn URL for each figure. Prices that Learn does
not state (for example the Copilot Studio capacity pack) must be passed with
--price from the customer's quote; the script never fills them in.
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

EXAMPLE = {
    "name": "Contoso field service",
    "user_groups": [
        {"group": "Technicians", "licensed_users": 120, "monthly_active": 110,
         "apps_used": 2, "already_premium": 0},
        {"group": "Back office", "licensed_users": 25, "monthly_active": 25,
         "apps_used": 3, "already_premium": 5},
        {"group": "Occasional approvers", "licensed_users": 300, "monthly_active": 40,
         "apps_used": 1, "already_premium": 0}
    ],
    "automation": {"automate_premium_users": 4, "process_licenses": 1, "hosted_process": 0},
    "agents": [
        {"name": "Service desk agent", "conversations_per_month": 2000,
         "per_conversation": {"classic_answer": 2, "generative_answer": 3, "agent_action": 2,
                              "tenant_graph_grounding": 0, "agent_flow_actions": 10,
                              "premium_reasoning_tokens": 0, "content_pages": 0},
         "share_by_m365_copilot_users": 0.0}
    ],
    "dataverse": {"database_gb": 8, "file_gb": 60, "log_gb": 2,
                  "tenant_default_database_gb": None, "tenant_default_file_gb": None},
    "power_pages": {"note": "Use pp-licensing in the powerpages-non-spa-site plugin for sites."}
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "n/a" if x is None else "${:,.2f}".format(x)


def price(pricing, key):
    return pricing["items"][key]["price"]


def estimate(s, pricing):
    lines, flags, notes = [], [], []
    p_premium = price(pricing, "power_apps_premium")
    p_payg = price(pricing, "power_apps_payg")

    # 1. Apps: per user versus pay-as-you-go, per group.
    premium_count = 0
    group_rows = []
    for g in s.get("user_groups", []):
        need = max(0, int(g.get("licensed_users", 0)) - int(g.get("already_premium", 0)))
        active = max(0, int(g.get("monthly_active", 0)) - int(g.get("already_premium", 0)))
        apps = max(1, int(g.get("apps_used", 1)))
        per_user = need * p_premium
        payg = active * apps * p_payg
        best = "Power Apps Premium" if per_user <= payg else "Pay-as-you-go"
        group_rows.append({"group": g.get("group"), "users_to_license": need,
                           "monthly_active": active, "apps": apps,
                           "premium_monthly": per_user, "payg_monthly": payg, "cheaper": best})
        if best == "Power Apps Premium":
            premium_count += need
            lines.append(("Power Apps Premium: " + str(g.get("group")), need, p_premium, per_user))
        else:
            lines.append(("Power Apps pay-as-you-go: " + str(g.get("group")),
                          active * apps, p_payg, payg))
            notes.append("{}: pay-as-you-go needs the environment linked to an Azure "
                         "subscription. Users who already hold Power Apps Premium are not counted "
                         "by the meter, so premium and pay-as-you-go users can share an "
                         "environment. Per-license Dataverse capacity does not apply to a "
                         "pay-as-you-go environment (it gets 1 GB database and 1 GB file, then "
                         "meters).".format(g.get("group")))
    total_users = sum(int(g.get("licensed_users", 0)) for g in s.get("user_groups", []))
    if total_users >= 2000:
        flags.append("2,000 or more users: the Power Apps Premium volume price "
                     "(${}) may apply to new licenses. Confirm with the customer's "
                     "licensing partner.".format(price(pricing, "power_apps_premium_volume")))

    # 2. Automation.
    a = s.get("automation", {})
    for key, label in (("automate_premium_users", "power_automate_premium"),
                       ("process_licenses", "power_automate_process"),
                       ("hosted_process", "power_automate_hosted_process")):
        n = int(a.get(key, 0))
        if n:
            unit = price(pricing, label)
            lines.append((pricing["items"][label]["label"], n, unit, n * unit))

    # 3. Copilot Credits.
    rates = pricing["copilot_credit_rates"]
    credits_total = 0.0
    agent_rows = []
    for ag in s.get("agents", []):
        pc = ag.get("per_conversation", {})
        per = (pc.get("classic_answer", 0) * rates["classic_answer"]
               + pc.get("generative_answer", 0) * rates["generative_answer"]
               + pc.get("agent_action", 0) * rates["agent_action"]
               + pc.get("tenant_graph_grounding", 0) * rates["tenant_graph_grounding"]
               + pc.get("agent_flow_actions", 0) / 100.0 * rates["agent_flow_actions_per_100"]
               + pc.get("premium_reasoning_tokens", 0) / 1000.0 * rates["premium_reasoning_per_1000_tokens"]
               + pc.get("content_pages", 0) * rates["content_processing_per_page"])
        conv = float(ag.get("conversations_per_month", 0))
        share = float(ag.get("share_by_m365_copilot_users", 0.0))
        billable = per * conv * (1 - share)
        credits_total += billable
        agent_rows.append({"agent": ag.get("name"), "credits_per_conversation": round(per, 2),
                           "conversations": conv, "m365_copilot_share": share,
                           "billable_credits": round(billable)})
        if share:
            notes.append("{}: the Microsoft 365 Copilot share is excluded only for interactive "
                         "use under the licensed user's identity. Autonomous runs are always "
                         "billed.".format(ag.get("name")))
    copilot = None
    if credits_total:
        payg = credits_total * price(pricing, "copilot_credit_payg")
        pack = pricing["items"]["copilot_studio_pack"]
        packs = math.ceil(credits_total / pack["credits_per_unit"])
        pack_cost = None if pack["price"] is None else packs * pack["price"]
        copilot = {"credits_per_month": round(credits_total), "payg_monthly": payg,
                   "packs_needed": packs, "packs_monthly": pack_cost}
        if pack_cost is None:
            flags.append("Copilot Studio capacity pack price is not on Microsoft Learn. Pass "
                         "the customer's quote with --price copilot_studio_pack=NNN to compare "
                         "packs with pay-as-you-go.")
            lines.append(("Copilot Studio pay-as-you-go (estimate)", round(credits_total),
                          price(pricing, "copilot_credit_payg"), payg))
        elif pack_cost <= payg:
            lines.append(("Copilot Studio capacity packs", packs, pack["price"], pack_cost))
            notes.append("Prepaid packs are enforced at 125 percent of tenant credits. Link a "
                         "pay-as-you-go plan as an overflow so agents are not blocked.")
        else:
            lines.append(("Copilot Studio pay-as-you-go (estimate)", round(credits_total),
                          price(pricing, "copilot_credit_payg"), payg))

    # 4. Dataverse capacity: accrued from licenses versus need.
    acc = pricing["dataverse_accrual_mb"]
    db_mb = premium_count * acc["power_apps_premium"]["database"]
    file_mb = premium_count * acc["power_apps_premium"]["file"]
    db_mb += int(a.get("automate_premium_users", 0)) * acc["power_automate_premium"]["database"]
    file_mb += int(a.get("automate_premium_users", 0)) * acc["power_automate_premium"]["file"]
    db_mb += int(a.get("process_licenses", 0)) * acc["power_automate_process"]["database"]
    file_mb += int(a.get("process_licenses", 0)) * acc["power_automate_process"]["file"]
    dv = s.get("dataverse", {})
    dv_out = {"accrued_database_gb": round(db_mb / 1024, 2),
              "accrued_file_gb": round(file_mb / 1024, 2),
              "needed_database_gb": dv.get("database_gb"), "needed_file_gb": dv.get("file_gb"),
              "needed_log_gb": dv.get("log_gb")}
    if dv.get("tenant_default_database_gb") is None:
        flags.append("Tenant default Dataverse capacity is unknown. Read it in the Power "
                     "Platform admin center (Licensing > Dataverse) and add it to the scenario; "
                     "until then the capacity check counts license accruals only.")
    base_db = dv.get("tenant_default_database_gb") or 0
    base_file = dv.get("tenant_default_file_gb") or 0
    for kind, need, have in (("database", dv.get("database_gb"), base_db + db_mb / 1024),
                             ("file", dv.get("file_gb"), base_file + file_mb / 1024)):
        if need is not None and need > have:
            dv_out["shortfall_" + kind + "_gb"] = round(need - have, 2)
            flags.append("Dataverse {} need ({} GB) exceeds known entitlement ({:.2f} GB). "
                         "Options: buy capacity add-ons (price from the customer's quote) or "
                         "bill the environment pay-as-you-go at ${}/GB/month above 1 GB."
                         .format(kind, need, have, price(pricing, "dataverse_" + kind + "_payg")))
    if dv.get("log_gb"):
        notes.append("Log capacity is separate and is used only when auditing is on. Licenses "
                     "add no log capacity.")

    total = sum(l[3] for l in lines)
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "lines": [{"item": l[0], "quantity": l[1], "unit_price": l[2], "monthly": l[3]}
                      for l in lines],
            "monthly_total": total, "annual_total": total * 12,
            "user_groups": group_rows, "agents": agent_rows, "copilot": copilot,
            "dataverse": dv_out, "flags": flags, "notes": notes}


def render(r):
    out = ["# Licensing estimate: {}".format(r["scenario"]), "",
           "US list prices checked against Microsoft Learn on {}. Excludes discounts and "
           "negotiated agreements. This is an estimate, not a quote.".format(r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the Learn sources in pricing.json before "
                "sharing this estimate.".format(age), ""]
    out += ["| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
    for l in r["lines"]:
        out.append("| {} | {:,} | {} | {} |".format(l["item"], l["quantity"], money(l["unit_price"]), money(l["monthly"])))
    out += ["| **Total** | | | **{}** |".format(money(r["monthly_total"])), "",
            "Annual: **{}**".format(money(r["annual_total"])), ""]
    if r["user_groups"]:
        out += ["## Per user or pay-as-you-go, by group", "",
                "| Group | Users to license | Monthly active | Apps | Premium | Pay-as-you-go | Cheaper |",
                "|---|---|---|---|---|---|---|"]
        for g in r["user_groups"]:
            out.append("| {group} | {users_to_license} | {monthly_active} | {apps} | {p} | {q} | {cheaper} |".format(
                p=money(g["premium_monthly"]), q=money(g["payg_monthly"]), **g))
        out.append("")
    if r["copilot"]:
        c = r["copilot"]
        out += ["## Copilot Credits", "",
                "Billable credits per month: **{:,}**. Pay-as-you-go: {}. Capacity packs needed: {} ({}).".format(
                    c["credits_per_month"], money(c["payg_monthly"]), c["packs_needed"], money(c["packs_monthly"])), ""]
    d = r["dataverse"]
    out += ["## Dataverse capacity", "",
            "Accrued from licenses: {} GB database, {} GB file. Needed: {} GB database, {} GB file, {} GB log.".format(
                d["accrued_database_gb"], d["accrued_file_gb"], d["needed_database_gb"], d["needed_file_gb"], d["needed_log_gb"]), ""]
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?")
    ap.add_argument("--price", action="append", default=[], help="key=value from the customer's quote")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--example", action="store_true")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    if not args.scenario:
        ap.error("pass a scenario file, or --example to see one")
    pricing = load_pricing()
    for kv in args.price:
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
