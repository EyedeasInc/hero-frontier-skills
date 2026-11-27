---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Microsoft 365 Copilot or agent choice: the rung (Copilot as is, prebuilt, Agent Builder, declarative, Copilot Studio, custom engine), the Copilot Studio harness, generative versus classic orchestration, grounding sources, autonomy and identity, purchase model for Copilot Credits, license versus metered use, multi-agent pattern, or ALM approach. Records options with trade-offs, the decision, who made it and when, consequences for cost, security, ALM, support and exit, preview dependencies, and the Microsoft Learn sources checked. WHEN: write an ADR, record why we chose Copilot Studio, document the harness decision, declarative agent decision record, record the licensing decision, decision log entry, justify the agent architecture."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for each load-bearing decision in the assessment (users and licensing, rung, harness, autonomy and identity, grounding sources and owners, build and budget owners) and for any choice the team would otherwise argue about again.

## Steps

1. **Find the decision** in the assessment decision log with a named owner and date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: requirements and constraints with assessment IDs.
   - Options: at least two real options including the rejected one, with trade-offs in business terms.
   - Decision: one unambiguous sentence.
   - Consequences: always cover Copilot Credits and licensing (who pays, which users can use it), security and data (hand off depth to `ai-governance-architect`), ALM, support and skills, adoption, and exit cost (for example, migrating harness creates a new agent; Agent Builder copies are snapshots).
   - Preview dependencies: each with its Learn link and the date checked, and the fallback if the feature changes.
   - Sources: Microsoft Learn pages with dates; community sources credited by name.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. Supersede rather than edit history.
5. **Update the index** `adr/README.md` (number, title, status, date, owner).
6. **Link back** to the decision log entry.

## Rules

- A named person decides, not "the team".
- If you disagree with a recorded decision, add an **Architect's note** with your recommendation and the risk; do not soften the decision text.
- Every product, limit, rate or license fact carries a Learn link and date, or is marked "requires verification".
- Use placeholders (Contoso, `<tenantId>`, `<envUrl>`); ADRs end up in shared folders.
