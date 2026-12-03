#!/usr/bin/env python3
"""ROI and total cost of ownership for an AI solution, compared across build, buy and extend options.

Usage:
  python3 roi_tco.py model.json [--price sku=value ...] [--json]
  python3 roi_tco.py --example          # print an example model to start from
  python3 roi_tco.py --list             # list SKUs readable from estimate-licensing/pricing.json

What it computes, per option, over the horizon in the model:
  - TCO by category (licenses, consumption, build, run, change, data, governance),
    split into one-time, monthly and annual lines.
  - Annual benefits by value driver (efficiency, quality, revenue, strategic), using
    the pricing rules Microsoft publishes for agent value, with an adoption ramp.
  - Net benefit, ROI percent, payback month and, when discount_rate is given, NPV.

Rules it enforces:
  - It never invents a price. A cost line takes its unit price from the model
    (with a source), from --price (marked as a customer quote), or from the
    estimate-licensing pricing.json (Microsoft list price). It does not edit that file.
  - A line with no price, or marked "quote_needed", is excluded from totals and
    the option is marked incomplete.
  - Benefit lines without an owner or source are flagged as unvalidated assumptions.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRICING = os.path.normpath(os.path.join(HERE, "..", "..", "estimate-licensing", "scripts", "pricing.json"))

CATEGORIES = ["licenses", "consumption", "build", "run", "change", "data", "governance"]
DRIVERS = ["efficiency", "quality", "revenue", "strategic"]
# Microsoft's Agent Assisted Hours defaults, published with the Copilot Studio agents report in Viva Insights.
AAH_DEFAULT_MINUTES = 6
AAH_ESCALATED_WEIGHT = 0.7
AAH_DEFAULT_RATE = 72

EXAMPLE = {
    "customer": "Contoso",
    "process": "Tier 1 HR questions",
    "horizon_years": 3,
    "discount_rate": None,
    "options": [
        {
            "name": "A. Extend Microsoft 365 Copilot with a declarative agent",
            "approach": "extend",
            "costs": [
                {"category": "licenses", "label": "Microsoft 365 Copilot for the HR team",
                 "already_owned": True, "frequency": "monthly"},
                {"category": "build", "label": "Partner build, 3 weeks", "quote_needed": True,
                 "frequency": "one_time", "note": "Delivery partner to quote"},
                {"category": "change", "label": "Training and communications", "unit_price": 8000,
                 "quantity": 1, "frequency": "one_time", "source": "customer estimate (HR, 2026-11-20)"}
            ],
            "benefits": [
                {"driver": "efficiency", "type": "hours", "label": "HR specialist time returned",
                 "hours_per_month": 200, "hourly_rate": 60, "owner": "HR director",
                 "source": "baseline from ticket export, 90 days"}
            ],
            "adoption_ramp": [0.5, 0.8, 1.0]
        },
        {
            "name": "B. Build in Copilot Studio",
            "approach": "build",
            "costs": [
                {"category": "consumption", "label": "Copilot Credits for 1,700 unlicensed users",
                 "sku": "copilot_credit_payg", "quantity": 30000, "frequency": "monthly",
                 "note": "Volume from the Copilot Studio agent usage estimator; validate in pilot"},
                {"category": "build", "label": "Two makers, 6 weeks", "unit_price": 18000, "quantity": 1,
                 "frequency": "one_time", "source": "customer internal rate card"},
                {"category": "run", "label": "Agent owner, 10 percent FTE", "unit_price": 900, "quantity": 1,
                 "frequency": "monthly", "source": "customer internal rate card"},
                {"category": "governance", "label": "Managed environments premium licenses", "quote_needed": True,
                 "frequency": "monthly"}
            ],
            "benefits": [
                {"driver": "efficiency", "type": "agent_assisted_hours", "label": "Agent Assisted Hours",
                 "knowledge_references_per_month": 6000, "sessions_resolved_without_references": 1500,
                 "sessions_escalated_without_references": 800, "hourly_rate": 60,
                 "owner": "HR director", "source": "pilot telemetry assumption"},
                {"driver": "quality", "type": "errors", "label": "Fewer policy errors",
                 "error_rate_before": 0.04, "error_rate_after": 0.02, "volume_per_month": 3000,
                 "cost_per_error": 25}
            ],
            "adoption_ramp": [0.4, 0.8, 1.0]
        },
        {
            "name": "C. Buy an HR service management product",
            "approach": "buy",
            "costs": [
                {"category": "licenses", "label": "Vendor subscription", "quote_needed": True, "frequency": "annual"}
            ],
            "benefits": [],
            "adoption_ramp": [0.6, 1.0, 1.0]
        }
    ]
}


def load_pricing():
    try:
        with open(PRICING, encoding="utf-8") as f:
            return json.load(f)
    except OSError:
        return {"checkedOn": None, "items": {}}


def money(x):
    if x is None:
        return "quote needed"
    return "${:,.2f}".format(x) if 0 < abs(x) < 100 else "${:,.0f}".format(x)


def cost_line(line, pricing, flags):
    """Return (monthly, annual, one_time, unit_price, source, missing_reason)."""
    label = line.get("label", line.get("sku", "line"))
    if line.get("category") not in CATEGORIES:
        flags.append("{}: category '{}' is not one of {}.".format(label, line.get("category"), ", ".join(CATEGORIES)))
    freq = line.get("frequency", "monthly")
    if freq not in ("one_time", "monthly", "annual"):
        flags.append("{}: frequency must be one_time, monthly or annual.".format(label))
        freq = "monthly"
    if line.get("already_owned"):
        return 0.0, freq, 0.0, "already licensed: no incremental cost (confirm in the current state map)", None
    if line.get("quote_needed"):
        return None, freq, None, "quote needed", "marked quote_needed"
    price, source = line.get("unit_price"), line.get("source")
    sku = line.get("sku")
    if price is None and sku:
        item = pricing["items"].get(sku)
        if item is None:
            return None, freq, None, None, "unknown SKU '{}'".format(sku)
        price, source = item.get("price"), item.get("source")
        if item.get("availability"):
            flags.append("{}: {}".format(label, item["availability"]))
    if price is None:
        return None, freq, None, None, "Microsoft Learn publishes no list price; customer quote needed"
    if not source:
        flags.append("{}: unit price has no source. Add where the number came from.".format(label))
    return float(price) * float(line.get("quantity", 1)), freq, float(price), source, None


def benefit_annual(b, flags):
    label = b.get("label", b.get("type", "benefit"))
    t = b.get("type")
    if b.get("driver") not in DRIVERS:
        flags.append("{}: driver '{}' is not one of {}.".format(label, b.get("driver"), ", ".join(DRIVERS)))
    if not b.get("owner") or not b.get("source"):
        flags.append("{}: no owner or source. Treat as an unvalidated assumption until the customer confirms it.".format(label))
    if t == "hours":
        return float(b["hours_per_month"]) * float(b["hourly_rate"]) * 12
    if t == "agent_assisted_hours":
        minutes = float(b.get("time_savings_minutes", AAH_DEFAULT_MINUTES))
        rate = b.get("hourly_rate")
        if rate is None:
            rate = AAH_DEFAULT_RATE
            flags.append("{}: uses Microsoft's default $72 hourly rate from the Copilot Studio agents report. "
                         "Replace it with the customer's fully loaded rate.".format(label))
        weighted = (float(b.get("knowledge_references_per_month", 0))
                    + float(b.get("sessions_resolved_without_references", 0))
                    + AAH_ESCALATED_WEIGHT * float(b.get("sessions_escalated_without_references", 0)))
        hours = weighted * minutes / 60.0
        return hours * float(rate) * 12
    if t == "errors":
        return ((float(b["error_rate_before"]) - float(b["error_rate_after"]))
                * float(b["volume_per_month"]) * float(b["cost_per_error"]) * 12)
    if t == "revenue":
        attribution = float(b.get("attribution", 1.0))
        if "attribution" not in b:
            flags.append("{}: no attribution discount given; 100 percent of the lift is credited to the agent.".format(label))
        return (float(b["delta"]) * float(b["volume_per_month"]) * float(b["unit_revenue"]) * attribution * 12)
    if t == "fixed":
        return float(b["annual_value"])
    flags.append("{}: unknown benefit type '{}'. Use hours, agent_assisted_hours, errors, revenue or fixed.".format(label, t))
    return 0.0


def evaluate(opt, years, rate, pricing):
    flags, missing = [], []
    by_cat = {c: 0.0 for c in CATEGORIES}
    one_time = monthly = annual = 0.0
    rows = []
    for line in opt.get("costs", []):
        amount, freq, unit, source, why = cost_line(line, pricing, flags)
        label = line.get("label", line.get("sku", "line"))
        rows.append({"label": label, "category": line.get("category"), "frequency": freq,
                     "unit_price": unit, "amount": amount, "source": source or why, "note": line.get("note", "")})
        if amount is None:
            missing.append("{} ({})".format(label, why))
            continue
        total = amount if freq == "one_time" else amount * 12 * years if freq == "monthly" else amount * years
        by_cat[line.get("category")] = by_cat.get(line.get("category"), 0.0) + total
        if freq == "one_time":
            one_time += amount
        elif freq == "monthly":
            monthly += amount
        else:
            annual += amount
    tco = one_time + (monthly * 12 + annual) * years

    ramp = opt.get("adoption_ramp") or [1.0]
    full_annual = 0.0
    by_driver = {d: 0.0 for d in DRIVERS}
    for b in opt.get("benefits", []):
        v = benefit_annual(b, flags)
        full_annual += v
        by_driver[b.get("driver")] = by_driver.get(b.get("driver"), 0.0) + v
    yearly = []
    for y in range(years):
        share = float(ramp[y] if y < len(ramp) else ramp[-1])
        yearly.append({"year": y + 1, "adoption": share, "benefit": full_annual * share,
                       "cost": (one_time if y == 0 else 0.0) + monthly * 12 + annual})
    benefit_total = sum(r["benefit"] for r in yearly)
    net = benefit_total - tco
    roi = (net / tco * 100.0) if tco > 0 else None

    payback = None
    years_loop = years * 12 if full_annual > 0 else 0
    cumulative = -one_time
    for m in range(1, years_loop + 1):
        y = (m - 1) // 12
        cumulative += yearly[y]["benefit"] / 12.0 - monthly - annual / 12.0
        if cumulative >= 0:
            payback = m
            break
    npv = None
    if rate is not None:
        npv = -one_time + sum((r["benefit"] - monthly * 12 - annual) / ((1 + rate) ** r["year"]) for r in yearly)
    if not opt.get("benefits"):
        flags.append("No benefits modeled. ROI cannot be computed until the customer supplies value drivers.")
    return {"name": opt.get("name"), "approach": opt.get("approach"), "rows": rows, "tco_known": tco,
            "tco_by_category": by_cat, "one_time": one_time, "monthly": monthly, "annual": annual,
            "benefit_full_annual": full_annual, "benefit_by_driver": by_driver, "yearly": yearly,
            "benefit_total": benefit_total, "net_benefit": net, "roi_percent": roi,
            "payback_month": payback, "npv": npv, "complete": not missing,
            "missing": missing, "flags": flags}


def render(model, results, checked):
    years = model.get("horizon_years", 3)
    out = ["# ROI and TCO: {} ({})".format(model.get("customer", "Customer"), model.get("process", "process")), "",
           "Horizon: {} years. Microsoft list prices from estimate-licensing pricing.json, checked {}. "
           "Customer figures as supplied. Estimate, not a quote.".format(years, checked or "unknown"), "",
           "| Option | Approach | Known TCO | Benefits | Net | ROI | Payback | Complete |",
           "|---|---|---|---|---|---|---|---|"]
    for r in results:
        roi = "n/a" if r["roi_percent"] is None else "{:.0f}%".format(r["roi_percent"])
        pay = "beyond horizon" if r["payback_month"] is None else "month {}".format(r["payback_month"])
        out.append("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
            r["name"], r["approach"], money(r["tco_known"]), money(r["benefit_total"]), money(r["net_benefit"]),
            roi, pay, "yes" if r["complete"] else "no: quotes needed"))
    out += ["", "Incomplete options understate cost: their ROI and payback are upper bounds until the quotes arrive.", ""]
    for r in results:
        out += ["## {}".format(r["name"]), "", "| Cost line | Category | Frequency | Unit price | Amount | Source |",
                "|---|---|---|---|---|---|"]
        for row in r["rows"]:
            out.append("| {} | {} | {} | {} | {} | {} |".format(row["label"], row["category"], row["frequency"],
                       money(row["unit_price"]), money(row["amount"]), row["source"]))
        cats = ", ".join("{} {}".format(k, money(v)) for k, v in r["tco_by_category"].items() if v) or "none priced"
        drv = ", ".join("{} {}".format(k, money(v)) for k, v in r["benefit_by_driver"].items() if v) or "none modeled"
        out += ["", "TCO by category: " + cats, "Benefits at full adoption per year: " + drv, ""]
        if r["npv"] is not None:
            out += ["NPV: {}".format(money(r["npv"])), ""]
        if r["missing"]:
            out += ["Quote needed: " + "; ".join(r["missing"]) + ".", ""]
        for f in r["flags"]:
            out.append("- " + f)
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", nargs="?")
    ap.add_argument("--price", action="append", default=[], help="sku=value, a customer quote for a pricing.json SKU")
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
            print("{:40s} {:>14s}  {}".format(k, money(v.get("price")), v.get("unit", "")))
        return
    if not a.model:
        ap.error("pass a model file, or --example")
    for kv in a.price:
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: " + k)
        pricing["items"][k] = dict(pricing["items"][k], price=float(v), source="customer quote (passed with --price)")
    with open(a.model, encoding="utf-8") as f:
        model = json.load(f)
    years = int(model.get("horizon_years", 3))
    rate = model.get("discount_rate")
    results = [evaluate(o, years, rate, pricing) for o in model.get("options", [])]
    if a.json:
        print(json.dumps({"customer": model.get("customer"), "pricing_checked_on": pricing.get("checkedOn"),
                          "options": results}, indent=2))
    else:
        print(render(model, results, pricing.get("checkedOn")))


if __name__ == "__main__":
    main()
