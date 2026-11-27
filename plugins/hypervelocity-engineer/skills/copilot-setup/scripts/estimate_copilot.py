#!/usr/bin/env python3
"""GitHub Copilot cost estimate from GitHub published prices.

Usage:
  python3 estimate_copilot.py scenario.json [--price key=value] [--json]
  python3 estimate_copilot.py --example        # print an example scenario

What it computes, per month and per year:
  1. Seat cost per group (Copilot Business, Copilot Enterprise, Copilot access).
  2. The pooled AI credit allowance those seats include.
  3. Expected AI credit use, ONLY from figures you supply (credits per active
     user per month, taken from the customer's usage data or a pilot), plus
     Copilot code review at GitHub's published average cost per review.
  4. Credits beyond the pool, priced at the published per credit rate, and
     what a budget cap would block.

Every price comes from pricing.json next to this script, with the date it was
checked and a source URL for each figure. The script never invents usage: a
group without credits_per_active_user is reported as unknown and the estimate
is marked INCOMPLETE. Negotiated prices are passed with --price, for example
--price github_copilot_enterprise=33.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

PLAN_KEYS = {
    "business": "github_copilot_business",
    "enterprise": "github_copilot_enterprise",
    "standalone": "github_copilot_standalone",
    "copilot_access_ghec": None,  # $0 seat for licensed GitHub Enterprise Cloud users
}

EXAMPLE = {
    "name": "Contoso engineering pilot",
    "seat_groups": [
        {"group": "Product developers", "plan": "business", "seats": 80,
         "active_users": 70, "credits_per_active_user": 1500},
        {"group": "Platform team", "plan": "enterprise", "seats": 12,
         "active_users": 12, "credits_per_active_user": 5200},
        {"group": "Power Platform makers", "plan": "business", "seats": 15,
         "active_users": 10, "credits_per_active_user": None}
    ],
    "code_review": {"reviews_per_month": 600, "effort": "balanced"},
    "budget_cap_usd": 500,
    "notes": "credits_per_active_user comes from the usage metrics API or a four week pilot; never from a guess."
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "unknown" if x is None else "${:,.2f}".format(x)


def estimate(s, pricing, overrides):
    items, allow = pricing["items"], pricing["allowances"]
    credit_price = overrides.get("github_ai_credit", items["github_ai_credit"]["price"])
    flags, rows = [], []
    seat_total, pool, used_known = 0.0, 0, 0.0
    incomplete = False

    for g in s.get("seat_groups", []):
        plan = str(g.get("plan", "")).lower()
        if plan not in PLAN_KEYS:
            flags.append("Unknown plan '{}' for {}; use business, enterprise, standalone or copilot_access_ghec.".format(plan, g.get("group")))
            incomplete = True
            continue
        key = PLAN_KEYS[plan]
        seats = int(g.get("seats", 0))
        price = 0.0 if key is None else float(overrides.get(key, items[key]["price"]))
        included = 0 if key is None else int(allow[key]["included_credits_per_seat_month"])
        cost = seats * price
        seat_total += cost
        pool += seats * included
        active = g.get("active_users")
        per_user = g.get("credits_per_active_user")
        if per_user is None or active is None:
            use = None
            incomplete = True
            flags.append("{}: credit use unknown. Pull credits per active user from the usage metrics API or run a pilot.".format(g.get("group")))
        else:
            use = int(active) * float(per_user)
            used_known += use
        rows.append({"group": g.get("group"), "plan": plan, "seats": seats, "seat_price": price,
                     "seat_cost": cost, "included_credits": seats * included, "expected_credits": use})
        if key == "github_copilot_enterprise":
            flags.append("{}: Copilot Enterprise requires GitHub Enterprise Cloud.".format(g.get("group")))
        if plan == "standalone":
            flags.append("{}: Copilot access includes no AI credits; all credit use is metered.".format(g.get("group")))

    review = s.get("code_review") or {}
    review_credits = 0.0
    if review.get("reviews_per_month"):
        est = pricing["estimates"]["code_review_average_usd_per_review"]
        effort = str(review.get("effort", "balanced")).lower()
        if effort not in ("lite", "balanced", "max"):
            flags.append("Code review effort must be lite, balanced or max.")
            incomplete = True
        else:
            usd = float(review["reviews_per_month"]) * float(est[effort])
            review_credits = usd / items["github_ai_credit"]["price"]
            flags.append("Code review uses GitHub's published average per review ({}: ${}). It is an estimate, and GitHub Actions minutes for agentic review are extra.".format(effort, est[effort]))

    expected = used_known + review_credits
    over = max(0.0, expected - pool)
    over_cost = over * credit_price
    cap = s.get("budget_cap_usd")
    blocked = None
    if cap is not None and over_cost > float(cap):
        blocked = over_cost - float(cap)
        flags.append("Expected overage exceeds the budget cap by {}. With 'Stop usage when budget limit is reached', credit consuming features stop for affected users until the next cycle. Inline completions keep working.".format(money(blocked)))
    if incomplete:
        flags.insert(0, "INCOMPLETE: at least one input is unknown, so the AI credit figures are a floor, not an estimate.")
    flags.append("Inline code completions and next edit suggestions do not consume AI credits.")
    flags.append("Prices exclude agreements and discounts. Use --price with the customer's quote.")

    monthly = seat_total + over_cost
    return {
        "name": s.get("name"),
        "checkedOn": pricing["checkedOn"],
        "groups": rows,
        "seat_cost_month": seat_total,
        "pooled_credits_month": pool,
        "expected_credits_month": expected,
        "code_review_credits_month": review_credits,
        "credits_over_pool": over,
        "overage_cost_month": over_cost,
        "total_month": monthly,
        "total_year": monthly * 12,
        "incomplete": incomplete,
        "flags": flags,
    }


def show(r):
    print("GitHub Copilot estimate: {} (prices checked {})".format(r["name"], r["checkedOn"]))
    print("")
    print("{:<26} {:<20} {:>6} {:>10} {:>12} {:>12} {:>12}".format("Group", "Plan", "Seats", "Seat", "Seat cost", "Included", "Expected"))
    for g in r["groups"]:
        exp = "unknown" if g["expected_credits"] is None else "{:,.0f}".format(g["expected_credits"])
        print("{:<26} {:<20} {:>6} {:>10} {:>12} {:>12,} {:>12}".format(
            str(g["group"])[:26], g["plan"], g["seats"], money(g["seat_price"]), money(g["seat_cost"]), g["included_credits"], exp))
    print("")
    print("Seat cost per month:           {}".format(money(r["seat_cost_month"])))
    print("Pooled AI credits per month:   {:,}".format(r["pooled_credits_month"]))
    print("Expected AI credits per month: {:,.0f} (code review {:,.0f})".format(r["expected_credits_month"], r["code_review_credits_month"]))
    print("Credits beyond the pool:       {:,.0f}".format(r["credits_over_pool"]))
    print("Overage per month:             {}".format(money(r["overage_cost_month"])))
    print("Total per month:               {}".format(money(r["total_month"])))
    print("Total per year:                {}".format(money(r["total_year"])))
    print("")
    for f in r["flags"]:
        print("- " + f)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?", help="scenario JSON file")
    ap.add_argument("--price", action="append", default=[], help="key=value from the customer's quote")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    ap.add_argument("--example", action="store_true", help="print an example scenario and exit")
    a = ap.parse_args()
    if a.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not a.scenario:
        ap.print_help()
        return 2
    pricing = load_pricing()
    overrides = {}
    for kv in a.price:
        k, _, v = kv.partition("=")
        if k not in pricing["items"]:
            print("Unknown price key: " + k, file=sys.stderr)
            return 2
        overrides[k] = float(v)
    with open(a.scenario, encoding="utf-8") as f:
        s = json.load(f)
    r = estimate(s, pricing, overrides)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        show(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
