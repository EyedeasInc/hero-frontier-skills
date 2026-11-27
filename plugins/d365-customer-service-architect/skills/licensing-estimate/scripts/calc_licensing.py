#!/usr/bin/env python3
"""Dynamics 365 Customer Service and Contact Center licensing estimate.

Usage:
  python3 calc_licensing.py scenario.json [--price key=value ...] [--json]
  python3 calc_licensing.py --example     # print an example scenario
  python3 calc_licensing.py --keys        # list price keys and what pricing.json holds

What it computes:
  1. Seats per user group: Customer Service base license plus Contact Center
     channel license, with list prices where Microsoft publishes them.
  2. License fit checks: needs that the chosen license does not cover
     (restricted tables, Professional exclusions, custom builds on the Case table).
  3. Copilot Credits: Copilot Studio self service agents by feature rate,
     Customer Assist Agent and Customer Service agents from the customer's
     estimate, compared as pay-as-you-go versus capacity packs.
  4. Voice telephony and a Power Pages support site (pay-as-you-go).
  5. Optional comparison with a custom Power Apps build for the same users.

Every price comes from pricing.json next to this script, which records the
date it was checked and the source URL for each figure. A null price means a
customer quote is needed; pass it with --price key=value. The script never
fills a missing price, and lines without a price are left out of the total
and listed under "Quote needed".
"""
import argparse
import json
import math
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

BASES = ("d365_customer_service_professional", "d365_customer_service_enterprise",
         "d365_customer_service_premium", "d365_team_members", "power_apps_premium")
CHANNELS = ("d365_contact_center", "d365_contact_center_digital", "d365_contact_center_voice",
            "d365_contact_center_with_cs_enterprise")

# Needs that a base license may not cover, with the reason and the Learn source.
RESTRICTED = "https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-restricted-entities"
PRICING_CS = "https://www.microsoft.com/dynamics-365/products/customer-service/pricing"
NOT_IN_PROFESSIONAL = {
    "entitlements": ("the Entitlement table is restricted to Customer Service Enterprise", RESTRICTED),
    "knowledge_authoring": ("the Knowledge article table is restricted to Customer Service Enterprise "
                            "for create, update and delete", RESTRICTED),
    "routing_rules": ("the Routing rule set table is restricted to Customer Service Enterprise", RESTRICTED),
    "copilot": ("the pricing page lists Copilot in Customer Service for Enterprise and Premium, not Professional",
                PRICING_CS),
    "teams_integration": ("the pricing page lists Teams integration for Enterprise and Premium, not Professional",
                          PRICING_CS),
}
REPRESENTATIVE_NEEDS = ("work_cases_of_others", "sla", "entitlements", "knowledge_authoring", "routing_rules")

EXAMPLE = {
    "name": "Contoso support",
    "seat_groups": [
        {"group": "Tier 1 representatives (chat and voice)", "users": 40,
         "base": "d365_customer_service_enterprise", "channels": "d365_contact_center_with_cs_enterprise",
         "needs": ["work_cases_of_others", "sla", "entitlements", "knowledge_authoring", "copilot"]},
        {"group": "Back office case handlers", "users": 15,
         "base": "d365_customer_service_professional", "channels": None,
         "needs": ["work_cases_of_others", "sla", "knowledge_authoring"]},
        {"group": "Employees raising internal tickets", "users": 300,
         "base": "d365_team_members", "channels": None,
         "needs": ["create_own_cases"]}
    ],
    "self_service_agents": [
        {"name": "Website support agent (Copilot Studio, standard harness)", "conversations_per_month": 6000,
         "per_conversation": {"classic_answer": 2, "generative_answer": 2, "agent_action": 1,
                              "tenant_graph_grounding": 0, "agent_flow_actions": 0,
                              "premium_reasoning_tokens": 0, "content_pages": 0}}
    ],
    "customer_assist_agent": {"conversations_per_month": 0, "estimated_credits_per_conversation": None},
    "copilot_service_agents": {"agents": ["Case Management Agent", "Customer Knowledge Management Agent"],
                               "estimated_credits_per_month": None},
    "voice": {"enabled": True},
    "portal": {"sites": 1, "authenticated_monthly_active": 1200, "anonymous_monthly_active": 9000},
    "custom_build_comparison": {"users": 55,
                                "needs": ["work_cases_of_others", "sla", "entitlements", "knowledge_authoring"]}
}


