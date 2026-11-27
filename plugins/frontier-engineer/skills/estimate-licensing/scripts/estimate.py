#!/usr/bin/env python3
"""Cross-stack licensing estimate per solution option, from Microsoft Learn list prices.

Usage:
  python3 estimate.py options.json [--price sku=value ...] [--json]
  python3 estimate.py --example
  python3 estimate.py --list            # show every SKU and whether Microsoft publishes a price

Prices come from pricing.json next to this script. Learn does not publish list
prices for most enterprise suites (Microsoft 365 E3/E5, Microsoft 365 Copilot
enterprise, most Dynamics 365 apps, Business Central, Power BI, Fabric, Azure). Pass the
customer's quote with --price; until then those lines are excluded from the
totals and the option is marked incomplete. Field Service and Project Operations
list prices come from Microsoft's official Dynamics 365 pricing pages. The script
never invents a price.
"""
import argparse
import json
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

EXAMPLE = {
    "customer": "Contoso",
    "options": [
        {"name": "A. Extend what you have",
         "lines": [
             {"sku": "power_apps_premium", "quantity": 40, "note": "Back office on Dataverse"},
             {"sku": "power_apps_payg", "quantity": 120, "note": "120 active user-app pairs per month"},
             {"sku": "power_automate_process", "quantity": 1}
         ],
         "agents": [{"name": "Service agent", "conversations_per_month": 3000,
                     "per_conversation": {"generative_answer": 3, "agent_action": 1},
                     "share_by_m365_copilot_users": 0.0}]},
        {"name": "B. Adopt Dynamics 365 Customer Service",
         "lines": [
             {"sku": "d365_customer_service_enterprise", "quantity": 40},
             {"sku": "d365_team_members", "quantity": 60}
         ]},
        {"name": "C. Microsoft 365 Business Premium with Copilot for the whole company",
         "lines": [{"sku": "m365_business_premium_with_copilot", "quantity": 180}]}
    ]
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "price from quote" if x is None else "${:,.2f}".format(x)


def credits_for(agent, rates):
    pc = agent.get("per_conversation", {})
    per = (pc.get("classic_answer", 0) * rates["classic_answer"]
           + pc.get("generative_answer", 0) * rates["generative_answer"]
           + pc.get("agent_action", 0) * rates["agent_action"]
           + pc.get("tenant_graph_grounding", 0) * rates["tenant_graph_grounding"]
           + pc.get("agent_flow_actions", 0) / 100.0 * rates["agent_flow_actions_per_100"]
           + pc.get("premium_reasoning_tokens", 0) / 1000.0 * rates["premium_reasoning_per_1000_tokens"]
           + pc.get("content_pages", 0) * rates["content_processing_per_page"])
    share = float(agent.get("share_by_m365_copilot_users", 0.0))
    return per, per * float(agent.get("conversations_per_month", 0)) * (1 - share)


def estimate_option(opt, pricing):
    items = pricing["items"]
    rows, missing, flags = [], [], []
    for line in opt.get("lines", []):
        sku = line["sku"]
        if sku not in items:
            flags.append("Unknown SKU '{}'. Add it to pricing.json with a Learn source, or use --list.".format(sku))
            continue
        it = items[sku]
        q = float(line.get("quantity", 0))
        price = it["price"]
        monthly = None if price is None else price * q
        rows.append({"item": it["label"], "sku": sku, "quantity": q, "unit": it["unit"],
                     "unit_price": price, "monthly": monthly, "note": line.get("note", ""),
                     "source": it["source"]})
        if price is None:
            missing.append(it["label"])
        elif it["source"].startswith("customer quote"):
            flags.append("{}: price from the customer's quote, not a Microsoft list price.".format(it["label"]))
        if it.get("availability"):
            flags.append("{}: {}".format(it["label"], it["availability"]))
        if it.get("condition"):
            flags.append("{}: {}".format(it["label"], it["condition"]))
    rates = pricing["copilot_credit_rates"]
    for ag in opt.get("agents", []):
        per, billable = credits_for(ag, rates)
        unit = items["copilot_credit_payg"]["price"]
        rows.append({"item": "Copilot Credits pay-as-you-go: " + ag.get("name", "agent"),
                     "sku": "copilot_credit_payg", "quantity": round(billable), "unit": "Copilot Credit",
                     "unit_price": unit, "monthly": billable * unit,
                     "note": "{:.1f} credits per conversation".format(per),
                     "source": items["copilot_credit_payg"]["source"]})
        if ag.get("share_by_m365_copilot_users"):
            flags.append("{}: the Microsoft 365 Copilot share is excluded only for interactive use under the "
                         "licensed user's identity; autonomous runs are billed.".format(ag.get("name")))
    known = sum(r["monthly"] for r in rows if r["monthly"] is not None)
    return {"name": opt.get("name"), "rows": rows, "monthly_known": known, "annual_known": known * 12,
            "complete": not missing, "missing_prices": missing, "flags": flags}


def render(customer, results, checked):
    out = ["# Licensing estimate by option: {}".format(customer), "",
           "US list prices from Microsoft Learn and Microsoft pricing pages, checked {}. Excludes enterprise agreements, education, "
           "nonprofit, government and negotiated discounts. Estimate, not a quote.".format(checked), ""]
    if (date.today() - date.fromisoformat(checked)).days > 90:
        out += ["> Prices are more than 90 days old. Re-check the Learn sources in pricing.json first.", ""]
    out += ["| Option | Known monthly | Known annual | Complete |", "|---|---|---|---|"]
    for r in results:
        out.append("| {} | {} | {} | {} |".format(r["name"], money(r["monthly_known"]), money(r["annual_known"]),
                                                 "yes" if r["complete"] else "no: needs quotes"))
    out.append("")
    for r in results:
        out += ["## {}".format(r["name"]), "", "| Item | Quantity | Unit | Unit price | Monthly | Note |",
                "|---|---|---|---|---|---|"]
        for row in r["rows"]:
            out.append("| {item} | {q:,.0f} | {unit} | {up} | {m} | {note} |".format(
                q=row["quantity"], up=money(row["unit_price"]), m=money(row["monthly"]), **row))
        out.append("")
        if r["missing_prices"]:
            out += ["Prices needed from the customer's quote: " + ", ".join(r["missing_prices"]) + ".", ""]
        for f in r["flags"]:
            out.append("- " + f)
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("options", nargs="?")
    ap.add_argument("--price", action="append", default=[])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--example", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    pricing = load_pricing()
    if a.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    if a.list:
        for k, v in sorted(pricing["items"].items()):
            print("{:40s} {:>12s}  {}".format(k, money(v["price"]), v["unit"]))
        return
    if not a.options:
        ap.error("pass an options file, or --example")
    for kv in a.price:
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: " + k)
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer quote (passed with --price)"
    with open(a.options, encoding="utf-8") as f:
        spec = json.load(f)
    results = [estimate_option(o, pricing) for o in spec.get("options", [])]
    if a.json:
        print(json.dumps({"customer": spec.get("customer"), "pricing_checked_on": pricing["checkedOn"],
                          "options": results}, indent=2))
    else:
        print(render(spec.get("customer"), results, pricing["checkedOn"]))


if __name__ == "__main__":
    main()
