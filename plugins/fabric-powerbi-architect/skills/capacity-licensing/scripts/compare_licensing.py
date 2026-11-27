#!/usr/bin/env python3
"""Compare Power BI and Fabric licensing strategies for a set of creators and viewers.

Usage:
  python3 compare_licensing.py --creators 12 --viewers 400 \
      --price power_bi_pro=NN --price power_bi_ppu=NN --price F32=NNNN --price F64=NNNN \
      [--needs-fabric-items] [--needs-premium-features]

Rules applied (Microsoft Learn, Fabric licenses page, checked in pricing.json):
  * Creators who share Power BI content need Pro or Premium Per User (PPU), always.
  * On F SKUs smaller than F64, every viewer of Power BI content needs Pro or PPU.
  * On F64 or larger, viewers with a free license and the Viewer role can view.
  * PPU does not provision a Fabric capacity: non-Power BI Fabric items need an F SKU.

Learn does not publish Pro, PPU or F SKU prices. The script never fills them in;
strategies with a missing price are listed with the formula instead of a total.
Capacity size must still be checked against real load (SKU estimator, trial,
Capacity Metrics app); the cheapest licensing strategy is not a sizing answer.
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--creators", type=int, required=True)
    ap.add_argument("--viewers", type=int, required=True, help="people who only view, excluding creators")
    ap.add_argument("--price", action="append", default=[], help="power_bi_pro=, power_bi_ppu=, or an F SKU like F64=")
    ap.add_argument("--needs-fabric-items", action="store_true", help="lakehouses, warehouses, notebooks, Link to Fabric")
    ap.add_argument("--needs-premium-features", action="store_true", help="features that need PPU or capacity")
    a = ap.parse_args()
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        pricing = json.load(f)
    prices = {}
    for kv in a.price:
        k, v = kv.split("=", 1)
        prices[k] = float(v)
    skus = pricing["f_skus"]["capacity_units"]
    pro, ppu = prices.get("power_bi_pro"), prices.get("power_bi_ppu")
    c, v = a.creators, a.viewers
    rows = []

    def add(name, formula, total, ok, why):
        rows.append((name, formula, total, ok, why))

    seat = ppu if a.needs_premium_features else pro
    seat_name = "PPU" if a.needs_premium_features else "Pro"
    add("Per user only ({} for everyone)".format(seat_name),
        "{} x {}".format(c + v, seat_name), None if seat is None else (c + v) * seat,
        not a.needs_fabric_items,
        "No Fabric capacity, so no lakehouses, warehouses, notebooks or Link to Fabric." if a.needs_fabric_items else "")
    for sku in [s for s in skus if skus[s] < 64]:
        if sku in prices:
            p = prices[sku]
            add("{} capacity + Pro for creators and viewers".format(sku),
                "{} + {} x Pro".format(sku, c + v), None if pro is None else p + (c + v) * pro, True,
                "Below F64 every viewer still needs Pro or PPU.")
    for sku in [s for s in skus if skus[s] >= 64]:
        if sku in prices:
            p = prices[sku]
            add("{} capacity + Pro for creators only".format(sku),
                "{} + {} x Pro".format(sku, c), None if pro is None else p + c * pro, True,
                "Free viewers with the Viewer role can view content on F64 or larger.")
    if not any(s in prices for s in skus):
        add("F64 capacity + Pro for creators only", "F64 + {} x Pro".format(c), None, True,
            "Pass --price F64=<quote> to compare.")

    print("# Power BI and Fabric licensing strategies")
    print()
    print("{} creators, {} viewers. Rules from {} (checked {}).".format(
        c, v, pricing["f_skus"]["source"], pricing["checkedOn"]))
    print()
    print("| Strategy | Formula | Monthly | Meets needs | Note |")
    print("|---|---|---|---|---|")
    for name, formula, total, ok, why in rows:
        print("| {} | {} | {} | {} | {} |".format(
            name, formula, "price from quote" if total is None else "${:,.2f}".format(total),
            "yes" if ok else "no", why))
    priced = [r for r in rows if r[2] is not None and r[3]]
    print()
    if priced:
        best = min(priced, key=lambda r: r[2])
        print("Cheapest strategy that meets the stated needs: **{}**.".format(best[0]))
    else:
        print("Add quoted prices with --price to rank the strategies.")
    print()
    print("Capacity size must still be validated against real load: start with the Fabric SKU Estimator, "
          "measure on a trial or pay-as-you-go capacity, and watch the Capacity Metrics app. "
          "Prices exclude discounts and reservations unless your quote includes them.")


if __name__ == "__main__":
    main()
