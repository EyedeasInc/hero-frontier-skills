---
name: build-handoff
description: "Turn an agreed Dynamics 365 Human Resources design into build briefs: configuration briefs for the implementation team (Feature management, parameters, organization, leave, compensation, benefits, workflows, security roles), extension briefs for Microsoft's official plugins (dataverse for virtual tables, security and X++ through erp-xpp, model-apps, canvas-apps, power-automate, power-pages, copilot-studio) and the Dynamics 365 ERP MCP server, and a shared decision brief for the Finance and Operations architect covering environment topology, LCS project, legal entities, financial dimensions, payroll journals, One Version cadence and X++ ALM. Sets the build order and acceptance checks. Does not build anything itself. Points to hypervelocity-engineer for the delivery workflow when the build is in code. WHEN: hand off the HR design, HR build plan, which plugin builds the HR extension, implementation order for Human Resources, configuration brief, hand off to the Finance and Operations architect, shared infrastructure decisions with Finance, what do I run next."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand the Human Resources design to the builders

This plugin decides. Configuration is done in the product by the implementation team; extensions are built with Microsoft's official plugins; shared finance and operations decisions go to the Finance and Operations architect. The map is in `../../references/official-plugin-map.md`; tested versions are in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no.

1. Solution fit is decided and recorded (`solution-fit`, ADR).
2. Licensing is estimated, quotes requested, and the customer accepted it or the gap is recorded (`licensing-estimate`).
3. Processes and the configuration workbook have owners (`process-design`).
4. Integrations have a system of record, pattern, identity and owner (`payroll-and-integrations`).
5. The access matrix and boundary review are agreed with the data protection officer (`security-and-privacy`).
6. Load-bearing decisions are Accepted, not Proposed, including the environment topology agreed with Finance.

## Shared decision brief for the Finance and Operations architect

Human Resources shares the finance and operations infrastructure, so some decisions belong to both architects. Write `build/shared-fo-decisions.md` with, for each item, the HR requirement, the proposed decision, the owner on each side and the date:

- Environment topology: Human Resources in its own environment or in the Finance environment; tenant and region; sandboxes and their refresh policy (copying production copies personal data; mask or limit it).
- LCS project and go-live readiness, One Version update cadence and test windows.
- Legal entities, number sequences and financial dimensions used by positions and payroll.
- How payroll results post to the general ledger, and from which provider file or API.
- Batch job schedule and priorities across HR and Finance jobs.
- X++ extension models and ALM (if any), using `erp-xpp`.
- The Dataverse environment linked to finance and operations (one per environment) and who administers it.
- Security role ownership where HR and Finance roles meet (for example payroll accountants).

If the `d365-finance-operations-architect` plugin from this marketplace is installed, hand this brief to it. Otherwise give it to the customer's Finance and Operations architect and record the decisions as open items with that owner.

## Build order

1. **Environments and links:** finance and operations environments per the shared brief; Power Platform integration and the linked Dataverse environment; confirm the link with `dataverse` `/dv-connect`.
2. **Security first:** roles, duties, separation of duties, private location security, user log, as designed in `security-and-privacy`.
3. **Core configuration:** organization, jobs and positions; parameters and Feature management keys from the workbook.
4. **Process configuration:** leave and absence, compensation, benefits, performance, checklists, workflows.
5. **Integrations:** payroll integration API setup steps, provider connectors, Finance postings, identity provisioning (`payroll-and-integrations`).
6. **Extensions:** virtual tables and Dataverse security (`dataverse`), apps (`model-apps`, `canvas-apps`), flows (`power-automate`), careers site and other sites (`power-pages`, then its `/security-review`), agents (`copilot-studio`; ERP MCP server with the **System agent** role plus least privilege roles), X++ only where Power Platform cannot meet the need (`erp-xpp`).
7. **Data migration** with synthetic or masked data in sandboxes first.
8. **Reporting:** hand to `fabric-powerbi-architect`.

## Builds in code

When a component is built in code (X++ extension models with `erp-xpp`, Dataverse plug-ins, PCF controls, payroll integration code on Azure), Microsoft's plugins still build it, and `hypervelocity-engineer` runs the delivery workflow around it: repository context, a Research, Plan, Implement, Review task with human gates and quality gates (`power-platform-code-handoff` for the Dataverse pieces). Give it the same brief.

## Other specialists

- Copilot Studio or Microsoft 365 Copilot agents beyond Copilot in Human Resources (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry that use this product's data or MCP server: `foundry-agents-architect`.
- Agent governance, agent identity, Purview data security and responsible AI review: `ai-governance-architect`.

## What each brief contains

One brief per component in `build/<component>.md`:

- **Goal:** one sentence with the requirement ID.
- **Who builds:** implementation team (configuration) or the official skill to run, with the install command if missing.
- **Target:** environment placeholders (`https://contoso.operations.dynamics.com`, `https://contoso.crm.dynamics.com`, `<envUrl>`), legal entity, solution and publisher prefix for Dataverse work.
- **Scope:** exactly as decided (entities and fields, leave plans, workflows, screens, flow triggers, agent tools).
- **Constraints:** licensing per persona, security roles, data classification, preview status.
- **Acceptance checks:** observable results, for example "an employee sees only their own leave balances", "a hidden leave type shows a dash and returns zero through `EssLeaveBalanceEntity`", "the payroll provider receives only employees marked Ready to pay", "the agent identity cannot open compensation forms".
- **Out of scope.**

## Rules

- Do not reimplement what an official plugin does, and do not script what Microsoft documents as a product setting.
- No real employee data in briefs or test data; synthetic data in sandboxes.
- After each component is built, record deviations in the design and raise an ADR if a decision changed.
