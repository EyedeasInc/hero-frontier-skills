---
name: adoption-plan
description: "Plan adoption and change management for Microsoft 365 Copilot and the agents built for it, using Microsoft's published adoption guidance: readiness (data, oversharing, licenses, Copilot Chat for everyone else), sponsor and AI council, scenario selection from the Scenario Library, pilot and champions, enablement and prompt library, launch, agent rollout through the Agent Store and admin approval, measurement with Copilot Analytics and Copilot Studio analytics, feedback loops, and a 30, 60, 90 day plan tied to business outcomes. WHEN: Copilot adoption plan, change management for Copilot, rollout plan for an agent, champions program, Copilot training plan, prompt library, measure Copilot adoption, Copilot ROI, why is nobody using our agent, pilot plan for Microsoft 365 Copilot."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Adoption plan

Licenses and agents do nothing until people change how they work. This skill writes an adoption plan that starts from business outcomes, follows Microsoft's published adoption guidance, and measures results instead of activity.

Microsoft's sources: the [Copilot adoption guide for IT admins](https://learn.microsoft.com/copilot/adopt/enablement-resources), [Microsoft Adoption](https://adoption.microsoft.com/copilot) (Success Kit, Launch Day kit, Interactive Scenario Library, user engagement tools and templates), and [measurement and reporting](https://learn.microsoft.com/copilot/implement/copilot-controls-measurement-reporting). Community depth from the Microsoft 365 Maturity Model's Copilot scenario by Pia Langenkrans and the core team (MIT, see `../../references/community-credits.md`).

Copy `assets/adoption-plan-template.md` to `<customer>-adoption-plan.md` and fill it.

## Steps

1. **Outcomes first.** From assessment A1 and E3, write two or three business outcomes with a baseline and a target (for example, hours to answer an HR case, days to close a month, first-contact resolution). The maturity model's strongest warning: measuring licenses assigned or prompts sent tells you nothing about value.
2. **Readiness.**
   - Data: Microsoft recommends the Copilot Optimization Assessment and a secure, governed data foundation before deployment; oversharing remediation with SharePoint Advanced Management and Microsoft Purview. Record findings and hand the governance depth to an AI governance architect.
   - Licenses: who gets Microsoft 365 Copilot, who stays on Copilot Chat, whether usage-based billing is enabled for grounded agents (off by default for Basic users).
   - Admin settings: agent availability, who may build and share agents, org catalog approval.
3. **Sponsor and AI council.** An executive sponsor and a council with IT, the business, change management and risk. Name them.
4. **Scenarios.** Pick five to ten scenarios per persona from the Interactive Scenario Library or the assessment use cases, each mapped to an outcome. Prefer scenarios where Copilot as is, Researcher, Analyst or a prebuilt agent already works; they are the fastest wins.
5. **Pilot and champions.**
   - Start with a pilot group that represents real work; Microsoft's training suggests 20 to 50 users for an agent pilot.
   - Champions need structure and protected time, or they burn out (maturity model). Plan a champions community with a lead, a cadence and a recognition model.
   - The maturity model warns that a pilot that feels successful can plateau into ad hoc use; plan the step from pilot to process change before the pilot starts.
6. **Enablement.** Role-based training, prompting skills (Copilot Prompt Gallery, Copilot Trainer Kit), a prompt library owned by the business with review dates, and manager accountability for adoption in their teams.
7. **Agent rollout.** For each agent: owner, audience, Agent Store availability or direct deployment, approval in the Microsoft 365 admin center, announcement, how users report wrong answers, and who fixes them.
8. **Launch.** Use the Launch Day kit; time it with the first scenarios being ready, not with license assignment.
9. **Measure.**
   - Copilot Analytics: Copilot Dashboard (adoption by app and feature, licensed and unlicensed views), Microsoft 365 admin center readiness and usage reports, Advanced Reporting in Viva Insights, business outcome reports with uploaded business data.
   - Agents: Copilot Studio **Analytics** and **Monitor** pages (sessions, satisfaction, credit consumption), the Copilot Credits report in the Microsoft 365 admin center.
   - Report outcome measures monthly against the baseline; usage is a leading indicator only.
10. **Feedback and iteration.** A backlog of unanswered questions, low ratings and requests, triaged monthly with content owners and agent owners. Feed it into `agent-alm` releases.
11. **30, 60, 90 day plan** with owners and dates.

## Output

The filled template: outcomes and baselines, readiness findings, sponsor and council, scenarios per persona, pilot and champions plan, enablement plan, agent rollout table, launch plan, measurement plan, feedback loop, and the 30, 60, 90 day plan. List open items (owner and date) for anything unknown.

## Rules

- Never claim an adoption or ROI figure the customer did not measure.
- FastTrack helps with readiness and Copilot Analytics setup but does not create the adoption strategy or deliver end-user training; do not plan as if it will.
- Keep Microsoft UI labels verbatim. Mark preview reports as preview.
