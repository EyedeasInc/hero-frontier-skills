---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Dynamics 365 Sales choice: the requirement and constraints, at least two real options with trade-offs, the decision, who made it and when, consequences for licensing, security, ALM, seller adoption and Copilot Credits, and the Microsoft Learn sources checked. Keeps a numbered ADR log next to the assessment so decisions survive staff changes, renewals and audits. WHEN: write an ADR, architecture decision record, document why we chose Sales Enterprise, record the Sales vs custom build decision, record the security model decision, record the agent rollout decision, justify the CRM architecture, design rationale."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for every load-bearing decision in the assessment, and for any choice the team would otherwise argue about again at renewal time. Typical Sales ADRs:

- License per persona (for example Sales Premium only for account executives who use sequences at scale).
- Dynamics 365 Sales versus a custom Power Apps model-driven build.
- Sales Hub customization versus custom apps.
- System of record and price master for products, prices and orders (Business Central, Supply Chain Management with dual-write, another ERP).
- Security model: hierarchical or matrix business units, teams, hierarchy security.
- Forecast design: template, rollup, premium forecasting.
- Copilot and agents: Sales agent versus Copilot in Dynamics 365 Sales, Sales Qualification Agent mode, Copilot Credit budget and owner.
- Marketing hand-off and consent ownership.

## Steps

1. **Find the decision** in the assessment's decision log, with a named owner and a date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide. Never write an undecided choice as decided.
2. **Copy the template** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: the requirement and constraints, quoting assessment IDs (for example A2, D-3, O-5).
   - Options: at least two real options, including the rejected one, with trade-offs in business terms (cost per seller, time to value, what sellers gain or lose, maintenance).
   - Decision: one unambiguous sentence.
   - Consequences: licensing and cost, security, ALM, seller adoption, Copilot and credits, support, exit cost. For license decisions include the calculator output (`licensing-estimate`) and note which prices are customer quotes, US list prices or missing.
   - Sources: Microsoft Learn pages with the date checked; community sources credited by name.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR that supersedes the old one.
5. **Update the index** `adr/README.md` (create it if missing): number, title, status, date, owner.
6. **Link back** from the decision log entry to the ADR number.

## Rules

- A named person decides, not "the project".
- If you disagree with a recorded decision, add an **Architect's note** with your recommendation and the risk. Do not soften the decision text.
- Product, limit and license facts carry a Learn link and date, or are marked "requires verification". Decisions that rest on a feature with a published deprecation date must say so.
- Use placeholders (Contoso, `<envUrl>`) for tenant and environment details.
