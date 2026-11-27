---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Microsoft Foundry choice: platform (Foundry or Copilot Studio), agent runtime, model and deployment type, data residency, network isolation, knowledge architecture, multi-agent pattern, autonomy and approvals, evaluation gate, governance owner. Records context, options with trade-offs, the decision, who made it and when, consequences for cost, security, operations and exit, preview and retirement risk, and the Microsoft Learn sources checked. Keeps a numbered ADR log next to the assessment. WHEN: write an ADR, architecture decision record, document why we chose hosted agents, record the network isolation decision, record the model choice, justify the architecture, design rationale, decision log entry."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for each load-bearing decision in the assessment (platform, agent runtime, data residency and deployment type, network isolation, knowledge architecture, autonomy and approvals, governance owner) and for any other choice the team would otherwise argue about again in six months.

## Steps

1. **Find the decision** in the assessment decision log, with a named owner and a date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: requirement and constraints with assessment IDs.
   - Options: at least two real options, including the rejected one, with trade-offs in business terms (cost, risk, time, skills).
   - Decision: one unambiguous sentence.
   - Consequences: cost, security and compliance, operations and support, evaluation and safety, exit cost.
   - **Preview and lifecycle risk**: for each feature or model the decision depends on, state GA or preview, and any published retirement date (for example classic agents retire March 31, 2027; the workflow designer is unsupported after December 1, 2026). A decision that rests on a preview feature needs a fallback.
   - Sources: Microsoft Learn pages with the date checked; community sources credited by name.
4. **Status values**: Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR that supersedes the old one.
5. **Update the index** `adr/README.md`: number, title, status, date, owner.
6. **Link back** from the decision log entry.

## Rules

- A named person decides, not "the team".
- If you disagree with a recorded decision, add an **Architect's note** with your recommendation and the risk; do not soften the decision text.
- Product, limit, status and price facts carry a Learn link and date, or are marked "requires verification".
- Use placeholders (Contoso, `<subscriptionId>`, `<tenantId>`); ADRs end up in shared folders.
