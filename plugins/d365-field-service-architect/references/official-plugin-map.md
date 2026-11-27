# Handing Field Service work to Microsoft's tools

This plugin decides what to configure, extend or build and why. Field Service itself is configured in the product, and Microsoft's official plugins build the extensions. Versions are in `../upstream.json`.

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install dataverse@power-platform-skills
/plugin install model-apps@power-platform-skills
```

| Decision this plugin made | Where it is built | Start with |
|---|---|---|
| Install Field Service, configure work order types, incident types, service tasks, products and services, territories, characteristics, booking statuses, agreements | Field Service app (**Settings** area) and the Power Platform admin center; record the configuration as data in a solution where possible | A configuration workbook from `build-handoff`; Learn: [Configure default settings](https://learn.microsoft.com/dynamics365/field-service/configure-default-settings) |
| Custom tables, columns, security roles, solution and publisher | `dataverse` | `/dv-connect`, then `/dv-metadata`, `/dv-security`, `/dv-solution` |
| Check that a finance and operations environment is linked, or inspect dual-write | `dataverse` | `/dv-connect` (reports linked ERP endpoints), `/erp-xpp` for X++ extension work |
| Extend the Field Service model-driven apps, or add a generative page for a back office persona | `model-apps` | `/genpage` for a page in an existing app |
| Offline profile changes for the Field Service mobile app | Power Apps (**Apps** > **Field Service Mobile** > **Settings**) | Brief from `mobile-offline-strategy`; keep the default profile and add tables |
| A custom native mobile app instead of the Field Service mobile app (only when `solution-fit` chose a custom build) | `mobile-app` | `/create-mobile-app`, `/setup-offline-profile` |
| A focused canvas companion app | `canvas-apps` | `/canvas-app` (coauthoring in Power Apps Studio) |
| Cloud flows around work orders, agreements, notifications | `power-automate` | `/build-flow` |
| A custom agent for technicians or dispatchers | `copilot-studio` | its author and test sub-agents |
| Environments, ALM, data policies | `power-platform-architect` (this marketplace) | `environment-strategy`, `alm-strategy`, `governance-dlp` |
| Reporting that replaces the deprecated Field Service reports | `fabric-powerbi-architect` (this marketplace) | `link-to-fabric`, `semantic-model-standards` |
| Project-linked work orders and financials | `d365-project-operations-architect` (this marketplace) | `deployment-fit`, `quote-to-cash-design` |
| Delivery workflow when a component is built in code (Dataverse plug-ins, PCF, code apps, Azure Functions) | `hypervelocity-engineer` (this marketplace), alongside the Microsoft tool that builds it | `power-platform-code-handoff` |
| Copilot Studio or Microsoft 365 Copilot agent design beyond the prebuilt agents, Copilot Credits, agent ALM | `copilot-agents-architect` (this marketplace) | `extend-or-build`, `copilot-studio-agent-design` |
| Pro-code agents on Microsoft Foundry over this product's data | `foundry-agents-architect` (this marketplace) | `assessment-interview`, `agent-design` |
| Agent governance, agent identity, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | `governance-assessment`, `responsible-ai-review` |

## How to hand off

1. Finish the decision first and record it in the decision log or an ADR.
2. Write a build brief: the decision, the tables and columns or configuration records, the environment placeholder (`https://contoso.crm.dynamics.com` or `<envUrl>`), solution and publisher prefix, and acceptance checks.
3. Name the official skill or the product area and tell the user to run it with that brief. Give the install commands if the plugin is missing.
4. Do not reimplement what the product or an official plugin does. If neither covers a need, record an open item rather than improvising an unsupported workaround.
