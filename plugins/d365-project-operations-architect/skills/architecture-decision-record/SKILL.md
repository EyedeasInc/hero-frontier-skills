---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Dynamics 365 Project Operations choice: the requirement and constraints, the options considered with trade-offs, the decision, who made it and when, consequences for licensing, finance, pricing, resourcing, integration, support and exit cost, and the Microsoft Learn sources checked with their dates. Keeps a numbered ADR log next to the assessment. Typical Project Operations ADRs: deployment type, system of record for the final invoice and ledger, pricing dimension set, resource management mode, external scheduling for large projects, Team Members scope, moving to the modern architecture, Business Central integration. WHEN: write an ADR, record the Project Operations decision, document why we chose Core, record the pricing dimensions decision, decision log entry, justify the Project Operations architecture."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for each load-bearing decision in the assessment (deployment type, system of record for the ledger, tax and final invoice, who is licensed for what, pricing and costing model, resource management mode, scheduling engine) and for any choice the team would otherwise argue about again in six months.

## Steps

1. **Find the decision** in the assessment decision log, with a named owner and date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide. Never write an undecided choice as Accepted.
2. **Copy** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: the requirement and constraints with assessment IDs (for example B3, D-4, C-2).
   - Options: at least two real options, including the one rejected, with business trade-offs (cost, margin visibility, days to invoice, utilization, risk, time, skills).
   - Decision: one unambiguous sentence.
   - Consequences: licensing, security, ALM, support, exit cost, and for Project Operations also finance and accounting, pricing, resourcing and integration.
   - Sources: the Microsoft Learn pages checked with dates; community sources credited by name.
4. **Label status and lifecycle facts.** If an option relies on a production-ready preview (for example the Time Entry, Approvals or Expense agent), say so in the option title and name who accepted the risk. If an option relies on something retired or ending (Project Online after September 30, 2026, standalone Project for the web, new Lifecycle Services projects for new customers, Export to Azure Data Lake, the legacy Field Service integration with finance and operations on February 28, 2027), reject it or record the migration it forces. For irreversible steps (opting a legal entity in to the modern architecture, removing company pricing dimensions in Core), say they cannot be undone.
5. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR; do not edit history.
6. **Update the index** `adr/README.md`: number, title, status, date, owner. **Link back** from the decision log.

## Rules

- A named person decides, not "the project".
- If you disagree with a recorded decision, add an **Architect's note**; do not soften the decision text.
- Product, limit and license facts carry a Learn link and date, or "requires verification". Prices come from `licensing-estimate`, never from memory. Pricing and invoicing ADRs name the finance owner who agreed them.
- Use placeholders (Contoso, `<envUrl>`) for tenant and environment details.
