---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Dynamics 365 Human Resources choice: product shape (Human Resources, the Human Resources module in Finance, or a custom Power Apps build), a separate or shared finance and operations environment, payroll provider and integration pattern, licensing model per persona, security and privacy model, virtual tables versus dual-write, recruiting in or out of Human Resources, use of a preview feature or an agent over HR data. Records context, options with trade-offs, the decision, who made it and when, consequences for licensing, privacy, ALM and support, and the Microsoft Learn sources checked. Keeps a numbered ADR log next to the assessment. WHEN: write an ADR for HR, document the HR decision, record why we chose Dynamics 365 Human Resources, record the payroll decision, record the environment decision, decision log entry, justify the HR architecture."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for each load-bearing decision in the assessment and for any choice the team would otherwise argue about again in six months.

Typical Human Resources ADRs:

- Product shape: Human Resources, the Human Resources module in Finance, or a custom Power Apps build.
- Environment topology: Human Resources in its own finance and operations environment or shared with Finance (a shared decision; the Finance and Operations architect is consulted).
- Payroll provider and integration pattern per country.
- Licensing model per persona (full, self service, attach, Team Members).
- Security and privacy model, including which HR data may leave Human Resources.
- Virtual tables versus dual-write for HR data in Dataverse.
- Recruiting in the Recruiting add-on or an external applicant tracking system.
- Using a preview feature (for example the Onboarding agent) or giving an agent access to HR data.

## Steps

1. **Find the decision** in the assessment's decision log with a named owner and date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide.
2. **Copy** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: requirement and constraints, quoting assessment IDs.
   - Options: at least two real options, including the rejected one, with trade-offs in business terms.
   - Decision: one unambiguous sentence.
   - Consequences: always check licensing, privacy and security, ALM and environments, payroll and Finance impact, support, exit cost.
   - Sources: Microsoft Learn pages with the date checked; community sources credited by name.
4. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. Changes get a new ADR that supersedes the old one.
5. **Update the index** `adr/README.md`: number, title, status, date, owner.
6. **Link back** from the decision log entry to the ADR number.

## Rules

- A named person decides, not "the project". Shared decisions with Finance name both decision makers.
- If you recorded a decision you disagree with, add an **Architect's note** with your recommendation and the risk.
- Product, licensing and date facts carry a Learn link and the date checked, or "requires verification". Preview features are labelled preview.
- No employee personal data and no real tenant or environment identifiers; use Contoso and `<envUrl>`.
