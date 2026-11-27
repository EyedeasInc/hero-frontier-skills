---
name: rollout-readiness
description: "Decide whether a Microsoft 365 Copilot, Copilot Chat or agent rollout wave is ready, using explicit gates mapped to Microsoft controls: accountability, licensing, oversharing remediation (data access governance reports, DSPM for AI assessment, Restricted Content Discovery), labels and DLP for Copilot in simulation then enforced, agent settings and approval flow, identity and Conditional Access for agents, threat protection on, audit and retention, responsible AI review, support and adoption, and a pause criterion. Each gate is Pass, Fail or Waived with a named owner and evidence; never marks a gate passed without evidence. WHEN: Copilot rollout readiness, are we ready for Copilot, go live checklist for agents, rollout gates, Copilot deployment plan, pilot to broad rollout, readiness review, agent production readiness, go or no go."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot and agent rollout readiness

A rollout gate is a question with evidence, an owner and a consequence. This AI skill runs the gates for one rollout wave (for example "Copilot for the finance department" or "the HR policy agent to all employees") and returns Go, Go with conditions, or No go. The gate list is `assets/rollout-gates.md`; control facts are in `../../references/control-map.md`.

Microsoft's own sequence for Copilot is discover risks, protect grounding data, protect interactions, govern interactions ([Purview deployment model for agents](https://learn.microsoft.com/purview/deploymentmodels/depmod-sc-agents-deployment)), with SharePoint Advanced Management for oversharing ([get ready with SAM](https://learn.microsoft.com/microsoft-365/copilot/get-ready-copilot-sharepoint-advanced-management)). The gates follow that order.

## Steps

1. **Define the wave**: audience (groups, count), scope (Copilot, Copilot Chat, named agents), date, owner. Record it in the assessment (E1).
2. **Copy** `assets/rollout-gates.md` to `<customer>-rollout-<wave>.md`.
3. **Collect evidence per gate.** Evidence is a report, an export, a policy name with its mode, or a signed record, with a date. A statement in a meeting is not evidence; record it as an assumption with an owner to confirm.
4. **Score**: **Pass** (evidence attached), **Fail** (evidence shows a gap), **Waived** (a named person accepts the risk, with an expiry and a compensating control), **Unknown** (no evidence yet; counts as Fail for the decision).
5. **Decide**: all critical gates Pass or Waived means Go. Any critical gate Fail or Unknown means No go. Non-critical gaps become conditions with owners and dates.
6. **Pause criterion**: write down what would pause the wave after go-live (for example a confirmed oversharing incident, a DLP bypass, a high-severity agent alert) and who decides.
7. **Record** the decision in the decision log with the approver's name. You recommend; the wave owner decides.

## Rules

- Never mark a gate Pass without evidence, even if the customer is confident.
- Do not accept Restricted SharePoint Search as the oversharing control for a new wave: new enablement is blocked from July 31, 2026, and Microsoft says it is not a security boundary.
- Licensing gates use `estimate-licensing`, never remembered prices.
- Preview controls can support a gate but cannot be the only evidence for a critical gate.
- Rolling out before remediation is the customer's call; if they make it, record a Waived gate with the risk owner and an Architect's note.

## Output

The completed gate sheet, the decision with conditions, the pause criterion, and the next wave's prerequisites.
