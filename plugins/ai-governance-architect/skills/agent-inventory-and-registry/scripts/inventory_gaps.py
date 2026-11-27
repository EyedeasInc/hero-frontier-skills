#!/usr/bin/env python3
"""Find governance gaps in an AI agent inventory export.

Usage:
  python3 inventory_gaps.py inventory.csv [--stale-days 90] [--today YYYY-MM-DD]
                            [--map our_field=Export Column ...] [--json]
  python3 inventory_gaps.py --example > sample.csv   # print a sample CSV

Input: a CSV exported from the Microsoft 365 admin center agent registry
(Export to Excel, saved as CSV), a Power Platform inventory export, a Foundry
list, or a hand-built inventory. Column names differ between exports, so map
them with --map. Default column names are the field names below.

Fields (all optional except name):
  name, platform, publisher_type, owner, sponsor, status, last_activity
  (YYYY-MM-DD), active_users_30d, agent_identity (yes/no), knowledge_sources,
  connects_external (yes/no), risk (none/low/medium/high), approved (yes/no)

What it computes, per agent:
  Blocker  ownerless and still active; high risk not blocked
  Major    no sponsor on an agent with an Entra agent identity; external
           publisher not approved; connects to external systems with no
           approval; no agent identity for an autonomous or third-party agent
  Minor    no activity for --stale-days (retire or block candidate); unknown
           platform; knowledge sources not recorded
It prints counts by platform and severity and a findings table. It reads the
file only: nothing is sent anywhere and nothing in the tenant is changed. Use
placeholder or exported data; never commit a real tenant export.
"""
import argparse
import csv
import json
import sys
from collections import Counter
from datetime import date

FIELDS = ["name", "platform", "publisher_type", "owner", "sponsor", "status", "last_activity",
          "active_users_30d", "agent_identity", "knowledge_sources", "connects_external",
          "risk", "approved"]

EXAMPLE = """name,platform,publisher_type,owner,sponsor,status,last_activity,active_users_30d,agent_identity,knowledge_sources,connects_external,risk,approved
HR policy helper,Copilot Studio,Published by your org,adele@contoso.com,hr-leads@contoso.com,Available,2026-11-20,410,yes,SharePoint HR site,no,none,yes
Expense checker,Agent Builder,Shared by creator,,,Available,2026-11-02,12,no,OneDrive files,no,low,no
Invoice autopilot,Microsoft Foundry,Published by your org,ops-team@contoso.com,,Available,2026-11-25,0,yes,ERP API,yes,medium,yes
Sales research bot,Amazon Bedrock,External partner-built agents,lee@contoso.com,,Available,2026-08-01,3,no,,yes,high,no
Old FAQ bot,Copilot Studio,Published by your org,megan@contoso.com,,Available,2026-04-10,0,no,Public website,no,none,yes
"""


def yes(v):
    return str(v or "").strip().lower() in ("yes", "true", "1", "y")


def blank(v):
    return not str(v or "").strip()


