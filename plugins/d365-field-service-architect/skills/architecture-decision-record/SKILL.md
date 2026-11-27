---
name: architecture-decision-record
description: "Write an architecture decision record (ADR) for a Dynamics 365 Field Service choice: the requirement and constraints, the options considered with trade-offs, the decision, who made it and when, consequences for licensing, scheduling, mobile and offline, integration, support and exit cost, and the Microsoft Learn sources checked with their dates. Keeps a numbered ADR log next to the assessment. Typical Field Service ADRs: Field Service versus a Power Apps custom build, scheduling engine, offline versus the new mobile experience, conflict detection, inventory system of record, Project Operations integration model, contractor licensing, Connected Field Service on IoT Hub. WHEN: write an ADR, record the Field Service decision, document why we chose RSO, record the offline decision, decision log entry, justify the Field Service architecture."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Architecture decision record

An ADR captures one decision that is expensive to reverse, why it was made, and what it commits the project to. Write one for each load-bearing decision in the assessment (who is licensed for what, system of record for inventory and invoicing, scheduling approach, mobile and offline approach, contractor model, integration with finance and operations) and for any choice the team would otherwise argue about again in six months.

## Steps

1. **Find the decision** in the assessment decision log, with a named owner and date. If it is not decided, write the ADR with status **Proposed** and list what is needed to decide. Never write an undecided choice as Accepted.
2. **Copy** `assets/adr-template.md` to `adr/ADR-<nnn>-<short-title>.md` next to the assessment. Number sequentially; never reuse a number.
3. **Fill every section.**
   - Context: the requirement and constraints with assessment IDs (for example B3, D-4, C-2).
   - Options: at least two real options, including the one rejected, with business trade-offs (cost, first-time fix rate, travel, risk, time, skills).
   - Decision: one unambiguous sentence.
   - Consequences: licensing, security, ALM, support, exit cost, and for Field Service also scheduling, mobile and offline, and integration.
   - Sources: the Microsoft Learn pages checked with dates; community sources credited by name.
4. **Label status and lifecycle facts.** If an option relies on a preview feature (for example the Scheduling Operations Agent or Service Agent), say preview in the option title and name who accepted the risk. If an option relies on something with an end date (the legacy finance and operations integration on February 28, 2027, Guides and Remote Assist on December 31, 2026, side chat and App Skills on January 1, 2027), reject it or record the migration it forces.
5. **Status values:** Proposed, Accepted, Superseded by ADR-nnn, Deprecated. When a decision changes, write a new ADR; do not edit history.
6. **Update the index** `adr/README.md`: number, title, status, date, owner. **Link back** from the decision log.

## Rules

- A named person decides, not "the project".
- If you disagree with a recorded decision, add an **Architect's note**; do not soften the decision text.
- Product, limit and license facts carry a Learn link and date, or "requires verification". Prices come from `licensing-estimate`, never from memory.
- Use placeholders (Contoso, `<envUrl>`) for tenant and environment details.
