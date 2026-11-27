---
name: process-design
description: "Design hire to retire processes on Dynamics 365 Human Resources using Microsoft's business process guidance: develop people strategy (organization, jobs, positions), recruit and onboard (recruiting requests, Recruiting add-on, careers site, preboarding and onboarding agent previews), leave and absence (types, plans, accruals, workflows, Teams leave app), compensation and benefits (fixed and variable plans, eligibility, enrollment, ready to pay), performance and growth (goals, reviews, skills, courses), time and attendance hand-offs, and offboarding. Produces a process map with owners, the product feature for each step, the Feature management keys and parameters to decide, workflows, and the configuration decisions that block the build. WHEN: design HR processes, hire to retire, onboarding process in Dynamics 365, leave plan design, accrual design, benefits enrollment process, compensation cycle, performance review process, position management, offboarding checklist, HR workflow design, configuration workbook."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hire to retire process design

Design each process as it will run in Dynamics 365 Human Resources: who acts, in which workspace or channel, with which workflow, and what data it produces downstream. Use Microsoft's hire to retire business process areas as the backbone ([hire to retire areas](https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-areas)) so the design speaks the same language as Microsoft's implementation guidance.

## Inputs

Read sections B1 to B6, C1 and D1 of `<customer>-hr-assessment.md`. If a process has no recorded requirement, ask about it or leave it out of scope. Never design a country's statutory rule (leave entitlement, benefit, notice period) from memory: it is a constraint with a source, or an open item for the customer's HR or legal owner.

## Process areas and what to decide

| Area | Product features | Decisions that block configuration |
|---|---|---|
| **Develop people strategy** | Legal entities, departments, jobs, positions, reporting hierarchy, financial dimensions | Position management or person only; which hierarchy drives workflow routing; dimension values owned by Finance (shared decision). Jobs act as templates for positions; a position holds one active worker at a time while a worker can hold several positions (practitioner guidance from Nour Othman, credited). |
| **Recruit and onboard** | Recruiting requests from Manager self service; HR recruitment or the HR Recruiting app (Recruiting add-on) with a careers site on Power Pages, agency management and Integration for LinkedIn; onboarding checklists; preboarding (preview); Onboarding agent (preview) in Teams | Recruiting in Human Resources or an external applicant tracking system; who approves requests and offers; what the new hire must complete before day one; whether preview features are acceptable for a pilot only. |
| **Leave and absence** | Leave types, plans (accrual frequency, grants, tiers by service, carry forward, minimum balances), enrollment, accrual runs, buy and sell leave, leave of absence, leave request workflow, absence manager role, Teams app for leave, Employee self service leave summary (Copilot) | Leave unit per type (hours or days, one unit per request); whether weekends and holidays count; who approves; which leave types hide balances (**Hide leave balance**, which also zeroes balances in the `EssLeaveBalanceEntity` entity for integrations); whether leave syncs to Project Operations time entry. Note: the **Multiple leave types** feature cannot be turned off once enabled. |
| **Compensation and benefits** | Fixed and variable compensation plans, eligibility rules, compensation processing; benefits management (plans, eligibility, enrollment through Employee self service); **Ready to pay** validation | Plan types and grids; eligibility rules; approval chain; benefit enrollment periods and life events; which payroll provider consumes the result and when. Employees need an active position assignment for compensation and benefits enrollment. |
| **Performance and growth** | Goals, performance journals and reviews, skills and competencies, certificates, courses and learning | Review cycle and who sees ratings; whether skills feed Field Service or Project Operations scheduling (dual-write); learning in Human Resources or an LMS. |
| **Time and attendance** | Leave feeds; time capture in Project Operations, Supply Chain Management or Commerce depending on the workforce | Which system records time, and how approved leave reaches it. |
| **Offboarding** | Worker termination, offboarding checklists, workflows | What must happen on the last day (access, equipment, final pay); retention of former employee data (`security-and-privacy`). |

Check each feature's current status before designing on it. Recruiting, preboarding and agents change often; use `../../references/product-facts.md` and Microsoft Learn, and mark preview features as preview.

## Method

1. **Map the current process** step by step with the customer's owners. Mark steps that exist only because of the old tool.
2. **Draw the target process** per area with swimlanes (employee, manager, HR, payroll provider, Finance, IT). For each step name the workspace or channel (**Employee self service**, **Manager self service**, Teams, a workflow work item, an agent) and the data produced.
3. **Define workflows:** trigger, approvers (by position hierarchy, role or named participant), delegation, escalation, and what happens on rejection.
4. **List configuration decisions** in `assets/configuration-workbook.md`: parameters, Feature management keys to enable, number sequences, leave and absence types and plans, compensation and benefit plans, checklists, security roles per step. Each row has an owner and a status.
5. **Mark integration points** (payroll, Finance, identity, Project Operations, Teams) and hand them to `payroll-and-integrations`.
6. **Mark privacy points**: every step that captures or shows sensitive data (leave reasons, health, bank, identification, compensation) goes to `security-and-privacy`.
7. **Plan the test:** for each process, an end to end scenario with expected results (for example "a semimonthly plan enrolled mid period accrues only from the enrollment date").

## Output

Write `<customer>-hr-process-design.md` or a heading in the assessment:

1. Process map per area (text swimlanes or Mermaid if the user wants diagrams).
2. Step table: step, actor, channel, feature, data produced, Learn source.
3. Workflows.
4. Configuration workbook (from the asset).
5. Integration and privacy points.
6. Open items and assumptions, especially country rules awaiting a source.

Offer `architecture-decision-record` for recruiting in or out of Human Resources, position management, and any use of a preview feature.
