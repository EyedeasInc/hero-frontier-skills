---
name: solution-fit
description: "Decide whether Dynamics 365 Human Resources fits, and in what shape: Human Resources in its own finance and operations environment, Human Resources sharing the Finance environment, the Human Resources module inside Finance, a custom Power Apps build on Dataverse, or Human Resources plus Power Platform extensions over virtual tables. Maps each requirement to a standard capability (core HR, leave and absence, benefits, compensation, performance, learning, self service, recruiting add-on, Teams leave app, onboarding agent) or to a gap, flags preview features and retired paths, and states what the customer gives up with each option. WHEN: is Dynamics 365 Human Resources right for us, Human Resources vs custom Power Apps, should we build HR in Power Apps, Human Resources module in Finance or separate app, fit gap for HR, HR solution options, do we need an HR system, replace our HR spreadsheets, Workday or SAP alternative on Microsoft."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Solution fit for Human Resources

Recommend the shape that serves the customer's requirements with the least custom code and the clearest support path, and say plainly what each option costs them in licensing, effort and risk. Every capability you claim must exist in Microsoft Learn today (`../../references/product-facts.md`). Preview features are labelled preview and never carry a go-live requirement on their own.

## Inputs

1. Read `<customer>-hr-assessment.md` if it exists. Treat only decisions and constraints as firm; carry assumptions as assumptions.
2. If there is no assessment, ask at most five questions that change the answer: headcount and countries; existing finance and operations apps; payroll provider; which HR processes are in scope; who builds and supports. Record what you assume.

## The options

| Option | When it fits | What the customer gives up or takes on |
|---|---|---|
| **A. Dynamics 365 Human Resources, own environment** | Mid to large organizations that want standard hire to retire processes, with or without other Dynamics 365 apps; HR wants its own update and release rhythm. | Integration with Finance (workers, dimensions, payroll journals) stays a project; separate ALM. Licensed per user. |
| **B. Human Resources sharing the Finance environment** | Finance or Supply Chain is live or planned on finance and operations; one database for workers, positions and dimensions matters. | Shared ALM, update cadence and downtime with Finance; merging an existing separate environment later is manual (DMF). A shared decision with the Finance and Operations architect. Human Resources is still licensed as its own app. |
| **C. Human Resources module in Finance only** | Finance customers whose HR needs are light (workers, positions, basic leave) and whose users' roles stay within what their licenses cover. | Many Human Resources capabilities sit behind Feature management and roles that carry Human Resources license requirements. Check the license impact of every role before relying on this. |
| **D. Custom Power Apps on Dataverse** | Very small or narrow scope (one process, such as onboarding requests or a skills register), no payroll integration, no regulated HR records, a maker team to support it. | Every HR rule (accruals, eligibility, effective dating, position history, audit) is yours to build and maintain. Privacy controls, data subject requests and retention are your design. Hand to `power-platform-architect`. |
| **E. Human Resources plus Power Platform extensions** | Option A or B, with a gap that a model-driven or canvas app, a flow, a Power Pages site or an agent can fill over virtual tables. | Extension ALM in Dataverse solutions; premium licensing for the extension users; virtual table performance and security to design. |

A third party HR suite (Workday, SAP SuccessFactors and others) is a legitimate option when the customer already owns one. Microsoft's Employee Self-Service agent ships prebuilt integrations for Workday, SAP SuccessFactors and ServiceNow, not for Dynamics 365 Human Resources, so do not present Microsoft 365 agent integration as a reason to pick Human Resources.

## Method

1. **Map requirements to capabilities.** For each requirement in the assessment, write the standard capability that meets it, with its Learn link, or "gap". Typical standard capabilities: organization, jobs and positions; workers and employment history; leave and absence (plans, accruals, buy and sell, leave of absence); benefits management; fixed and variable compensation; goals, reviews, skills, courses; Employee self service and Manager self service; HR recruitment and the Recruiting add-on with a careers site; the Teams app for leave; payroll integration API; Dataverse virtual tables.
2. **Flag the status of each capability:** generally available, preview (for example the Onboarding agent and preboarding), or retired or deprecated (standalone infrastructure, standalone Dataverse integration, US payroll tax updates, the old Dayforce V1 integration, LinkedIn Talent Hub). A requirement met only by a preview feature is a risk, not a fit.
3. **Size the gaps.** For each gap: configure (workflow, Feature management, parameters), extend in the product (X++ through `erp-xpp`), extend on Power Platform over virtual tables, buy an ISV, or change the process. Prefer changing the process when the gap exists only because of the old tool.
4. **Check the hard constraints:**
   - **Payroll.** Do not assume Human Resources calculates pay. The US payroll feature no longer receives tax updates, and Microsoft points customers to third party payroll providers through the payroll integration API. Confirm any country payroll localization on Learn before relying on it. Name the payroll provider and the integration route (`payroll-and-integrations`).
   - **Licensing.** Full Human Resources licenses for HR roles, self service for employees and managers, attach licenses for users who already hold a qualifying base license (`licensing-estimate`).
   - **Environment.** Option A versus B is a shared decision with Finance; record it as a load-bearing decision.
   - **Privacy.** Who sees what, and whether any HR data leaves Human Resources (Dataverse, Teams, agents) (`security-and-privacy`).
   - **Country rules.** Statutory leave, benefits and retention per country are customer constraints with sources, never assumed.
5. **Compare the shortlisted options** in a table: requirements met, gaps and how they close, licenses, effort, support model, risks, exit cost.

## Output

Write into the assessment (new heading "Solution fit") or `<customer>-hr-solution-fit.md`:

1. **Recommendation** in three to six sentences, in HR language.
2. **Fit gap table:** requirement ID, capability or gap, status (GA, preview, retired), how the gap closes, Learn source.
3. **Options compared** (two or three real options, including the one you reject).
4. **Checks:** payroll, licensing, environment, privacy, country rules, each with its result.
5. **Assumptions and open items** carried or added.
6. **Next steps:** `licensing-estimate`, `process-design`, and an ADR for the product shape and the environment topology.

## Rules

- Never call a custom Power Apps build "cheaper" without counting the Power Apps licenses, the build, and the cost of owning accruals, eligibility, effective dating and privacy for years.
- Never recommend the standalone Human Resources infrastructure or describe it as an option. It is retired.
- If the customer has decided against your recommendation, record it accurately with an Architect's note.
