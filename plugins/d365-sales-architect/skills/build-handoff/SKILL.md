---
name: build-handoff
description: "Turn an agreed Dynamics 365 Sales design into build briefs: which Microsoft official plugin builds each part (dataverse for tables, business units, teams and roles; model-apps for custom model-driven apps and generative pages; power-automate for approval and integration flows; copilot-studio or mcs-assistant for custom agents; the Sales MCP server for agent tools) and a configuration checklist for what only the Sales Hub app and the Power Platform admin center can set (forecasts, sequences, conversation intelligence, Copilot, the Sales Qualification Agent, server-side synchronization, the LinkedIn solution). Gives the build order and acceptance checks. Does not build anything itself. Points to hypervelocity-engineer for the delivery workflow when the build is in code. WHEN: hand off to build, start configuring Dynamics 365 Sales, implementation plan for Sales, which Microsoft plugin builds this, build order, configuration checklist, create build briefs, what do I run next."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand build work to Microsoft's official plugins

This plugin decides; Microsoft's plugins and the product's own settings build. The map of decisions to plugins and install commands is in `../../references/official-plugin-map.md`. Tested versions are in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no.

1. Licenses per persona are decided and the estimate is accepted, or the gap is recorded (`solution-fit`, `licensing-estimate`).
2. The Sales environment exists or is planned, with region, solution and publisher prefix decided (hand environment and ALM design to `power-platform-architect` if it is not).
3. The data model, processes and security design are agreed (`data-model-and-process`).
4. Integrations have a system of record and an owner (`integration-patterns`).
5. AI choices have a reviewer, a credit owner and data policies that allow the needed connectors (`copilot-and-agents`).
6. Load-bearing decisions are Accepted, not Proposed.

## Build order

1. **Environment and licenses:** environment with Dynamics 365 Sales installed (the app that matches the license: Sales Hub or Sales Professional), licenses assigned in the Microsoft 365 admin center, Copilot Credit capacity allocated to the environment. Admin task; checklist.
2. **Security foundation:** business units, matrix setting and database settings, teams (including Microsoft Entra group teams), copied security roles, hierarchy security, column security (`dataverse`: `/dv-connect`, `/dv-security`).
3. **Data model:** custom columns and tables in your solution, products, units, price lists, currencies (`dataverse`: `/dv-metadata`, `/dv-solution`; product catalog data is a configuration or migration task).
4. **Processes:** business process flows, then flows for approvals and hand-offs (`power-automate`), then assignment rules, segments and sequences (configuration checklist in Sales Hub **App Settings**).
5. **Apps:** Sales Hub customization (forms, views, site map) and any custom model-driven apps or generative pages (`model-apps`: `/app-builder`, `/genpage`).
6. **Microsoft 365 integration:** server-side synchronization and mailbox approval, Dynamics 365 App for Outlook, Teams dialer, conversation intelligence (configuration checklist).
7. **ERP and marketing integration:** Business Central integration or dual-write maps, Customer Insights Journeys qualification and consent flows, Customer Card add-in, LinkedIn solution (configuration checklists plus `power-automate` flows).
8. **Forecasting:** forecast configurations, then premium forecasting if licensed and data is ready (configuration checklist).
9. **Copilot and agents:** Copilot in Dynamics 365 Sales or the Sales agent, then the Sales Qualification Agent in research only mode for a pilot group, then custom agents (`copilot-studio` for standard harness agents, `mcs-assistant` for declarative agents that extend the Sales agent, the Sales MCP server for tools).
10. **Reporting:** hand to `fabric-powerbi-architect`.

## Builds in code

When a component is built in code (Dataverse plug-ins, PCF controls, Power Apps code apps, Azure Functions for integrations), Microsoft's plugins still build it (`dataverse`, `pcf`, `code-apps-preview`), and `hypervelocity-engineer` runs the delivery workflow around it: `power-platform-code-handoff` turns each brief into agent ready issues and a Research, Plan, Implement, Review task with human gates and quality gates. Give it the same brief.

## Other specialists

- Copilot Studio or Microsoft 365 Copilot agents beyond the prebuilt sales agents (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry that use this product's data or MCP server: `foundry-agents-architect`.
- Agent governance, agent identity, Purview data security and responsible AI review: `ai-governance-architect`.

## What each brief contains

One brief per component, in the architecture file or as `build/<component>.md`:

- **Goal:** one sentence with the requirement ID.
- **Who builds it:** the official skill to run (with install command if missing), or **Configuration checklist (manual)** when no plugin covers it.
- **Target:** environment placeholder (`https://contoso.crm.dynamics.com` or `<devEnvUrl>`), solution, publisher prefix.
- **Scope:** tables and columns, stages, roles, flows, forecast settings, agent mode, exactly as decided.
- **Constraints:** license tier features, restricted tables, data policies, consent, region limits.
- **Steps** (for configuration checklists): the Sales Hub or admin center path for each step, quoting Microsoft UI labels verbatim, and the Learn page.
- **Acceptance checks:** for example "inside sales users see only their business unit's leads", "a quote over the discount threshold waits for approval", "a tracked Outlook email appears on the opportunity timeline within 15 minutes", "the agent drafts but does not send email in the pilot".
- **Out of scope.**

## Rules

- Do not reimplement what an official plugin does. If none covers a need, say so and write a manual checklist; never improvise unsupported methods such as writing to Sales configuration tables directly.
- Build and test in a development or sandbox environment first; promote with managed solutions.
- Turn on agents for a pilot group before everyone, and only after data policies, consent handling and credit allocation are in place.
- After each component is built, record what was built and any deviation; raise an ADR if a deviation changes a decision.
