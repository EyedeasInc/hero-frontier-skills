#!/usr/bin/env python3
"""Business Central online licensing estimate from published Microsoft figures.

Usage:
  python3 calc_bc_licensing.py scenario.json [--price sku=NNN ...] [--json]
  python3 calc_bc_licensing.py --example     # print an example scenario

What it computes:
  - user licenses (Essentials, Premium, Team Member, Device) and the free
    External Accountant allowance, with the Premium experience rule per company;
  - environments: Additional Environment Add-ons needed for the production and
    sandbox counts you ask for;
  - database capacity: tenant default plus per-license and per-add-on accruals,
    against the expected size, and the add-ons a shortfall implies;
  - Copilot Credits for the Sales Order Agent, Payables Agent and Expense Agent
    from Microsoft's published event rates, priced pay-as-you-go;
  - optional Power Apps, Power Automate and Power BI lines.

Prices: every figure comes from pricing.json next to this script. Business
Central user prices are the US list prices shown on Microsoft's pricing page,
which Microsoft calls informational; they are labelled and the customer's CSP
quote (--price sku=value) overrides them. Prices Microsoft does not publish are
null and must come from the quote.
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

EXAMPLE = {
    "name": "Contoso Distribution",
    "users": {"premium": 0, "essentials": 18, "team_members": 25, "device": 4,
              "external_accountants": 1, "m365_readers": 60},
    "companies": [
        {"name": "Contoso US", "experience": "Essentials", "essentials_users_needing_access": 14},
        {"name": "Contoso Canada", "experience": "Essentials", "essentials_users_needing_access": 6}
    ],
    "environments": {"production": 2, "sandbox": 4},
    "storage": {"expected_database_gb": 95},
    "agents": {
        "sales_order_agent": {"requests_per_month": 400, "share_with_sales_attachment": 0.5,
                              "attachments_without_sales_data_per_request": 0,
                              "availability_checks_per_request": 1,
                              "quote_or_order_actions_per_request": 1},
        "payables_agent": {"invoices_per_month": 300, "lines_per_invoice": 4},
        "expense_agent": {"expenses_with_receipt_per_month": 0, "approval_policy_expenses_per_month": 0}
    },
    "power_platform": {"power_apps_premium_users": 0, "power_automate_premium_users": 2},
    "power_bi": {"pro_users": 3}
}

USER_LINES = (("premium", "business_central_premium"),
              ("essentials", "business_central_essentials"),
              ("team_members", "business_central_team_member"),
              ("device", "business_central_device"))


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "quote needed" if x is None else "${:,.2f}".format(x)


def num(d, key):
    try:
        return max(0, int(d.get(key, 0) or 0))
    except (TypeError, ValueError):
        sys.exit("Scenario value for {} must be a whole number".format(key))


def line(pricing, sku, qty, label=None):
    item = pricing["items"][sku]
    unit = item["price"]
    published = pricing.get("published_list_prices", {}).get("prices", {}).get(sku)
    return {"item": label or item["label"], "sku": sku, "quantity": qty, "unit": item["unit"],
            "unit_price": unit, "monthly": None if unit is None else unit * qty,
            "indicative_unit_price": published if unit is None else None,
            "price_source": item["source"]}


def estimate(s, pricing):
    lines, flags, notes = [], [], []
    users = s.get("users", {})
    counts = {k: num(users, k) for k, _ in USER_LINES}

    # 1. User licenses.
    for key, sku in USER_LINES:
        if counts[key]:
            lines.append(line(pricing, sku, counts[key]))
    accountants = num(users, "external_accountants")
    free_max = pricing["external_accountant_free_max"]
    if accountants:
        notes.append("External Accountant: {} requested. Essentials or Premium lets the customer "
                     "procure up to {} at no charge.".format(accountants, free_max))
    if accountants > free_max:
        flags.append("More than {} External Accountant licenses requested. Learn documents only "
                     "{} free per tenant; confirm the rest with the CSP partner.".format(free_max, free_max))
    readers = num(users, "m365_readers")
    if readers:
        notes.append("{} people read Business Central records shared in Teams with their Microsoft "
                     "365 license. No Business Central cost, no web client access, and they need a "
                     "supported Microsoft 365 plan.".format(readers))
    if counts["premium"] + counts["essentials"] == 0 and any(counts.values()):
        flags.append("No Essentials or Premium users. Team Member, Device and Microsoft 365 access "
                     "assume the organization already has Essentials or Premium; confirm the "
                     "licensing basis with the CSP partner.")
    if counts["device"]:
        notes.append("Device licenses cap concurrent sign-ins on shared devices. Device users join the "
                     "Entra group 'Dynamics 365 Business Central Device Users', cannot be the first "
                     "user to sign in, and each running job queue task uses a device license.")

    # 2. Premium experience rule per company.
    for c in s.get("companies", []):
        if str(c.get("experience", "")).lower() == "premium" and num(c, "essentials_users_needing_access"):
            flags.append("Company '{}' uses the Premium experience, but {} Essentials users need "
                         "access. Essentials users cannot sign in to a Premium experience company: "
                         "license them as Premium or keep the company on Essentials."
                         .format(c.get("name"), num(c, "essentials_users_needing_access")))
        if str(c.get("experience", "")).lower() == "premium" and counts["premium"] == 0:
            flags.append("Company '{}' uses the Premium experience but the scenario has no Premium "
                         "users.".format(c.get("name")))

    # 3. Environments.
    env = pricing["environments"]
    want = s.get("environments", {})
    prod, sand = num(want, "production") or 1, num(want, "sandbox")
    addons = max(prod - env["included_production"],
                 math.ceil(max(0, sand - env["included_sandbox"]) / env["sandbox_per_additional_environment"]))
    env_out = {"production_requested": prod, "sandbox_requested": sand, "additional_environment_addons": addons,
               "production_quota": env["included_production"] + addons,
               "sandbox_quota": env["included_sandbox"] + addons * env["sandbox_per_additional_environment"]}
    if addons:
        lines.append(line(pricing, "business_central_additional_environment", addons))
    if counts["premium"] + counts["essentials"] == 0:
        notes.append("The included environments (one production, three sandboxes) come with "
                     "Essentials or Premium subscriptions.")

    # 4. Database capacity.
    st = pricing["storage_gb"]
    entitled = (st["tenant_default"] + counts["premium"] * st["per_premium"]
                + counts["essentials"] * st["per_essentials"] + counts["device"] * st["per_device"]
                + addons * st["per_additional_environment"])
    need = s.get("storage", {}).get("expected_database_gb")
    storage_out = {"entitled_gb": entitled, "expected_gb": need}
    if need is None:
        flags.append("Expected database size is unknown. Estimate it from the source system (and "
                     "check the Capacity page in the admin center for existing tenants).")
    elif need > entitled:
        short = need - entitled
        storage_out.update({"shortfall_gb": round(short, 2),
                            "option_1gb_addons": math.ceil(short),
                            "option_100gb_addons": math.ceil(short / 100.0)})
        lines.append(line(pricing, "business_central_database_capacity_1gb", math.ceil(short),
                          "Business Central Database Capacity (1 GB), to cover the shortfall"))
        flags.append("Expected database ({} GB) exceeds entitlement ({} GB). Compare {} x Database "
                     "Capacity (1 GB) with {} x Database Capacity (100 GB) on the CSP quote. Exceeding "
                     "capacity blocks creating environments, not posting."
                     .format(need, entitled, math.ceil(short), math.ceil(short / 100.0)))
    notes.append("Storage is shared by all environments in the tenant, including sandboxes and copies.")

    # 5. Agents.
    rates = pricing["agent_credit_rates"]
    ag = s.get("agents", {})
    agent_rows, credits = [], 0.0
    so = ag.get("sales_order_agent") or {}
    if num(so, "requests_per_month"):
        r = rates["sales_order_agent"]
        share = float(so.get("share_with_sales_attachment", 0) or 0)
        per = (r["analyze_email"] + r["response_email"]
               + float(so.get("availability_checks_per_request", 1)) * r["availability_check"]
               + float(so.get("quote_or_order_actions_per_request", 1)) * r["quote_or_order_action"]
               + share * r["attachment_with_sales_data"]
               + float(so.get("attachments_without_sales_data_per_request", 0)) * r["attachment_without_sales_data"])
        total = per * num(so, "requests_per_month")
        credits += total
        agent_rows.append({"agent": "Sales Order Agent", "credits_per_unit": round(per, 2),
                           "units": num(so, "requests_per_month"), "unit": "request",
                           "credits_per_month": round(total)})
    pa = ag.get("payables_agent") or {}
    if num(pa, "invoices_per_month"):
        r = rates["payables_agent"]
        per = r["invoice"] + float(pa.get("lines_per_invoice", 1)) * r["invoice_line"]
        total = per * num(pa, "invoices_per_month")
        credits += total
        agent_rows.append({"agent": "Payables Agent", "credits_per_unit": round(per, 2),
                           "units": num(pa, "invoices_per_month"), "unit": "invoice",
                           "credits_per_month": round(total)})
        notes.append("Payables Agent trial mode processes the first {} invoices free; only PDF "
                     "attachments are processed.".format(r["trial_free_invoices"]))
    ex = ag.get("expense_agent") or {}
    if num(ex, "expenses_with_receipt_per_month") or num(ex, "approval_policy_expenses_per_month"):
        r = rates["expense_agent"]
        total = (num(ex, "expenses_with_receipt_per_month") * r["expense_with_receipt"]
                 + num(ex, "approval_policy_expenses_per_month") * r["approval_policy_category"])
        credits += total
        agent_rows.append({"agent": "Expense Agent (preview)", "credits_per_unit": None,
                           "units": num(ex, "expenses_with_receipt_per_month"), "unit": "expense",
                           "credits_per_month": round(total)})
        flags.append("Expense Agent is in preview; its rates apply from November 2026. Re-check before "
                     "budgeting.")
    copilot = None
    if credits:
        payg_unit = pricing["items"]["copilot_credit_payg"]["price"]
        pack = pricing["items"]["copilot_studio_pack"]
        packs = math.ceil(credits / pack["credits_per_unit"])
        copilot = {"credits_per_month": round(credits), "payg_monthly": credits * payg_unit,
                   "packs_needed": packs,
                   "packs_monthly": None if pack["price"] is None else packs * pack["price"]}
        if pack["price"] is not None and packs * pack["price"] < credits * payg_unit:
            lines.append(line(pricing, "copilot_studio_pack", packs))
        else:
            lines.append(line(pricing, "copilot_credit_payg", round(credits),
                              "Copilot Credits for agents, pay-as-you-go (estimate)"))
        if pack["price"] is None:
            flags.append("Copilot Studio capacity pack price is not on Microsoft Learn. Pass the "
                         "customer's quote with --price copilot_studio_pack=NNN to compare with "
                         "pay-as-you-go.")
        notes.append("Prepaid Copilot Credits are consumed first, and the tenant's credits are shared "
                     "with other Microsoft services. When credits run out, agents stop processing "
                     "and then work through the backlog when credits return.")

    # 6. Power Platform and Power BI.
    pp = s.get("power_platform", {})
    for key, sku in (("power_apps_premium_users", "power_apps_premium"),
                     ("power_automate_premium_users", "power_automate_premium")):
        if num(pp, key):
            lines.append(line(pricing, sku, num(pp, key)))
    if num(pp, "power_apps_premium_users") or num(pp, "power_automate_premium_users"):
        notes.append("The Dynamics 365 Business Central connector is Premium. Business Central "
                     "licenses carry some Power Apps and Power Automate use rights; confirm their "
                     "scope in the Power Platform Licensing Guide before counting standalone licenses.")
    pbi = s.get("power_bi", {})
    if num(pbi, "pro_users"):
        lines.append(line(pricing, "power_bi_pro", num(pbi, "pro_users")))
        notes.append("Installing and sharing the Business Central Power BI apps needs Power BI Pro or "
                     "Premium Per User, and every report reader also needs a paid Business Central "
                     "license (Essentials, Premium or Team Member).")

    known = sum(l["monthly"] for l in lines if l["monthly"] is not None)
    missing = [l for l in lines if l["monthly"] is None]
    indicative = known + sum((l["indicative_unit_price"] or 0) * l["quantity"] for l in missing)
    still_missing = [l["item"] for l in missing if l["indicative_unit_price"] is None]
    if missing:
        flags.append("Prices needed from the CSP quote: " + ", ".join(l["item"] for l in missing) + ".")
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"],
            "published_list_prices": pricing.get("published_list_prices"),
            "lines": lines, "monthly_known": known, "annual_known": known * 12,
            "monthly_indicative": indicative, "annual_indicative": indicative * 12,
            "indicative_excludes": still_missing,
            "environments": env_out, "storage": storage_out, "agents": agent_rows, "copilot": copilot,
            "flags": flags, "notes": notes}


def render(r):
    pub = r["published_list_prices"] or {}
    out = ["# Business Central licensing estimate: {}".format(r["scenario"]), "",
           "US prices checked on {}. Excludes discounts and negotiated terms. This is an estimate, "
           "not a quote. Business Central is sold only through CSP partners.".format(r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the sources in pricing.json before sharing "
                "this estimate.".format(age), ""]
    show_ind = any(l["indicative_unit_price"] is not None for l in r["lines"])
    if show_ind:
        out += ["| Item | Quantity | Unit price | Monthly | Indicative unit price (Microsoft pricing page) |",
                "|---|---|---|---|---|"]
    else:
        out += ["| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
    for l in r["lines"]:
        ind = "" if l["indicative_unit_price"] is None else money(l["indicative_unit_price"])
        row = "| {} | {:,} {} | {} | {} |".format(l["item"], l["quantity"], l["unit"].split("/")[0],
                                                money(l["unit_price"]), money(l["monthly"]))
        out.append(row + (" {} |".format(ind) if show_ind else ""))
    out += ["", "- Total at list and quoted prices: **{}** per month, **{}** per year (lines marked "
            "'quote needed' excluded).".format(money(r["monthly_known"]), money(r["annual_known"]))]
    if any("business-central/pricing" in l["price_source"] for l in r["lines"] if l["unit_price"] is not None):
        out.append("- Business Central user prices are US list prices from Microsoft's Business Central "
                   "pricing page, which Microsoft labels informational. The CSP quote overrides them.")
    if r["monthly_indicative"] != r["monthly_known"]:
        excl = " Still excluded: {}.".format(", ".join(r["indicative_excludes"])) if r["indicative_excludes"] else ""
        out.append("- Indicative total with the published list prices from Microsoft's Business Central "
                   "pricing page ({}): **{}** per month, **{}** per year.{} Microsoft labels those "
                   "prices informational; replace them with the CSP quote.".format(
                       pub.get("terms", "").split(".")[0], money(r["monthly_indicative"]),
                       money(r["annual_indicative"]), excl))
    e = r["environments"]
    out += ["", "## Environments", "",
            "Requested: {} production, {} sandbox. Additional Environment Add-ons: {} (quota {} production, "
            "{} sandbox).".format(e["production_requested"], e["sandbox_requested"],
                                  e["additional_environment_addons"], e["production_quota"], e["sandbox_quota"])]
    s = r["storage"]
    out += ["", "## Database capacity", "",
            "Entitled: {} GB. Expected: {} GB.".format(s["entitled_gb"], s["expected_gb"])
            + (" Shortfall: {} GB.".format(s["shortfall_gb"]) if "shortfall_gb" in s else "")]
    if r["agents"]:
        out += ["", "## Agents (Copilot Credits)", "", "| Agent | Credits per unit | Units per month | Credits per month |",
                "|---|---|---|---|"]
        for a in r["agents"]:
            out.append("| {} | {} | {:,} {}s | {:,} |".format(a["agent"], a["credits_per_unit"] if a["credits_per_unit"] is not None else "varies",
                                                         a["units"], a["unit"], a["credits_per_month"]))
        c = r["copilot"]
        out += ["", "Total {:,} Copilot Credits per month: {} pay-as-you-go, or {} capacity pack(s) ({}).".format(
            c["credits_per_month"], money(c["payg_monthly"]), c["packs_needed"], money(c["packs_monthly"]))]
    if r["flags"]:
        out += ["", "## Check before sharing", ""] + ["- " + f for f in r["flags"]]
    if r["notes"]:
        out += ["", "## Notes", ""] + ["- " + n for n in r["notes"]]
    out += ["", "## Sources", "", "- Learn prices and rules: see the source URL on each item in pricing.json.",
            "- Published list prices: {}".format(pub.get("source", "n/a")),
            "- Contract terms: Dynamics 365 Licensing Guide, https://go.microsoft.com/fwlink/?LinkId=866544", ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?", help="scenario JSON file (see --example)")
    ap.add_argument("--price", action="append", default=[], metavar="SKU=VALUE",
                    help="price from the customer's CSP quote, for example business_central_premium=NNN")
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
            sys.exit("--price needs sku=value")
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: {}. Known: {}".format(k, ", ".join(sorted(pricing["items"]))))
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer CSP quote (passed with --price)"
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing)
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
