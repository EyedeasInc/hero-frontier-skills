---
name: build-handoff
description: "Turn an agreed Dynamics 365 Project Operations design into a build plan: deployment through the guided installation flow and the Power Platform admin center, dual-write setup and initial sync for integrated deployments, configuration in Project Operations (parameters, organizational units, roles, pricing dimensions, price lists, transaction categories, approval settings, resource management mode, booking statuses) and in Finance (project categories, cost and revenue profiles, posting), custom pricing dimensions and extensions with Microsoft's official plugins (dataverse, model-apps, power-automate, copilot-studio), agents setup, reference data and open project migration, the order to do it in, and what each brief contains. Does not build anything itself. Points to hypervelocity-engineer for the delivery workflow when the build is in code. WHEN: hand off to build, Project Operations configuration workbook, implementation order, build plan for Project Operations, which Microsoft plugin builds this, what do I run next, Project Operations build briefs."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Project Operations build handoff

This plugin decides; the product and Microsoft's plugins build. The map of decisions to tools is in `../../references/official-plugin-map.md`; tested versions are in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no.

1. Deployment type and system of record are Accepted (`deployment-fit`).
2. Contract mapping, pricing matrix, approvals and invoicing flow are agreed with finance (`quote-to-cash-design`).
3. Resource management mode and matching data owners are decided (`resource-management`).
4. Licensing is estimated and accepted, and every needs quote line has an owner (`licensing-estimate`).
5. Environments (and dual-write pairs for integrated deployments), solution and publisher prefix exist or are decided (hand to `power-platform-architect` if not).
6. Production-ready previews in scope have a named risk owner.

## Build order

1. **Provision** through Microsoft's guided installation flow; Core installs on Dataverse; integrated deployments pair a finance and operations environment and a Dataverse environment in the Power Platform admin center. For Core in an environment with dual-write solutions, remove the Project Operations dual-write solutions and set **Solution Upgrade Behavior** first.
2. **Dual-write** (integrated): enable legal entities, run initial sync of reference maps in the documented order, then verify with `dataverse` `/dv-connect`.
3. **Foundation configuration:** **Parameters** (scheduling mode, resource management mode, amount based pricing dimensions), organizational units, roles, calendars and work hour templates, transaction categories (and project categories per legal entity in Finance).
4. **Pricing:** cost and sales price lists per currency, role prices and markups, category prices, date effectivity without overlaps; custom pricing dimensions in Microsoft's documented order with `dataverse` (`/dv-metadata`) for fields and entities.
5. **Finance setup** (integrated): project cost and revenue profiles, posting, billing type defaults, expense and procurement integration accounts, revenue recognition.
6. **Resources:** bookable resources with roles, organizational units, skills and proficiency, calendars; generic resource conventions.
7. **Approvals and capture:** approver flags, Team Member app access, Time Entry Mobile App if used.
8. **Agents:** Time Entry Agent (version 4.140.0.239 or later, flows, feature flag, publish in Copilot Studio), Approvals Agent (policy documents per entry type), Expense Agent (integrated only, shared mailbox and environment variables); link Copilot Credit billing.
9. **Extensions:** model-driven changes (`model-apps`), flows (`power-automate`), WBS automation through Project schedule APIs from a Project licensed user, custom agents (`copilot-studio`).
10. **Data migration:** customers, rates, open projects and contracts, open actuals, in the order the dependencies require.
11. **Reporting:** hand to `fabric-powerbi-architect`.
12. **Pipelines and gates** per the ALM decision.

## Builds in code

When a component is built in code (Dataverse plug-ins, PCF controls, Power Apps code apps, Azure Functions for integrations), Microsoft's plugins still build it (`dataverse`, `pcf`, `code-apps-preview`), and `hypervelocity-engineer` runs the delivery workflow around it: `power-platform-code-handoff` turns each brief into agent ready issues and a Research, Plan, Implement, Review task with human gates and quality gates. Give it the same brief.

## Other specialists

- Copilot Studio or Microsoft 365 Copilot agents beyond the prebuilt Project Operations agents (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry that use this product's data or MCP server: `foundry-agents-architect`.
- Agent governance, agent identity, Purview data security and responsible AI review: `ai-governance-architect`.

## What each brief contains

- **Goal** with the requirement ID.
- **Where it is built:** product area (for example **Settings** > **Parameters** > **Amount-based pricing dimensions**) or official skill, with install command.
- **Target:** environment placeholders (`https://contoso.crm.dynamics.com`, `https://contoso.operations.dynamics.com` or `<envUrl>`), solution, publisher prefix.
- **Scope:** records and values exactly as decided.
- **Constraints:** licensing, irreversible steps, previews, limits (3,000 tasks per project, no overlapping price lists).
- **Acceptance checks:** for example "a time entry by a Senior Consultant in the North unit on a time and material line prices at the agreed rate and cost"; "a confirmed proforma invoice reaches Finance as an invoice proposal".
- **Out of scope.**

## Rules

- Do not reimplement what Project Operations or an official plugin does. If neither covers a need, record an open item.
- Never run irreversible steps (modern architecture opt in, removing company pricing dimensions) outside a tested sandbox plan.
- After each step, record deviations and raise an ADR if a decision changed.
