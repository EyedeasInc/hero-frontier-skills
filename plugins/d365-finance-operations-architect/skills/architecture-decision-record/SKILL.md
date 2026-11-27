---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Dynamics 365 finance and operations choice: product fit (finance and operations or Business Central), legal entity and financial structure, licensing model and Premium editions, administration model (Power Platform admin center or Lifecycle Services) and environment topology, customization boundary and package plan, integration architecture, data migration history and cutover window, agent platform and identity. Records options, the decision, who made it and when, consequences for licensing, security, ALM, service updates, integration and exit cost, and the Microsoft Learn sources checked. WHEN: write an ADR, document this ERP decision, record why we chose dual-write, record the licensing decision, justify staying on Lifecycle Services, decision log entry, design rationale for Dynamics 365 Finance."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. ERP decisions outlive the people who made them; an ADR is how the support team learns, three years later, why the chart of accounts or the integration pattern looks the way it does.

Write one for every load-bearing decision in the assessment:

1. Product fit
2. Legal entity and financial structure
3. Users, roles and licensing (including Premium versus standard)
4. Environment and administration model
5. Customization boundary and package plan
6. Integration architecture
7. Data migration scope and cutover window

and for any other choice the team would otherwise argue about again (agent identity model, analytics path, service update window).

## Steps

1. **Find the decision** in the assessment's decision log, with a named owner and date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: requirement and constraints, quoting assessment IDs.
   - Options: at least two real options, including the rejected one, with trade-offs in business terms (cost, risk, time, skills, upgrade effort).
   - Decision: one unambiguous sentence.
   - Consequences: always check licensing and capacity, security and segregation of duties, environments and service updates, integration and data, support and skills, and exit cost.
   - Sources: Microsoft Learn pages with the date checked; community sources credited by name.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR that supersedes the old one.
5. **Update the index** `adr/README.md`: number, title, status, date, owner.
6. **Link back** from the decision log entry to the ADR number.

## Rules

- A named person decides, not "the project".
- If you recorded a decision you disagree with, add an **Architect's note** with your recommendation and the risk.
- Dates and deprecations (Lifecycle Services freeze and migration, Export to Data Lake, static ERP MCP server, service update rules) carry their Learn link and the date checked; see `../../references/platform-dates.md`.
- Prices in an ADR come from the `licensing-estimate` output and are labelled as quoted, pricing page reference, or missing.
- Use placeholders (Contoso, `https://contoso.operations.dynamics.com`, `<envUrl>`).
