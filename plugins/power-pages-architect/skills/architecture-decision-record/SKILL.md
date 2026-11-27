---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Power Pages choice: the context and requirement, the options considered with trade-offs, the decision, who made it and when, consequences for licensing (authenticated and anonymous capacity), security and data exposure (web roles, table permissions, Web API fields), site type and build tooling, ALM and support, and the Microsoft Learn sources checked. Keeps a numbered ADR log next to the Power Pages assessment so decisions survive staff changes and audits. WHEN: write an ADR for Power Pages, record why we chose a classic site or an SPA, document the identity provider decision, record the table permission model, record the licensing decision for a portal, justify the Power Pages architecture, Power Pages design rationale."
license: MIT
metadata:
  author: Victor Dantas
  version: "1.1.0"
---

# Power Pages architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for every load-bearing decision in the Power Pages assessment (`assessment-interview`): audience and identity, site type (classic or SPA, from `site-type-decision`), data exposure model, licensing model, environment and ALM topology, build and support ownership. Write one for any other choice the team would otherwise argue about again in six months, for example opening the Web API on a sensitive table or using Global scope on a table permission.

## Steps

1. **Find the decision.** It should already be in the assessment's decision log (`<customer>-pages-assessment.md`) with a named owner and a date. If it is not decided yet, do not write it as decided: write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy the template** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment file. Number sequentially; never reuse a number. If a `power-platform-architect` ADR log already exists for the same customer, continue its numbering in the same `adr/` folder instead of starting a second sequence.
3. **Fill every section.**
   - Context: the requirement and constraints, quoting the assessment IDs (for example A2, B1, D-4, O-3).
   - Options: at least two real options, including the one rejected. For each, trade-offs in business terms (cost per visitor, risk of exposing data, time, skills, who can change a page), not only feature names.
   - Decision: one sentence, unambiguous.
   - Consequences: what this now requires or rules out. Always check licensing (capacity per site and per environment, priced with `pp-licensing`, never from memory), security and data exposure, site type and build tooling (this plugin's `pp-*` AI skills for classic sites, Microsoft's `power-pages` plugin for SPA sites), ALM, support and exit cost.
   - Sources: the Microsoft Learn pages you checked, with the date. Community sources, if used, credited by name.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR that supersedes the old one; do not edit history.
5. **Update the index** `adr/README.md` (create it if missing): number, title, status, date, owner.
6. **Link back.** Add the ADR number to the decision log entry in the assessment.

## Power Pages points to cover

| Decision | Make sure the ADR states |
|---|---|
| Site type | The criteria scored in `site-type-decision`, the hard stops, and what the customer gives up (for SPA: no Pages or Styling workspace, no Liquid, no out-of-the-box forms and lists; for classic: framework-level UI freedom) |
| Identity | Identity providers, registration or invitation, contact matching, who owns the app registrations and their secrets |
| Data exposure | Each table, the persona and web role, the permission scope and privileges, Web API field lists (never `*` on sensitive tables), column permissions, and how it was tested |
| Licensing | Visitor counts and their source, per site and per environment, the `pp-licensing` output, and which counts are assumptions |
| ALM | Environments, how changes move (`pac pages upload`, solutions and pipelines, `upload-code-site`), and the data model |

## Rules

- A named person decides, not "the project" or "the team".
- If you recorded a decision you disagree with, add an **Architect's note** with your recommendation and the risk. Do not soften the decision text.
- Facts about products, limits or licenses carry a Learn link and the date checked, or are marked "requires verification".
- Use placeholders (Contoso, `<envUrl>`, `<siteId>`) for tenant, environment and site details; ADRs often end up in shared folders.
