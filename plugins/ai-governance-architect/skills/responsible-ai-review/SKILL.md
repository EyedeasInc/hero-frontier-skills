---
name: responsible-ai-review
description: "Run a responsible AI review of an AI app, Copilot extension or agent before it goes to production, based on the six Microsoft Responsible AI principles (fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability) and the Microsoft Responsible AI Impact Assessment approach: intended uses and stakeholders, sensitive uses, harms and mitigations, human oversight, transparency to users, evaluation evidence, and sign-off. Also covers AB-100 review items: prompt manipulation and mitigations, data residency and movement, access controls on grounding and tuning data. Produces a review record with an owner and decision; never approves on the customer's behalf. WHEN: responsible AI review, impact assessment, RAI assessment, ethical review of an agent, is this agent safe to launch, sensitive use, fairness review, transparency note, human in the loop, prompt injection mitigations, AI risk review."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Responsible AI review

Microsoft's Responsible AI Standard puts six principles into practice through goals, requirements and practices, with the **impact assessment** at its center ([Microsoft's RAI program](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence)). Microsoft recommends partners and customers use a similar process: assess the impact with the Microsoft Responsible AI Impact Assessment Template, review it with diverse stakeholders, mitigate, and measure whether mitigations work ([example guidance](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/ml-transparency-note)). This AI skill runs that process for one use case at a time and writes the record.

You do not approve anything. You prepare the record; a named person on the customer side decides.

## Inputs

The use case description, the agent design (instructions, knowledge, tools, autonomy), the governance assessment (A2 regulations, E2 RAI process), and evaluation results if any exist. Copy `assets/rai-review-template.md` to `<customer>-rai-<usecase>.md`.

## Steps

1. **Intended use and boundaries.** What the system does, for whom, and what it must not be used for. Who is affected without using it (stakeholders).
2. **Sensitive use screen.** Does it influence employment, education, credit, housing, insurance, health, legal status, safety, or access to essential services, or could it cause physical or psychological harm? If yes, escalate to the customer's AI council or legal before design continues, and record the escalation.
3. **Principles walk-through.** For each principle, list potential harms, existing mitigations, gaps and the owner:
   - **Fairness**: could similar people get different outcomes? Which test shows they do not?
   - **Reliability and safety**: grounding quality (accuracy, relevance, timeliness), fallback behavior, what happens on low confidence, evaluation sets and pass criteria.
   - **Privacy and security**: data minimization, labels and DLP (`data-security-for-ai`), identity and least privilege (`agent-identity-and-access`), prompt manipulation (direct and indirect injection through documents, email and web content) and its mitigations (Prompt Shields for Foundry models, excluding external email from Copilot grounding, tool allowlists, human approval for consequential actions), data residency and cross-geography data movement settings, access controls on grounding and tuning data.
   - **Inclusiveness**: languages, accessibility of the channel, users with low digital confidence.
   - **Transparency**: users know they are talking to AI, know its limits, can see sources; a short transparency note for the agent.
   - **Accountability**: owner and sponsor, human oversight points, how users report problems, how incidents are handled.
4. **Autonomy and human oversight.** For autonomous agents, list every action that changes data or sends communications, and decide which need human approval. Record the decision and who made it.
5. **Evidence.** Evaluation results (Copilot Studio evaluations, Foundry evaluations), red team or adversarial tests, pilot feedback. No evidence means the review cannot pass; record what is needed.
6. **Decision.** Approve, approve with conditions (each with owner and date), or reject. Written by the named approver, not by you. Link the record in the registry request and the decision log.
7. **Re-review triggers.** Model change, new knowledge source, new tool or action, new audience, an incident.

## Rules

- Quote principles from Microsoft's published wording only in paraphrase; link the source.
- Do not invent regulatory obligations. If the customer names the EU AI Act or another law, record which obligations their counsel confirmed.
- If a harm has no mitigation, say so plainly and keep it in the record.

## Output

The completed review record, a list of conditions and owners, and the re-review triggers. Offer `architecture-decision-record` for any trade-off accepted as residual risk.