def load_pricing():
    with open(os.path.join(HERE, "pricing.json"), encoding="utf-8") as f:
        return json.load(f)


def money(x):
    return "quote needed" if x is None else "${:,.2f}".format(x)


def item(pricing, key):
    if key not in pricing["items"]:
        sys.exit("Unknown price key in scenario: {} (run --keys)".format(key))
    return pricing["items"][key]


def add_line(lines, label, qty, unit_price, note=""):
    monthly = None if unit_price is None else qty * unit_price
    lines.append({"item": label, "quantity": qty, "unit_price": unit_price, "monthly": monthly, "note": note})


def estimate(s, pricing):
    lines, flags, notes, fit = [], [], [], []

    # 1. Seats and license fit.
    for g in s.get("seat_groups", []):
        name, users = g.get("group"), int(g.get("users", 0))
        base, channels = g.get("base"), g.get("channels")
        needs = set(g.get("needs", []))
        if base:
            if base not in BASES:
                sys.exit("{}: base must be one of {}".format(name, ", ".join(BASES)))
            it = item(pricing, base)
            add_line(lines, "{}: {}".format(it["label"], name), users, it["price"])
        if channels:
            if channels not in CHANNELS:
                sys.exit("{}: channels must be one of {}".format(name, ", ".join(CHANNELS)))
            it = item(pricing, channels)
            add_line(lines, "{}: {}".format(it["label"], name), users, it["price"])
            if channels == "d365_contact_center" and base == "d365_customer_service_enterprise":
                notes.append("{}: Contact Center has discount pricing when bought with Customer Service "
                             "Enterprise. Use d365_contact_center_with_cs_enterprise and the customer's "
                             "quote.".format(name))
            if base == "d365_customer_service_premium":
                flags.append("{}: Customer Service Premium is listed on both the Customer Service and the "
                             "Contact Center pricing pages. Confirm in the Dynamics 365 Licensing Guide which "
                             "channel rights Premium includes before adding Contact Center seats, to avoid "
                             "paying twice.".format(name))
        if base == "d365_customer_service_professional":
            for need in sorted(needs & set(NOT_IN_PROFESSIONAL)):
                reason, src = NOT_IN_PROFESSIONAL[need]
                fit.append("{}: needs {} but {} ({}).".format(name, need.replace("_", " "), reason, src))
        if base in ("power_apps_premium", "d365_team_members", None):
            bad = sorted(needs & set(REPRESENTATIVE_NEEDS))
            if bad:
                fit.append("{}: needs {} on Customer Service tables. Users without a Customer Service license "
                           "can create cases and manage cases they created, and read others, but cannot "
                           "update, resolve, route or assign cases created by others ({}).".format(
                               name, ", ".join(n.replace("_", " ") for n in bad), RESTRICTED))
        if not base and not channels:
            flags.append("{}: no license chosen.".format(name))

    # 2. Copilot Credits.
    rates = pricing["copilot_credit_rates"]
    credits_total, agent_rows, credits_unknown = 0.0, [], []
    for ag in s.get("self_service_agents", []):
        pc = ag.get("per_conversation", {})
        per = (pc.get("classic_answer", 0) * rates["classic_answer"]
               + pc.get("generative_answer", 0) * rates["generative_answer"]
               + pc.get("agent_action", 0) * rates["agent_action"]
               + pc.get("tenant_graph_grounding", 0) * rates["tenant_graph_grounding"]
               + pc.get("agent_flow_actions", 0) / 100.0 * rates["agent_flow_actions_per_100"]
               + pc.get("premium_reasoning_tokens", 0) / 1000.0 * rates["premium_reasoning_per_1000_tokens"]
               + pc.get("content_pages", 0) * rates["content_processing_per_page"])
        conv = float(ag.get("conversations_per_month", 0))
        credits_total += per * conv
        agent_rows.append({"agent": ag.get("name"), "credits_per_conversation": round(per, 2),
                           "conversations": conv, "credits": round(per * conv)})
    caa = s.get("customer_assist_agent") or {}
    if float(caa.get("conversations_per_month", 0) or 0) > 0:
        per = caa.get("estimated_credits_per_conversation")
        if per is None:
            credits_unknown.append("Customer Assist Agent: Microsoft publishes credit ranges by conversation "
                                   "complexity and modality (digital, GenAI voice, premium voice), not fixed "
                                   "rates. Enter estimated_credits_per_conversation from Microsoft's Copilot "
                                   "Credits estimator, and add Voice Biometrics if enabled.")
        else:
            c = float(per) * float(caa["conversations_per_month"])
            credits_total += c
            agent_rows.append({"agent": "Customer Assist Agent (customer estimate)",
                               "credits_per_conversation": float(per),
                               "conversations": float(caa["conversations_per_month"]), "credits": round(c)})
    csa = s.get("copilot_service_agents") or {}
    if csa.get("agents"):
        est = csa.get("estimated_credits_per_month")
        if est is None:
            credits_unknown.append("Customer Service agents ({}): they consume Copilot Credits, but Microsoft "
                                   "does not publish a per case rate. Enter estimated_credits_per_month from "
                                   "Microsoft's estimator or a pilot.".format(", ".join(csa["agents"])))
        else:
            credits_total += float(est)
            agent_rows.append({"agent": "Customer Service agents (customer estimate)",
                               "credits_per_conversation": None, "conversations": None,
                               "credits": round(float(est))})
    premium_users = sum(int(g.get("users", 0)) for g in s.get("seat_groups", [])
                        if g.get("base") == "d365_customer_service_premium")
    copilot = None
    if credits_total:
        payg_rate = item(pricing, "copilot_credit_payg")["price"]
        payg = credits_total * payg_rate
        pack = item(pricing, "copilot_studio_pack")
        packs = math.ceil(credits_total / pack["credits_per_unit"])
        pack_cost = None if pack["price"] is None else packs * pack["price"]
        copilot = {"credits_per_month": round(credits_total), "payg_monthly": payg,
                   "packs_needed": packs, "packs_monthly": pack_cost}
        if pack_cost is not None and pack_cost <= payg:
            add_line(lines, "Copilot Studio capacity packs", packs, pack["price"])
            notes.append("Prepaid capacity is consumed first; link a pay-as-you-go plan so agents do not stop "
                         "when the quota runs out.")
        else:
            add_line(lines, "Copilot Credits, pay-as-you-go (estimate)", round(credits_total), payg_rate)
            if pack_cost is None:
                flags.append("Copilot Studio capacity pack price is not published on Microsoft Learn. Pass the "
                             "customer's quote with --price copilot_studio_pack=NNN to compare packs with "
                             "pay-as-you-go.")
        if premium_users:
            flags.append("Customer Service Premium includes base Copilot Credit capacity, but the amount is not "
                         "on the pricing page. Subtract it once the customer's agreement confirms the figure.")
    flags.extend(credits_unknown)

    # 3. Voice telephony.
    if (s.get("voice") or {}).get("enabled"):
        add_line(lines, item(pricing, "acs_telephony")["label"], 1, item(pricing, "acs_telephony")["price"])
        notes.append("Voice runs on Azure Communication Services: numbers from Azure or your own carrier "
                     "through Azure direct routing. Direct routing does not support emergency calling in the "
                     "voice channel or SMS.")

    # 4. Power Pages support site.
    portal = s.get("portal") or {}
    sites = int(portal.get("sites", 0) or 0)
    if sites:
        auth = int(portal.get("authenticated_monthly_active", 0))
        anon = int(portal.get("anonymous_monthly_active", 0))
        if auth:
            it = item(pricing, "power_pages_payg_authenticated")
            add_line(lines, it["label"], auth * sites, it["price"])
        if anon:
            it = item(pricing, "power_pages_payg_anonymous")
            add_line(lines, it["label"], anon * sites, it["price"])
        notes.append("Power Pages is priced here as pay-as-you-go. Compare capacity packs with the pp-licensing "
                     "skill in the powerpages-non-spa-site plugin before deciding.")

    # 5. Custom Power Apps build comparison.
    comparison = None
    cb = s.get("custom_build_comparison") or {}
    if cb.get("users"):
        p = item(pricing, "power_apps_premium")["price"]
        blocked = sorted(set(cb.get("needs", [])) & set(REPRESENTATIVE_NEEDS))
        comparison = {"users": int(cb["users"]), "power_apps_premium_monthly": int(cb["users"]) * p,
                      "blocked_needs": blocked}
        if blocked:
            fit.append("Custom build: {} cannot be met on the Case, SLA, Entitlement, Knowledge article or "
                       "Routing rule set tables with Power Apps licenses. A custom build must use custom tables "
                       "and rebuild SLAs, entitlements, routing and knowledge itself ({}).".format(
                           ", ".join(n.replace("_", " ") for n in blocked), RESTRICTED))

    priced = [l for l in lines if l["monthly"] is not None]
    unpriced = [l for l in lines if l["monthly"] is None]
    total = sum(l["monthly"] for l in priced)
    for l in unpriced:
        flags.append("Quote needed: {} (quantity {}). Not included in the total.".format(l["item"], l["quantity"]))
    return {"scenario": s.get("name"), "pricing_checked_on": pricing["checkedOn"], "lines": lines,
            "monthly_total_priced": total, "annual_total_priced": total * 12,
            "complete": not unpriced, "agents": agent_rows, "copilot": copilot,
            "custom_build_comparison": comparison, "license_fit": fit, "flags": flags, "notes": notes}


