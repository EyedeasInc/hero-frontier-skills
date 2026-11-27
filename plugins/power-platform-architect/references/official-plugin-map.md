# Handing build work to Microsoft's official plugins

This plugin decides what to build and why. Microsoft's official plugins build it. Versions below are the ones listed in `upstream.json`; check that file for the date they were tested.

Install a Microsoft marketplace once, then the plugins you need:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin marketplace add microsoft/copilot-studio-plugin
/plugin marketplace add microsoft/power-cat-skills
```

The Dataverse plugin is listed in the `power-platform-skills` marketplace and lives in `microsoft/Dataverse-skills`.

| Decision this plugin made | Official plugin | Start with |
|---|---|---|
| Dataverse data model, security roles, solution | `dataverse` | `/dv-connect`, then `/dv-metadata`, `/dv-security`, `/dv-solution` |
| Model-driven app | `model-apps` | `/app-builder` for a whole app, `/genpage` for a generative page in an existing app |
| Canvas app | `canvas-apps` | `/canvas-app` (works inside an app open in Power Apps Studio with coauthoring on) |
| Code app (React and Vite, hosted on Power Platform) | `code-apps-preview` | `/create-code-app`, then `/add-dataverse` or `/add-connector`, then `/deploy` |
| Native mobile app, offline work, device features | `mobile-app` | `/create-mobile-app`, `/setup-offline-profile` |
| Native extension to the Power Apps mobile app | `power-apps-mobile-extension` | `/design-native-extension-feature` |
| Reusable code component | `pcf` | `/pcf` |
| Cloud flow or desktop flow | `power-automate` | `/setup`, then `/build-flow` or `/create-flow`; `/debug-flow` when a run fails |
| Find what to automate first | `process-intelligence` | `/setup`, `/investigate-process` |
| Power Pages code site (SPA) or new non-SPA site | `power-pages` | `/create-site`, `/setup-datamodel`, `/setup-auth`, `/security-review`, `/deploy-site` |
| Record-level edits on a live non-SPA site | `power-pages-architect` (this marketplace) | the matching `pp-*` skill |
| Standard harness Copilot Studio agent (topics) | `copilot-studio` (skills-for-copilot-studio) | its author, manage, test and advisor sub-agents |
| Microsoft Copilot harness agent, or migrating to it | `mcs-assistant` or the Copilot Studio MCP server | `/create-agent`; `@microsoft/copilot-studio-mcp` for agents, workflows and consumption |
| MCP tool or MCP app UI for an agent | `mcp-apps` | `/generate-codeful-mcp-tool`, `/generate-mcp-app-ui` |
| Second opinion in Power CAT style | `powercat-architecture-advisor` | its architecture advisor skill |
| ALM for a Power Pages site | `power-pages` | `/plan-alm`, `/setup-solution`, `/setup-pipeline` |

## Other plugins in this marketplace

| Need | Plugin | Start with |
|---|---|---|
| Delivery workflow when a component is built in code (code apps, PCF, Dataverse plug-ins, MCP tools) | `hypervelocity-engineer`, alongside the Microsoft plugin above that builds it | `power-platform-code-handoff` |
| Copilot Studio or Microsoft 365 Copilot agent design, Copilot Credits and agent ALM in depth | `copilot-agents-architect` | `extend-or-build`, `copilot-studio-agent-design` |
| Pro-code agents with custom models, orchestration or hosting on Microsoft Foundry | `foundry-agents-architect` | `assessment-interview`, `agent-design` |
| Agent registry, agent identity, Purview data security and responsible AI review across Copilot and agents | `ai-governance-architect` | `governance-assessment` |
| Reporting, Fabric capacity and Link to Fabric | `fabric-powerbi-architect` | `capacity-licensing`, `link-to-fabric` |

## How to hand off

1. Finish the decision first. Record it in the decision log or an ADR (`architecture-decision-record` skill) with the requirement it serves.
2. Write a short build brief: the decision, the tables and columns or screens involved, the environment and solution to build in, the publisher prefix, and the acceptance checks.
3. Name the official skill and tell the user to run it with that brief. If the plugin is not installed, give the install commands above.
4. Do not reimplement what the official plugin does. If it cannot do something the design needs, say so and record it as an open item, rather than improvising an unsupported workaround.
