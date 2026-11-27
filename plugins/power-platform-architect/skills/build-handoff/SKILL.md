---
name: build-handoff
description: "Turn an agreed Power Platform architecture into build briefs for Microsoft's official plugins: which plugin and skill builds each component (dataverse, model-apps, canvas-apps, code-apps-preview, mobile-app, power-automate, power-pages, copilot-studio, mcs-assistant, pcf, mcp-apps, process-intelligence), hypervelocity-engineer for the delivery workflow when a component is built in code, the order to build in, what each brief must contain, and the install commands. Does not build anything itself. WHEN: hand off to build, which Microsoft plugin should build this, start building the design, build plan, implementation order, create build briefs, what do I run next, install the Power Platform plugins."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand build work to Microsoft's official plugins

This plugin decides; Microsoft's plugins build. The map of decisions to official plugins and skills, with install commands, is in `../../references/official-plugin-map.md`. Tested versions are in `../../upstream.json`.

## Before handing off

Check that the design is ready. If any answer is no, stop and say what is missing.

1. Components are chosen and each traces to a requirement (`select-components`).
2. Licensing is estimated and the customer accepted it, or the gap is recorded (`estimate-licensing`).
3. The target development environment, solution and publisher prefix exist or are decided (`environment-strategy`, `alm-strategy`).
4. Connectors needed are allowed by the data policy of that environment (`governance-dlp`).
5. Load-bearing decisions are Accepted, not Proposed.

## Build order

Build in dependency order so each step has what it needs:

1. **Dataverse**: solution, publisher, tables, columns, relationships, choices, security roles (`dataverse`: `/dv-connect`, `/dv-metadata`, `/dv-security`, `/dv-solution`).
2. **Apps and sites** on top of the data: model-driven (`model-apps`), canvas (`canvas-apps`), code apps (`code-apps-preview`), native mobile (`mobile-app`), Power Pages (`power-pages`).
3. **Automation**: cloud and desktop flows (`power-automate`).
4. **Agents**: Copilot Studio (`copilot-studio` for the standard harness, `mcs-assistant` or the Copilot Studio MCP server for the Microsoft Copilot harness).
5. **Pipelines and gates** (`alm-strategy` decisions; `power-pages` `/setup-pipeline` for sites).
6. **Reporting**: hand to the `fabric-powerbi-architect` plugin.

## Builds in code

When a component is built in code (code apps, PCF code components, Dataverse plug-ins, MCP tools), Microsoft's plugin still builds it, and `hypervelocity-engineer` runs the delivery workflow around it: `power-platform-code-handoff` turns each brief into agent ready issues and a Research, Plan, Implement, Review task with human gates and quality gates. Give it the same brief.

## Other specialists

- Agent design beyond a simple Copilot Studio agent (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry: `foundry-agents-architect`.
- Agent registry, agent identity, Purview and responsible AI review: `ai-governance-architect`.

## What each build brief contains

Write one brief per component, in the architecture file or as `build/<component>.md`:

- **Goal**: one sentence, with the requirement ID it serves.
- **Official skill to run**, and the install command if the plugin is missing.
- **Target**: environment placeholder (for example `https://contoso.crm.dynamics.com` or `<devEnvUrl>`), solution name, publisher prefix.
- **Scope**: tables and columns, screens or pages, flow triggers and actions, agent topics or tools, exactly as decided.
- **Constraints**: licensing, DLP, security roles, naming standards.
- **Acceptance checks**: what must be true when the build is done (for example "technicians see only their own work orders", "flow retries three times and notifies the service desk on failure").
- **Out of scope**: what the brief deliberately leaves out.

## Rules

- Do not reimplement what an official plugin does. If no official plugin covers a need, say so and record an open item; do not improvise an unsupported method.
- Respect each plugin's own workflow. The canvas plugin works inside an app a person has open in Power Apps Studio with coauthoring on; tell the user to set that up first.
- Point the user at the right plugin for the harness when agents are involved; standard harness and Microsoft Copilot harness agents use different tooling.
- After each component is built, update the architecture file with what was built and any deviation from the brief, and raise an ADR if the deviation changes a decision.