def analyse(rows, stale_days, today):
    findings, by_platform = [], Counter()
    for r in rows:
        name = r.get("name") or "(unnamed)"
        platform = (r.get("platform") or "").strip() or "Unknown"
        by_platform[platform] += 1
        status = (r.get("status") or "").strip().lower()
        blocked = status in ("blocked", "deleted", "removed")
        risk = (r.get("risk") or "").strip().lower()
        pub = (r.get("publisher_type") or "").lower()
        active = 0
        try:
            active = int(float(r.get("active_users_30d") or 0))
        except ValueError:
            pass

        def add(sev, issue, action):
            findings.append({"agent": name, "platform": platform, "severity": sev,
                             "issue": issue, "action": action})

        if blank(r.get("owner")) and not blocked:
            add("Blocker", "No owner, agent still available",
                "Assign an owner (Agent registry > agent > Assign a new owner) or block it; "
                "for Agent Builder agents consider the reassign ownerless agents rule")
        if risk == "high" and not blocked:
            add("Blocker", "High risk signal and not blocked",
                "Investigate in Defender (Security for AI) and the registry Agents at risk view; "
                "block until resolved")
        if yes(r.get("agent_identity")) and blank(r.get("sponsor")):
            add("Major", "Agent identity without a recorded sponsor",
                "Record a sponsor in Entra (users, dynamic or Microsoft 365 groups; not security "
                "groups)")
        if "external" in pub and not yes(r.get("approved")) and not blocked:
            add("Major", "External publisher agent not approved",
                "Review publisher, permissions and data flows; decide approve or block")
        if yes(r.get("connects_external")) and not yes(r.get("approved")):
            add("Major", "Connects to external systems without approval",
                "Review tools and connectors under Agents > Tools and the Power Platform data "
                "policy")
        if not yes(r.get("agent_identity")) and ("foundry" in platform.lower() or
                                                 "external" in pub or
                                                 platform.lower() in ("amazon bedrock",
                                                                      "google vertex ai")):
            add("Major", "No Entra agent identity recorded for an autonomous or third-party agent",
                "Confirm the identity model; integrate through Agent ID or registry sync so "
                "Conditional Access and access reviews can apply")
        last = (r.get("last_activity") or "").strip()
        if last:
            try:
                age = (today - date.fromisoformat(last)).days
                if age > stale_days and active == 0:
                    add("Minor", "No activity for {} days".format(age),
                        "Confirm with the owner, then block or delete (30 day recovery window)")
            except ValueError:
                add("Minor", "last_activity is not YYYY-MM-DD", "Fix the export mapping")
        if platform == "Unknown":
            add("Minor", "Platform unknown", "Record where the agent is built and hosted")
        if blank(r.get("knowledge_sources")):
            add("Minor", "Knowledge sources not recorded",
                "Record grounding data so data security review can check labels and oversharing")
    order = {"Blocker": 0, "Major": 1, "Minor": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["agent"]))
    return {"agents": len(rows), "by_platform": dict(by_platform),
            "by_severity": dict(Counter(f["severity"] for f in findings)),
            "findings": findings}


def render(r, stale_days):
    out = ["# Agent inventory gaps", "",
           "{} agents read. Stale threshold {} days.".format(r["agents"], stale_days), "",
           "| Platform | Agents |", "|---|---|"]
    out += ["| {} | {} |".format(k, v) for k, v in sorted(r["by_platform"].items())]
    out += ["", "| Severity | Findings |", "|---|---|"]
    out += ["| {} | {} |".format(s, r["by_severity"].get(s, 0)) for s in ("Blocker", "Major", "Minor")]
    out += ["", "| Severity | Agent | Platform | Issue | Suggested action |", "|---|---|---|---|---|"]
    out += ["| {severity} | {agent} | {platform} | {issue} | {action} |".format(**f)
            for f in r["findings"]]
    out += ["", "Findings are suggestions for the agent owner and the AI administrator. This "
            "script changes nothing in the tenant."]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog=__doc__.split("\n\n", 1)[1])
    ap.add_argument("inventory", nargs="?", help="CSV inventory export")
    ap.add_argument("--example", action="store_true", help="print a sample CSV and exit")
    ap.add_argument("--stale-days", type=int, default=90)
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD) for repeatable runs")
    ap.add_argument("--map", action="append", default=[],
                    help="map a field to an export column, for example owner=Owner")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.example:
        sys.stdout.write(EXAMPLE)
        return 0
    if not a.inventory:
        ap.error("give an inventory CSV, or use --example")
    mapping = {f: f for f in FIELDS}
    for kv in a.map:
        if "=" not in kv:
            ap.error("--map needs field=Column")
        k, v = kv.split("=", 1)
        if k not in FIELDS:
            ap.error("unknown field {} (fields: {})".format(k, ", ".join(FIELDS)))
        mapping[k] = v
    with open(a.inventory, newline="", encoding="utf-8-sig") as f:
        raw = list(csv.DictReader(f))
    rows = [{k: r.get(col, "") for k, col in mapping.items()} for r in raw]
    today = date.fromisoformat(a.today) if a.today else date.today()
    r = analyse(rows, a.stale_days, today)
    print(json.dumps(r, indent=2) if a.json else render(r, a.stale_days))
    return 0


if __name__ == "__main__":
    sys.exit(main())
