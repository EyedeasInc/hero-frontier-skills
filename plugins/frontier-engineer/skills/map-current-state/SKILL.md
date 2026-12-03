---
name: map-current-state
description: "Map what the customer already licenses and where their data and systems live before recommending anything new: Microsoft 365 and Copilot seats, Dynamics 365 and Business Central, Power Platform and Dataverse capacity, Power BI and Fabric, Azure subscriptions, non-Microsoft systems of record, integrations, tenants, identity and regions. Works only from exports and answers the customer provides (admin center reports, contracts, inventories), marks every gap as an open item, and never guesses seat counts. WHEN: map the current state, what do we already own, license inventory, current state architecture, as-is landscape, where does our data live, which systems do we have, existing Microsoft licenses, before we buy more, current state map."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Map the current state

Most customers already pay for capabilities they do not use. A current state map makes that visible and prevents recommending something they own. It also shows where data lives, which drives integration effort, residency and cost.

**Work only from evidence.** Seat counts, capacity and regions come from exports or from someone who can see them. Anything you infer is an assumption; anything unknown is an open item with an owner. Never fill a seat count from a typical company of that size.

## Where the evidence comes from

Ask the customer's admins for these exports, or ask them to read the figures to you. Name the exact place so they can find it.

| What | Where an admin finds it |
|---|---|
| Microsoft 365, Copilot, Dynamics 365, Power Platform and Power BI subscriptions and seat counts | Microsoft 365 admin center, **Billing** > **Your products**, and **Billing** > **Licenses** |
| Power Platform environments, regions, managed status, Dataverse capacity | Power Platform admin center, **Manage** > **Environments**, and **Licensing** > **Dataverse** |
| Apps, flows and agents in use | Power Platform admin center, **Manage** > **Inventory** (see [inventory](https://learn.microsoft.com/power-platform/admin/power-platform-inventory)) |
| Copilot Studio credits and consumption | Power Platform admin center, **Licensing** > **Copilot Studio** |
| Power BI and Fabric capacities | Fabric admin portal, **Capacity settings**; Azure portal for F SKU subscriptions |
| Azure subscriptions and spend | Azure portal, **Cost Management** (the `azure-cost` plugin can analyze it) |
| Business Central environments | Business Central admin center |
| Non-Microsoft systems | The customer's application inventory or CMDB, or interviews with system owners |

If the customer allows it and the Work IQ MCP server is connected, you can use it to find organizational context (owners, documents describing systems). Work IQ is permission trimmed and usage billed; confirm the customer is comfortable before using it, and never treat what it returns as a license count.

## Steps

1. Read the assessment file (`<customer>-frontier-assessment.md`) sections B1 to B3, if it exists.
2. Copy `assets/current-state-map-template.md` to `<customer>-current-state-map.md`.
3. Fill each table from the evidence. Put the source and date next to every number (for example "M365 admin center export, 2026-11-20").
4. Mark **unused or underused entitlements**: seats assigned but inactive, Copilot Credits or Dataverse capacity unused, Power BI Pro seats when a capacity already covers viewers, Business Central readers who could use Microsoft 365 access. These are savings or quick wins; list them for `executive-brief`.
5. Mark **renewal dates**. A recommendation that lands two months before a renewal is easier to fund.
6. Draw the data map: for each business domain, the system of record, where it is hosted, the region, who owns it, and how it integrates. A simple Mermaid diagram helps executives; offer one.
7. List open items for every gap, with an owner (for example "Microsoft 365 admin" or "finance system owner") and a needed-by date. Update the assessment's decision log and open items.

## Output

`<customer>-current-state-map.md` with:

1. **Licenses held:** product, quantity, assigned, active (if known), renewal date, source.
2. **Capacity:** Dataverse, Copilot Credits, Fabric or Power BI capacity, Azure commitments.
3. **Environments and tenants:** tenant count, Power Platform environments by type and region, Business Central and finance and operations environments.
4. **Systems of record by domain:** domain, system, hosting, region, owner, integration method.
5. **Integrations:** source, target, method, frequency, owner.
6. **Observations:** unused entitlements, overlaps (two tools doing the same job), risks (unsupported versions, shadow IT, single points of failure).
7. **Open items.**

The `state-analyst` agent can parse exports (CSV or Excel saved as CSV) and draft the tables; review its output before it goes into the map.
