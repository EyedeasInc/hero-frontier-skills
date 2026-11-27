#!/usr/bin/env python3
"""Dynamics 365 finance and operations licensing estimate.

Usage:
  python3 calc_fo_licensing.py scenario.json [--price d365_finance=NNN ...]
                               [--use-pricing-page] [--json]
  python3 calc_fo_licensing.py --example     # print an example scenario

What it computes:
  * one base license per user (the highest value app the persona needs) plus
    an attach license for every further app, per persona;
  * Team Members and Operations - Activity lines for light personas;
  * Commerce tenant add-ons;
  * Power Platform Requests (PPR), the AOS ceiling they buy in unified
    environments, and accrued operations database capacity;
  * Copilot Credits for agents that call the Dynamics 365 ERP MCP server,
    split by Copilot Studio and other agent clients, with the Premium and
    Microsoft 365 Copilot exemptions.

Prices come from pricing.json next to this script. Microsoft Learn publishes
no list prices for finance and operations user licenses; base licenses use the
US list prices shown on Microsoft's product pricing pages, which say they are
informational, and every such line is labelled "pricing page reference". The
customer's quote, passed with --price, overrides them. --use-pricing-page is
kept for older scenarios and changes nothing now that items hold the prices. The script never invents a price: a line
without a price is excluded from the total and the total is marked incomplete.
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
APPS = ("finance", "supply_chain", "commerce", "project_operations")
PREMIUM_APPS = ("finance", "supply_chain")
LIGHT = {"team_members": "d365_team_members", "operations_activity": "d365_operations_activity"}

EXAMPLE = {
    "name": "Contoso Manufacturing",
    "personas": [
        {"persona": "Accountants and controllers", "users": 25, "apps": ["finance"]},
        {"persona": "Buyers who also match vendor invoices", "users": 12,
         "apps": ["supply_chain", "finance"]},
        {"persona": "Planners", "users": 6, "apps": ["supply_chain"], "edition": "premium"},
        {"persona": "Warehouse workers", "users": 40, "license": "operations_activity"},
        {"persona": "Approvers and requesters", "users": 150, "license": "team_members"}
    ],
    "tenant_addons": {"commerce_ecommerce_addon": 0, "commerce_headless_addon": 0},
    "capacity": {
        "ppr_addon_packs": 0,
        "operations_database_gb_needed": 150,
        "tenant_default_operations_database_gb": None
    },
    "agents": [
        {"name": "Supplier follow-up agent (Copilot Studio)", "client": "copilot_studio",
         "tool_calls_per_month": 4000, "share_by_m365_copilot_users": 0.0},
        {"name": "Controller assistant in GitHub Copilot", "client": "other",
         "tool_calls_per_month": 30000, "share_by_premium_users": 0.0}
    ]
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "price from quote" if x is None else "${:,.2f}".format(x)


def item_key(app, premium):
    base = "d365_" + app
    return base + "_premium" if premium and app in PREMIUM_APPS else base


def choose_base(apps, premium, explicit, items, flags, persona):
    keys = {a: item_key(a, premium) for a in apps}
    if explicit:
        if explicit not in apps:
            flags.append("{}: base '{}' is not in its apps {}; using it anyway, check the "
                         "persona.".format(persona, explicit, apps))
        return explicit
    priced = [a for a in apps if items[keys[a]]["price"] is not None]
    if len(priced) == len(apps):
        top = max(items[keys[a]]["price"] for a in apps)
        best = [a for a in apps if items[keys[a]]["price"] == top]
    else:
        top = max(items[keys[a]]["rank"] for a in apps)
        best = [a for a in apps if items[keys[a]]["rank"] == top]
    if len(best) > 1:
        flags.append("{}: apps {} rank or price equally. Microsoft assigns "
                     "the highest value app as base; confirm the base with the licensing "
                     "partner (set \"base\" in the scenario). Using '{}'."
                     .format(persona, best, best[0]))
    return best[0]


def estimate(s, pricing, used_reference):
    items = pricing["items"]
    cap = pricing["capacity_rules"]
    ag_rules = pricing["agent_rules"]
    lines, flags, notes, rows = [], [], [], []
    base_count = attach_count = light_count = premium_users = 0

    def add(key, qty, label_suffix=""):
        it = items[key]
        unit = it["price"]
        monthly = None if unit is None else unit * qty
        label = it["label"] + label_suffix
        if key in used_reference:
            label += " (pricing page reference)"
        lines.append({"item": label, "key": key, "quantity": qty, "unit_price": unit,
                      "monthly": monthly})

    tally = {}
    for p in s.get("personas", []):
        name = p.get("persona", "persona")
        users = max(0, int(p.get("users", 0)) - int(p.get("already_licensed", 0)))
        if p.get("license"):
            lic = p["license"]
            if lic not in LIGHT:
                sys.exit("{}: license must be one of {}".format(name, list(LIGHT)))
            tally[LIGHT[lic]] = tally.get(LIGHT[lic], 0) + users
            light_count += users
            rows.append({"persona": name, "users": users, "base": items[LIGHT[lic]]["label"],
                         "attach": []})
            continue
        apps = [a for a in p.get("apps", []) if a in APPS]
        unknown = [a for a in p.get("apps", []) if a not in APPS]
        if unknown:
            flags.append("{}: apps {} are not priced by this calculator; add them with the "
                         "licensing partner.".format(name, unknown))
        if not apps:
            continue
        premium = p.get("edition") == "premium"
        if premium and not any(a in PREMIUM_APPS for a in apps):
            flags.append("{}: Premium editions exist only for Finance and Supply Chain "
                         "Management; edition ignored.".format(name))
        base_app = choose_base(apps, premium, p.get("base"), items, flags, name)
        base_key = item_key(base_app, premium)
        tally[base_key] = tally.get(base_key, 0) + users
        base_count += users
        if base_key.endswith("_premium"):
            premium_users += users
        attach = []
        for a in apps:
            if a == base_app:
                continue
            k = "d365_" + a + "_attach"
            tally[k] = tally.get(k, 0) + users
            attach_count += users
            attach.append(items[k]["label"])
        rows.append({"persona": name, "users": users, "base": items[base_key]["label"],
                     "attach": attach})

    order = [k for k in items if k in tally]
    for k in order:
        if tally[k]:
            add(k, tally[k])
    for k, n in (s.get("tenant_addons") or {}).items():
        if n:
            if k not in items:
                sys.exit("Unknown tenant add-on: " + k)
            add(k, int(n))

    # Rules the calculator can check.
    minimum = cap["minimum_user_licenses_in_learn_example"]
    if 0 < base_count < minimum:
        flags.append("{} full base user licenses. Microsoft's elastic compute example on Learn "
                     "labels {} user licenses as the minimum; confirm the minimum purchase in "
                     "the Dynamics 365 Licensing Guide.".format(base_count, minimum))
    if light_count:
        notes.append("Team Members and Operations - Activity users hold only if their security "
                     "roles stay inside that tier. A single write privilege outside it raises the "
                     "requirement. Check System administration > Security > Security governance "
                     "> License usage summary before you count them.")
    if attach_count:
        notes.append("Attach licenses sit on a qualifying base license and are assigned after "
                     "it. Confirm the qualifying base offers in the Licensing Guide.")

    # Capacity.
    c = s.get("capacity") or {}
    packs = int(c.get("ppr_addon_packs", 0))
    ppr_low = cap["ppr_tenant_base"] + base_count * cap["ppr_per_user_license"] + packs * cap["ppr_per_addon_pack"]
    ppr_high = ppr_low + (attach_count + light_count) * cap["ppr_per_user_license"]

    def aos(ppr):
        return max(cap["aos_min_per_environment"],
                   min(cap["aos_max_per_environment"], math.floor(ppr / cap["ppr_per_aos"])))

    if packs:
        add("ppr_addon_pack", packs)
    db_accrued = base_count * cap["operations_database_gb_per_base_license"]
    default_db = c.get("tenant_default_operations_database_gb")
    need_db = c.get("operations_database_gb_needed")
    capacity = {"ppr_conservative": ppr_low, "ppr_if_all_user_licenses_accrue": ppr_high,
                "aos_ceiling_conservative": aos(ppr_low),
                "aos_ceiling_if_all_accrue": aos(ppr_high),
                "operations_database_accrued_gb": db_accrued,
                "tenant_default_operations_database_gb": default_db,
                "operations_database_needed_gb": need_db}
    notes.append("PPRs: 500,000 per tenant plus 5,000 per assigned user license. The "
                 "conservative figure counts base licenses only; the upper figure also counts "
                 "attach and light licenses. Read the real figure in the Power Platform admin "
                 "center or with the Power Platform API licensing/tenantCapacity operation.")
    if default_db is None:
        flags.append("Tenant default operations database capacity is unknown. Read it in the "
                     "Power Platform admin center (Licensing > Finance and operations) and add "
                     "it; until then the check counts the 4 GB per base license accrual only.")
    have_db = (default_db or 0) + db_accrued
    if need_db is not None and need_db > have_db:
        short = need_db - have_db
        capacity["operations_database_shortfall_gb"] = short
        flags.append("Operations database need ({} GB) exceeds known entitlement ({} GB) by {} "
                     "GB. Dataverse and Operations database capacity are one pool, so check "
                     "Dataverse use too. Options: archive, transaction-less sandbox copies, or "
                     "capacity add-ons (price from the customer's quote).".format(need_db, have_db, short))

    # Agents.
    credit_price = items["copilot_credit_payg"]["price"]
    agent_rows, credits = [], 0.0
    for a in s.get("agents", []):
        calls = float(a.get("tool_calls_per_month", 0))
        if a.get("client") == "copilot_studio":
            share = float(a.get("share_by_m365_copilot_users", 0.0))
            c_ = calls * ag_rules["copilot_studio_agent_action_credits"] * (1 - share)
            basis = "Agent Action, 5 credits per tool call; Microsoft 365 Copilot share {:.0%} excluded".format(share)
        else:
            share = float(a.get("share_by_premium_users", 0.0))
            c_ = calls * ag_rules["other_client_credits_per_tool_call"] * (1 - share)
            basis = "0.1 credits per tool call; Premium share {:.0%} exempt; client token charges extra".format(share)
            notes.append("{}: the agent client bills its own model tokens on top of the MCP "
                         "execution charge.".format(a.get("name")))
        credits += c_
        agent_rows.append({"agent": a.get("name"), "tool_calls": calls,
                           "credits": round(c_, 1), "basis": basis})
    included = premium_users * 1000
    agents = None
    if agent_rows:
        net = max(0.0, credits - included)
        agents = {"credits_per_month": round(credits, 1),
                  "premium_included_credits": included,
                  "net_credits_if_pooled": round(net, 1),
                  "payg_monthly_before_included": credits * credit_price,
                  "payg_monthly_if_pooled": net * credit_price}
        if included:
            flags.append("Premium licenses include 1,000 Copilot Credits per user per month "
                         "(Microsoft pricing pages). Confirm in the Licensing Guide whether they "
                         "pool at tenant level before netting them off.")
        notes.append("Agent identities don't need a finance and operations user license when "
                     "they hold the System agent role and use Copilot Studio or the ERP MCP "
                     "server; people who chat with the agent still need theirs.")
        notes.append("Generative answers, knowledge and other Copilot Studio features bill on "
                     "the Copilot Studio rate card. Use the power-platform-architect "
                     "calculator for those.")

    known = [l["monthly"] for l in lines if l["monthly"] is not None]
    missing = [l["item"] for l in lines if l["monthly"] is None]
    total = sum(known)
    if missing:
        flags.append("Incomplete: no price for " + "; ".join(missing) + ". Pass the customer's "
                     "quote with --price key=value.")
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "reference_prices_used": sorted(used_reference),
            "lines": lines, "monthly_total_known": total, "annual_total_known": total * 12,
            "complete": not missing, "personas": rows, "capacity": capacity,
            "agents": agents, "agent_rows": agent_rows, "flags": flags, "notes": notes}


def render(r):
    out = ["# Licensing estimate: {}".format(r["scenario"]), ""]
    out.append("Prices checked on {}. US figures before any agreement or discount. This is an "
               "estimate, not a quote.".format(r["pricing_checked_on"]))
    if r["reference_prices_used"]:
        out.append("Lines marked \"pricing page reference\" use informational figures from "
                   "Microsoft's product pricing pages, which say actual prices appear at "
                   "checkout. Replace them with the customer's quote.")
    out.append("")
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the sources in pricing.json first.".format(age), ""]
    out += ["| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
    for l in r["lines"]:
        out.append("| {} | {:,} | {} | {} |".format(l["item"], l["quantity"],
                                                    money(l["unit_price"]), money(l["monthly"])))
    label = "Total" if r["complete"] else "Total of priced lines (incomplete)"
    out += ["| **{}** | | | **{}** |".format(label, money(r["monthly_total_known"])), "",
            "Annual: **{}**{}".format(money(r["annual_total_known"]),
                                       "" if r["complete"] else " (incomplete)"), ""]
    out += ["## Base and attach by persona", "", "| Persona | Users | Base | Attach |", "|---|---|---|---|"]
    for p in r["personas"]:
        out.append("| {} | {} | {} | {} |".format(p["persona"], p["users"], p["base"],
                                                  ", ".join(p["attach"]) or "none"))
    c = r["capacity"]
    out += ["", "## Compute and capacity", "",
            "Power Platform Requests: {:,} (base licenses only) to {:,} (all user licenses). "
            "AOS ceiling per sandbox or production environment: {} to {} (minimum 2, maximum 80; "
            "a unified developer environment always has 1).".format(
                c["ppr_conservative"], c["ppr_if_all_user_licenses_accrue"],
                c["aos_ceiling_conservative"], c["aos_ceiling_if_all_accrue"]),
            "",
            "Operations database: {} GB accrued from base licenses, tenant default {}, needed {}.".format(
                c["operations_database_accrued_gb"],
                "unknown" if c["tenant_default_operations_database_gb"] is None else "{} GB".format(c["tenant_default_operations_database_gb"]),
                "unknown" if c["operations_database_needed_gb"] is None else "{} GB".format(c["operations_database_needed_gb"])), ""]
    if r["agents"]:
        a = r["agents"]
        out += ["## Agents and the Dynamics 365 ERP MCP server", "",
                "| Agent | Tool calls per month | Copilot Credits | Basis |", "|---|---|---|---|"]
        for ag in r["agent_rows"]:
            out.append("| {} | {:,.0f} | {:,} | {} |".format(ag["agent"], ag["tool_calls"], ag["credits"], ag["basis"]))
        out += ["", "Credits per month: {:,}. Pay-as-you-go at $0.01: {} before Premium inclusions, "
                "{} if the {:,} included Premium credits pool.".format(
                    a["credits_per_month"], money(a["payg_monthly_before_included"]),
                    money(a["payg_monthly_if_pooled"]), a["premium_included_credits"]), ""]
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?", help="scenario JSON file")
    ap.add_argument("--price", action="append", default=[], help="key=value from the customer's quote")
    ap.add_argument("--use-pricing-page", action="store_true",
                    help="fill missing user license prices with the informational figures on "
                         "Microsoft's product pricing pages (labelled in the output)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--example", action="store_true", help="print an example scenario")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    if not args.scenario:
        ap.error("pass a scenario file, or --example to see one")
    pricing = load_pricing()
    used_reference = set()
    for k, ref in pricing["reference_prices"].items():
        if not isinstance(ref, dict) or k not in pricing["items"]:
            continue
        item = pricing["items"][k]
        if item["price"] is None and args.use_pricing_page:
            item["price"] = float(ref["price"])
            item["source"] = ref["source"]
        if item["price"] is not None and float(item["price"]) == float(ref["price"]):
            used_reference.add(k)
    for kv in args.price:
        if "=" not in kv:
            sys.exit("Use --price key=value")
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: {}. Keys: {}".format(k, ", ".join(pricing["items"])))
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer quote (passed with --price)"
        used_reference.discard(k)
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing, used_reference)
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
