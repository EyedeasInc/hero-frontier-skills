---
name: policy-pack
description: "Produce a starter set of AI governance policies for an organization, each policy statement mapped to the Microsoft control that enforces or evidences it (Microsoft 365 admin center agent settings, Agent 365 registry and templates, Entra Agent ID and Conditional Access, Purview DLP, labels, retention and audit, Defender Security for AI, SharePoint Advanced Management, Power Platform data policies), with owner, enforcement mode, licensing and review date. Tailors the starter pack to the assessment and marks every policy as proposed until a named person approves it. WHEN: AI policy, agent policy, governance policies, AI acceptable use policy, policy pack, map policies to controls, control framework for agents, what policies do we need for Copilot, AI standard, ISO 42001 controls, starter governance policies."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Governance policy pack

A policy that no control enforces or evidences is a wish. This AI skill turns the assessment into a short set of policy statements and maps each one to the Microsoft control that enforces it, the evidence an auditor would ask for, and who owns it. The starter pack is in `assets/policy-pack.md`; the control facts are in `../../references/control-map.md`.

## Steps

1. **Read the assessment.** Regulations (A2), risk appetite (A1), estate (B), identity model (C1), data position (C2, C3), licensing (B4). If the assessment does not exist, run `governance-assessment` first or record that the pack is generic and every row is an assumption.
2. **Copy** `assets/policy-pack.md` to `<customer>-ai-policy-pack.md`.
3. **Tailor each policy.** Keep, change or drop it, and record why. Fill the enforcement column only with controls the customer is licensed for; if a policy needs an unlicensed control, say so and offer the manual or detective alternative (for example a quarterly review instead of Agent 365 management rules).
4. **Set the mode** per control: **Detect** (simulation, report-only, audit), **Warn** (policy tips, override with justification) or **Enforce** (block). New controls start in Detect with a date to move on.
5. **Name an owner** for each policy (a role and a person) and a review date. Status stays **Proposed** until the named approver accepts it; record the approval in the decision log.
6. **Cross-check** with `rollout-readiness` (which policies are gates) and `responsible-ai-review` (which policies trigger a review).
7. **Map to frameworks** only when the customer asks and names the framework (for example ISO/IEC 42001 or the EU AI Act). Map to clauses the customer's compliance team confirms; do not invent clause numbers.

## Rules

- Microsoft UI labels verbatim in the enforcement column, so an administrator can find the setting.
- Preview controls are marked "(preview)" and cannot be the only enforcement for a policy the customer must prove to an auditor.
- Retired or retiring controls (Restricted SharePoint Search) are never the enforcement for a new policy.
- Keep the pack short. Fifteen policies people follow beat sixty nobody reads.
- Placeholders only (Contoso, `<tenantId>`); policy packs travel.

## Output

`<customer>-ai-policy-pack.md` with the tailored table, the change log from the starter pack, licensing gaps, and open items. Offer `architecture-decision-record` for any policy with a costly trade-off (for example blocking external publishers or excluding external email from Copilot grounding).
