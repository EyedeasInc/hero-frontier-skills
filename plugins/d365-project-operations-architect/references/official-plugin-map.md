# Handing Project Operations work to Microsoft's tools

This plugin decides how to deploy and configure Project Operations and why. Project Operations is installed and configured in the product (Dataverse and, when integrated, Finance), and Microsoft's official plugins build extensions. Versions are in `../upstream.json`.

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install dataverse@power-platform-skills
/plugin install model-apps@power-platform-skills
```

| Decision this plugin made | Where it is built | Start with |
|---|---|---|
| Deployment type | Microsoft's guided installation flow, then the Power Platform admin center | [Determine your deployment type](https://learn.microsoft.com/dynamics365/project-operations/environment/determine-deployment-type) |
| Parameters, pricing dimensions, roles, organizational units, price lists, transaction categories, approval settings, resource management mode | Project Operations **Settings** > **Parameters** and related setup pages; finance setup in Finance for integrated deployments | Configuration workbook from `build-handoff` |
| Custom pricing dimensions (fields, entities, plug-in attributes) | `dataverse` plus Project Operations setup, in the order Microsoft documents | `/dv-metadata`, then [pricing dimensions](https://learn.microsoft.com/dynamics365/project-operations/pricing-costing/pricing-dimensions-overview) |
| Custom tables, columns, security roles, solution and publisher | `dataverse` | `/dv-connect`, `/dv-metadata`, `/dv-security`, `/dv-solution` |
| Check dual-write linkage and finance and operations endpoints | `dataverse` | `/dv-connect`; `/erp-xpp` for X++ extensions in Finance |
| Extend the Project Operations model-driven apps or add a generative page | `model-apps` | `/genpage` |
| Automation around approvals, invoicing and notifications | `power-automate` | `/build-flow` |
| WBS automation | Project schedule APIs from a user with a Project license; flows with `power-automate` | [Project schedule APIs](https://learn.microsoft.com/dynamics365/project-operations/project-management/schedule-api-preview) |
| Time Entry, Approvals and Expense agents | Project Operations admin steps and Copilot Studio | Microsoft's setup pages for each agent; `copilot-studio` for custom agents |
| Environments, ALM, data policies | `power-platform-architect` (this marketplace) | `environment-strategy`, `alm-strategy`, `governance-dlp` |
| Project reporting and analytics | `fabric-powerbi-architect` (this marketplace) | `link-to-fabric` |
| Field work on projects | `d365-field-service-architect` (this marketplace) | `integration-patterns` |
| Delivery workflow when a component is built in code (Dataverse plug-ins, PCF, code apps, Azure Functions) | `hypervelocity-engineer` (this marketplace), alongside the Microsoft tool that builds it | `power-platform-code-handoff` |
| Copilot Studio or Microsoft 365 Copilot agent design beyond the prebuilt agents, Copilot Credits, agent ALM | `copilot-agents-architect` (this marketplace) | `extend-or-build`, `copilot-studio-agent-design` |
| Pro-code agents on Microsoft Foundry over this product's data | `foundry-agents-architect` (this marketplace) | `assessment-interview`, `agent-design` |
| Agent governance, agent identity, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | `governance-assessment`, `responsible-ai-review` |

## How to hand off

1. Finish the decision first and record it in the decision log or an ADR.
2. Write a build brief: the decision, the configuration records or tables and columns, the environment placeholder (`https://contoso.crm.dynamics.com`, `https://contoso.operations.dynamics.com` or `<envUrl>`), solution and publisher prefix, and acceptance checks.
3. Name the product area or the official skill and give install commands if needed.
4. Do not reimplement what the product or an official plugin does. If neither covers a need, record an open item.
