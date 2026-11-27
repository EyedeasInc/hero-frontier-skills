# Who builds what

This plugin decides what to configure, extend or build around Dynamics 365 Human Resources and why. Configuration of Human Resources itself happens in the product by the implementation team. Extensions and surrounding apps are built with Microsoft's official plugins and MCP servers. Versions are in `../upstream.json`.

Install the Microsoft marketplaces once, then the plugins you need:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
```

The Dataverse plugin is listed in the `power-platform-skills` marketplace and lives in `microsoft/Dataverse-skills`.

| Decision this plugin made | Who builds it | Start with |
|---|---|---|
| Human Resources configuration (organization, positions, leave plans, benefits, compensation, workflows, Feature management) | The implementation team in the product, following the process design and Microsoft Learn | Configuration workbook from `process-design` |
| Connect to the Dataverse environment linked to Human Resources and confirm the linked finance and operations environment | `dataverse` | `/dv-connect` |
| Virtual tables, Dataverse security, solutions | `dataverse` | `/dv-metadata`, `/dv-security`, `/dv-solution`, `/dv-query` |
| X++ extensions to Human Resources (new entities, custom services, AI tools for the ERP MCP server) | `dataverse` | `/erp-xpp` (Windows only, per that skill) |
| Model-driven app or generative page over Human Resources virtual tables | `model-apps` | `/app-builder`, `/genpage` |
| Canvas app for frontline HR tasks | `canvas-apps` | `/canvas-app` |
| Cloud flows around Human Resources events, recruiting or the Teams leave app | `power-automate` | `/build-flow`, `/debug-flow` |
| Careers site and other Power Pages sites over HR data | `power-pages` | `/security-review`, `/deploy-site`; record-level work on non-SPA sites with `power-pages-architect` in this marketplace |
| Copilot Studio agent for HR questions and actions | `copilot-studio` | its author, test and advisor sub-agents |
| Agent access to Human Resources data and forms | Dynamics 365 ERP MCP server | Enable the feature, add the client in **Allowed MCP Clients**, assign the **System agent** role plus least privilege roles |
| Custom Power Apps solution instead of Human Resources, or environments, ALM and data policies around extensions | `power-platform-architect` (this marketplace) | `/select-components`, `/estimate-licensing`, `/governance-dlp` |
| Workforce analytics | `fabric-powerbi-architect` (this marketplace) | `/link-to-fabric`, `/capacity-licensing` |
| Shared finance and operations decisions (environment topology with Finance, LCS project, legal entities, financial dimensions, ALM for X++, One Version cadence, general ledger posting of payroll) | `d365-finance-operations-architect` in this marketplace when it is installed; otherwise the customer's Finance and Operations architect | Shared decision brief from `build-handoff` |
| Delivery workflow when a component is built in code (X++, Dataverse plug-ins, PCF, payroll integration code) | `hypervelocity-engineer` (this marketplace), alongside the Microsoft tool that builds it | `research-plan-implement`, `power-platform-code-handoff` |
| Copilot Studio or Microsoft 365 Copilot agent design beyond the prebuilt agents, Copilot Credits, agent ALM | `copilot-agents-architect` (this marketplace) | `extend-or-build`, `copilot-studio-agent-design` |
| Pro-code agents on Microsoft Foundry over this product's data | `foundry-agents-architect` (this marketplace) | `assessment-interview`, `agent-design` |
| Agent governance, agent identity, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | `governance-assessment`, `responsible-ai-review` |

## Rules

1. Finish the decision first and record it (decision log or ADR).
2. Write a build brief per component (see `build-handoff`).
3. Do not reimplement what an official plugin does. If it cannot do something the design needs, record an open item instead of improvising an unsupported method.
4. Configuration that Microsoft documents as a product setting (for example Feature management keys, Human resources parameters) is done in the product, not by script.
