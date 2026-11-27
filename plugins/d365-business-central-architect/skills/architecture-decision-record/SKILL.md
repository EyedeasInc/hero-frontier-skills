---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Dynamics 365 Business Central choice: the context and requirement, the options considered with trade-offs, the decision, who made it and when, consequences for licensing and capacity, update compatibility, security, support and exit cost, and the Microsoft Learn sources checked. Keeps a numbered ADR log next to the assessment so decisions survive partner changes, staff changes and audits. WHEN: write an ADR, architecture decision record, document this decision, record why we chose Business Central over Finance and Operations, record the AppSource versus extension decision, record the environment topology, record the migration history decision, decision log entry, justify the ERP design."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. ERP projects outlive their implementation partner, so the record matters more here than almost anywhere. Write one for every load-bearing decision in the assessment and for any other choice the team would otherwise argue about again in six months.

Typical Business Central ADRs:

| Decision | Usually decided in |
|---|---|
| Business Central rather than Finance and Operations (or the reverse) | `solution-fit` |
| Environment and company topology, including companies per environment | `solution-fit` |
| Edition and experience per company (Essentials or Premium) | `solution-fit`, `licensing-estimate` |
| AppSource app versus per-tenant extension for a gap | `extension-strategy` |
| System of record for customers, contacts and items, and the sync direction | `integration-patterns` |
| Integration pattern for a high volume flow (APIs, webhooks, virtual tables, mirroring) | `integration-patterns` |
| Migration path and history depth | `data-migration` |
| Which agents to run, the billing model and the review rule | `copilot-and-agents` |
| CSP partner, delegated admin and update ownership | `assessment-interview` |

## Steps

1. **Find the decision.** It should already be in the assessment's decision log with a named owner and a date. If it is not decided yet, do not write it as decided: write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy the template** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment file. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: the requirement and constraints, quoting the assessment IDs (for example A3, D-4, C-2).
   - Options: at least two real options, including the one rejected. For each, trade-offs in business terms (cost, risk, time, skills), not only feature names.
   - Decision: one sentence, unambiguous.
   - Consequences: always check licensing and capacity, environments, compatibility with the twice yearly major updates, security, support ownership and exit cost.
   - Sources: the Microsoft Learn pages you checked, with the date. Community sources, if used, credited by name and listed in `../../references/community-credits.md`.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR that supersedes the old one; do not edit history.
5. **Update the index** `adr/README.md` (create it if missing): number, title, status, date, owner.
6. **Link back.** Add the ADR number to the decision log entry in the assessment.

## Rules

- A named person decides, not "the project" or "the partner".
- If you recorded a decision you disagree with, add an **Architect's note** with your recommendation and the risk. Do not soften the decision text.
- Facts about products, limits, prices or deprecations carry a Learn link and the date checked, or are marked "requires verification". Prices come from `licensing-estimate`, never from memory.
- Use placeholders (Contoso, `CRONUS`, `<tenantId>`, `<environmentName>`) for tenant and environment details; ADRs often end up in shared folders.
