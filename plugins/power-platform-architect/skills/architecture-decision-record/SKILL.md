---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Power Platform choice: the context and requirement, the options considered with trade-offs, the decision, who made it and when, consequences for licensing, security, ALM and support, and the Microsoft Learn sources checked. Keeps a numbered ADR log next to the assessment so decisions survive staff changes and audits. WHEN: write an ADR, architecture decision record, document this decision, record why we chose Dataverse, record the licensing decision, decision log entry, justify the architecture, design rationale."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for every load-bearing decision in the assessment (users and licensing model, system of record, tenant and environment topology, security model, agent harness and billing model, build and support ownership) and for any other choice the team would otherwise argue about again in six months.

## Steps

1. **Find the decision.** It should already be in the assessment's decision log with a named owner and a date. If it is not decided yet, do not write it as decided: write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy the template** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment file. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: the requirement and constraints, quoting the assessment IDs (for example A2, D-4, C-2).
   - Options: at least two real options, including the one rejected. For each, trade-offs in business terms (cost, risk, time, skills), not only feature names.
   - Decision: one sentence, unambiguous.
   - Consequences: what this now requires or rules out. Always check licensing, security, ALM, support and exit cost.
   - Sources: the Microsoft Learn pages you checked, with the date. Community sources, if used, credited by name.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR that supersedes the old one; do not edit history.
5. **Update the index** `adr/README.md` (create it if missing): number, title, status, date, owner.
6. **Link back.** Add the ADR number to the decision log entry in the assessment.

## Rules

- A named person decides, not "the project" or "the team".
- If you recorded a decision you disagree with, add an **Architect's note** with your recommendation and the risk. Do not soften the decision text.
- Facts about products, limits or licenses carry a Learn link and the date checked, or are marked "requires verification".
- Use placeholders (Contoso, `<envUrl>`) for tenant and environment details; ADRs often end up in shared folders.
