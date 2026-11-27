---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Dynamics 365 Customer Service or Contact Center choice: platform fit and edition, license per seat group, telephony and numbers, routing model, SLA and entitlement policy, knowledge ownership, AI agent harness and autonomy, data residency for Copilot, build and support ownership. Records context, options with trade-offs, the decision, who made it and when, consequences for licensing, customers, representatives, security, ALM and support, and the Microsoft Learn sources checked. Keeps a numbered ADR log next to the assessment. WHEN: write an ADR, document this decision, record why we chose Contact Center, record the Professional versus Enterprise decision, record the telephony decision, justify the routing design, decision log entry, design rationale."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for each load-bearing decision in the assessment, and for any other choice the team would otherwise argue about again in six months.

Typical Customer Service ADRs:

| Decision | Why it is load-bearing |
|---|---|
| Platform fit and edition per seat group | Restricted tables and edition differences decide what can be built and what it costs |
| Contact Center with Customer Service or with another CRM | Where case history, routing and AI live, and who supports each |
| Telephony: Azure Communication Services numbers or own carrier through direct routing | Number portability, emergency calling, SMS, environment binding of numbers |
| Basic or unified routing; push or pick | Representative experience, fairness, reporting |
| SLA and entitlement policy | Contractual promises to customers; pause behavior cannot change on a saved SLA item |
| Knowledge ownership and AI drafting | What customers and agents are told |
| Self service harness and autonomy level for agents | Billing model, handoff, risk |
| Copilot data movement across regions | Data residency and compliance |
| Build and support ownership | Who changes routing, SLAs and knowledge after go-live |

## Steps

1. **Find the decision** in the assessment's decision log, with a named owner and a date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy the template** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment file. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: the requirement and constraints, quoting assessment IDs (for example A2, B2, D-4, C-2).
   - Options: at least two real options, including the one rejected, with trade-offs in business terms (cost, risk, time, customer and representative experience, skills).
   - Decision: one unambiguous sentence.
   - Consequences: always check licensing (run `licensing-estimate` if the decision changes seats or credits), customers and representatives, security and compliance, ALM, support, and exit cost.
   - Sources: the Microsoft Learn and pricing pages checked, with the date. Community sources credited by name.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR that supersedes the old one; do not edit history.
5. **Update the index** `adr/README.md` (create it if missing): number, title, status, date, owner.
6. **Link back:** add the ADR number to the decision log entry in the assessment.

## Rules

- A named person decides, not "the project" or "the team".
- If you record a decision you disagree with, add an **Architect's note** with your recommendation and the risk. Do not soften the decision text.
- Facts about products, limits, prices or licenses carry a source link and the date checked, or are marked "requires verification". A price Microsoft does not publish is written as "customer quote needed".
- Never base a decision on a deprecated or preview feature without saying so in Consequences and naming the replacement or the general availability risk.
- Use placeholders (Contoso, `<envUrl>`, `+1 555 0100`) for tenant, environment and phone details; ADRs end up in shared folders.
