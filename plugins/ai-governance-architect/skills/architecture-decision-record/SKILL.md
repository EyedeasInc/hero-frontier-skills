---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for an AI governance choice: the context and requirement, the options with trade-offs in risk, cost, friction and licensing, the decision, who made it and when, consequences for identity, data security, threat protection, records and support, and the Microsoft Learn sources checked with their release status. Keeps a numbered ADR log next to the governance assessment. WHEN: write an ADR, record the governance decision, document why we chose Agent 365, decision on Restricted Content Discovery, record the agent identity model, Copilot rollout before remediation, accepted risk, design rationale, decision log entry."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made and what it commits the organization to. Write one for every load-bearing decision in the governance assessment (accountability model, control plane scope, agent identity model, data exposure position, licensing posture, evidence and retention) and for any accepted residual risk.

Typical AI governance ADRs: register third-party agents through registry sync versus leave them out; autonomous agent identities versus delegated only; roll out Copilot before, during or after oversharing remediation; block or allow external publisher agents; Agent 365 for all users versus owners and sponsors only versus Microsoft 365 E7; exclude external email from Copilot grounding; retention period for AI interactions; who may see prompt content.

## Steps

1. **Find the decision** in the assessment's decision log with its owner and date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: the risk or requirement and constraints, quoting assessment IDs.
   - Options: at least two real options, including the one rejected, with trade-offs in risk, user friction, admin effort and licensing.
   - Decision: one sentence.
   - Consequences: identity, data security, threat protection, records, support, licensing and exit cost.
   - Sources: the Microsoft Learn pages checked, with the date and whether each feature relied on is GA, preview or retiring.
4. **Status**: Proposed, Accepted, Superseded by ADR-nnn, Deprecated. A changed decision gets a new ADR that supersedes the old one.
5. **Update** `adr/README.md` (number, title, status, date, owner) and link the ADR from the decision log.

## Rules

- A named person decides, not "the team".
- If you disagree with the decision, add an **Architect's note** with your recommendation and the risk. Do not soften the decision text.
- A decision that relies on a preview feature lists the fallback if the feature changes or does not reach general availability.
- Prices come from `estimate-licensing` output or a customer quote, never from memory.
- Placeholders only (Contoso, `<tenantId>`); ADRs end up in shared folders.