def render(r):
    out = ["# Licensing estimate: {}".format(r["scenario"]), "",
           "US list prices checked on {} against Microsoft's Dynamics 365 pricing pages and Microsoft Learn. "
           "Paid yearly, excludes discounts and negotiated agreements. This is an estimate, not a quote."
           .format(r["pricing_checked_on"]), ""]
    age = (date.today() - date.fromisoformat(r["pricing_checked_on"])).days
    if age > 90:
        out += ["> Prices are {} days old. Re-check the sources in pricing.json before sharing.".format(age), ""]
    out += ["| Item | Quantity | Unit price | Monthly |", "|---|---|---|---|"]
    for l in r["lines"]:
        out.append("| {} | {:,} | {} | {} |".format(l["item"], l["quantity"], money(l["unit_price"]),
                                                   money(l["monthly"])))
    label = "Total of priced lines" if not r["complete"] else "Total"
    out += ["| **{}** | | | **{}** |".format(label, money(r["monthly_total_priced"])), "",
            "Annual ({}): **{}**".format(label.lower(), money(r["annual_total_priced"])), ""]
    if not r["complete"]:
        out += ["> Some lines need a customer quote, so the total is incomplete. See \"Check before sharing\".", ""]
    if r["agents"]:
        out += ["## Copilot Credits", "", "| Agent | Credits per conversation | Conversations | Credits |",
                "|---|---|---|---|"]
        for a in r["agents"]:
            conv = "" if a["conversations"] is None else "{:,}".format(int(a["conversations"]))
            out.append("| {} | {} | {} | {:,} |".format(a["agent"], a["credits_per_conversation"] or "estimate",
                                                       conv, a["credits"]))
        c = r["copilot"]
        if c:
            out += ["", "Total {:,} credits per month. Pay-as-you-go {}; capacity packs needed {} ({}).".format(
                c["credits_per_month"], money(c["payg_monthly"]), c["packs_needed"], money(c["packs_monthly"]))]
        out.append("")
    cb = r["custom_build_comparison"]
    if cb:
        out += ["## Custom Power Apps build comparison", "",
                "{} users on Power Apps Premium: {} per month, before the cost of building and running what "
                "Customer Service provides.".format(cb["users"], money(cb["power_apps_premium_monthly"])), ""]
    if r["license_fit"]:
        out += ["## License fit", ""] + ["- " + f for f in r["license_fit"]] + [""]
    if r["flags"]:
        out += ["## Check before sharing", ""] + ["- " + f for f in r["flags"]] + [""]
    if r["notes"]:
        out += ["## Notes", ""] + ["- " + n for n in r["notes"]] + [""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario", nargs="?", help="scenario JSON file")
    ap.add_argument("--price", action="append", default=[], metavar="KEY=VALUE",
                    help="price from the customer's quote or the current source page (repeatable)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--example", action="store_true", help="print an example scenario")
    ap.add_argument("--keys", action="store_true", help="list price keys")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return
    pricing = load_pricing()
    if args.keys:
        for k, v in pricing["items"].items():
            print("{:42} {:>14}  {}".format(k, money(v["price"]), v["unit"]))
        return
    if not args.scenario:
        ap.error("pass a scenario file, or --example to see one")
    for kv in args.price:
        if "=" not in kv:
            sys.exit("--price needs key=value")
        k, v = kv.split("=", 1)
        if k not in pricing["items"]:
            sys.exit("Unknown price key: {} (run --keys)".format(k))
        pricing["items"][k]["price"] = float(v)
        pricing["items"][k]["source"] = "customer quote (passed with --price)"
    with open(args.scenario, encoding="utf-8") as f:
        scenario = json.load(f)
    r = estimate(scenario, pricing)
    print(json.dumps(r, indent=2) if args.json else render(r))


if __name__ == "__main__":
    main()
