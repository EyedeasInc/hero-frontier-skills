---
name: build-handoff
description: "Turn an agreed Dynamics 365 Field Service design into a build plan: what is configured in the Field Service app and Power Platform admin center (work order types, incident types, service tasks, characteristics, territories, booking statuses, price lists, agreements, offline profile, Resource Scheduling Optimization goals and scopes), what Microsoft's official plugins build (dataverse, model-apps, canvas-apps, mobile-app, power-automate, copilot-studio), the order to do it in, what each brief contains, reference data to migrate, and the install commands. Does not build anything itself. Points to hypervelocity-engineer for the delivery workflow when the build is in code. WHEN: hand off to build, Field Service configuration workbook, build plan for Field Service, implementation order, which Microsoft plugin builds this, what do I run next, Field Service build briefs."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Field Service build handoff

This plugin decides; the product and Microsoft's plugins build. The map of decisions to tools, with install commands, is in `../../references/official-plugin-map.md`; tested versions are in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no.

1. Capabilities are chosen and each traces to a requirement (`solution-fit`).
2. Licensing is estimated and accepted, or the gap is recorded (`licensing-estimate`); every needs quote line has an owner.
3. The mobile experience, offline profile and conflict rule are decided (`mobile-offline-strategy`).
4. The system of record and integration pattern are decided, and nothing depends on the legacy finance and operations integration (`integration-patterns`).
5. Environments, solution and publisher prefix exist or are decided (hand to `power-platform-architect` if not).
6. Load-bearing decisions are Accepted, and preview features have a named risk owner.

## Build order

1. **Environment and apps:** install Field Service (and Project Operations or the integration package if chosen) in the development environment; enable Copilot settings the design uses.
2. **Data model extensions:** custom tables, columns, security roles and the solution (`dataverse`: `/dv-connect`, `/dv-metadata`, `/dv-security`, `/dv-solution`).
3. **Reference configuration** in the Field Service **Settings** area: work order types, priorities, substatuses, incident types with service tasks, products and services, characteristics and rating models, territories, booking statuses (mapped to Resource Scheduling Optimization methods if used), price lists and Field Service price list items, warehouses, agreements. Treat this as data to migrate between environments; list each set with its owner.
4. **Resources:** bookable resources with work hours, start and end locations, territories, characteristics, warehouses (frontline worker setup or a data load).
5. **Scheduling:** schedule board tabs; Resource Scheduling Optimization scopes, goals and schedules, starting with few constraints; or Scheduling Operations Agent roles, goals, scopes and plans, with the billing model linked.
6. **Mobile:** offline profile changes, sync intervals, conflict setting, new experience per role, Intune policies; custom controls with `pcf`.
7. **Extensions:** model-driven changes (`model-apps`), companion apps (`canvas-apps`), flows (`power-automate`), agents (`copilot-studio`).
8. **Integrations** in the order the pattern requires (for dual-write: initial sync of reference data before transactions).
9. **Reporting:** hand to `fabric-powerbi-architect`; do not rebuild the deprecated Field Service reports.
10. **Pipelines and gates** per the ALM decision.

## Builds in code

When a component is built in code (Dataverse plug-ins, PCF controls for the mobile app, Power Apps code apps, Azure Functions for IoT or ERP integration), Microsoft's plugins still build it (`dataverse`, `pcf`, `code-apps-preview`), and `hypervelocity-engineer` runs the delivery workflow around it: `power-platform-code-handoff` turns each brief into agent ready issues and a Research, Plan, Implement, Review task with human gates and quality gates. Give it the same brief.

## Other specialists

- Copilot Studio or Microsoft 365 Copilot agents beyond Copilot in Field Service (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry that use this product's data or MCP server: `foundry-agents-architect`.
- Agent governance, agent identity, Purview data security and responsible AI review: `ai-governance-architect`.

## What each brief contains

- **Goal** with the requirement ID.
- **Where it is built:** the product area (for example **Settings** > **Incident Types**) or the official skill, with install command.
- **Target:** environment placeholder (`https://contoso.crm.dynamics.com` or `<devEnvUrl>`), solution, publisher prefix.
- **Scope:** records, tables and columns, profile tables and filters, flows, agent topics, exactly as decided.
- **Constraints:** licensing, security roles, offline limits, preview status.
- **Acceptance checks:** for example "a technician offline for four hours can complete a booking, use parts and capture a signature, and the work order shows Completed after sync"; "Resource Scheduling Optimization schedules tomorrow's jobs for the North territory overnight with no booking outside working hours".
- **Out of scope.**

## Rules

- Do not reimplement what Field Service or an official plugin does. If neither covers a need, record an open item instead of improvising.
- Keep the default offline profile and add to it; do not copy it unless the ADR says so.
- After each build step, record deviations in the architecture file and raise an ADR if a decision changed.
