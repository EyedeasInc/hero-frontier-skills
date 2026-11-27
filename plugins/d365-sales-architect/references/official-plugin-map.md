# Handing build work to Microsoft's official plugins

This plugin decides what to build and why. Microsoft's official plugins build what they can. Versions are in `upstream.json`, with the date they were tested.

Dynamics 365 Sales features (forecasts, sequences, conversation intelligence, Copilot settings, the Sales agents) are configured in the Sales Hub app (**App Settings**, **Sales Insights settings**, the AI Hub) and the Power Platform admin center. No official plugin automates those settings today. The brief for them is a configuration checklist that a person carries out, with the Learn page for each step.

Install the Microsoft marketplaces once, then the plugins you need:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin marketplace add microsoft/copilot-studio-plugin
/plugin install dataverse@power-platform-skills
/plugin install model-apps@power-platform-skills
/plugin install power-automate@power-platform-skills
```

| Decision this plugin made | Official plugin or tool | Start with |
|---|---|---|
| Custom columns and tables, relationships, choices, business units, teams, security roles, solution and publisher in the Sales environment | `dataverse` | `/dv-connect`, then `/dv-metadata`, `/dv-security`, `/dv-solution` |
| A custom model-driven app beside Sales Hub (executives, partner managers, operations), or a full custom CRM build | `model-apps` | `/app-builder` |
| A generative page inside Sales Hub or a custom app | `model-apps` | `/genpage` |
| Cloud flows: approvals, notifications, ERP hand-offs, assistant cards, consent sync | `power-automate` | `/setup`, then `/build-flow` or `/create-flow` |
| A standard harness Copilot Studio agent, or the glossary and synonyms of the **Copilot in Dynamics 365 Sales** agent | `copilot-studio` (skills-for-copilot-studio) | its author, manage, test and advisor sub-agents |
| A declarative agent that extends the Sales agent in Microsoft 365 Copilot, or a Microsoft Copilot harness agent | `mcs-assistant` or the Copilot Studio MCP server | `/create-agent` |
| A custom agent that needs sales research, summaries or record operations | Dynamics 365 Sales MCP server and Dataverse MCP server | Connect as described on [Connect to Sales MCP Server](https://learn.microsoft.com/dynamics365/sales/connect-agents-to-model-context-protocol) |
| Environments, ALM pipelines, data policies for the connectors the Sales agents need | `power-platform-architect` (this marketplace) | `environment-strategy`, `alm-strategy`, `governance-dlp` |
| Sales reporting, Link to Fabric, Power BI licensing | `fabric-powerbi-architect` (this marketplace) | `link-to-fabric`, `capacity-licensing` |
| Delivery workflow when a component is built in code (Dataverse plug-ins, PCF, code apps, Azure Functions) | `hypervelocity-engineer` (this marketplace), alongside the Microsoft tool that builds it | `power-platform-code-handoff` |
| Copilot Studio or Microsoft 365 Copilot agent design beyond the prebuilt agents, Copilot Credits, agent ALM | `copilot-agents-architect` (this marketplace) | `extend-or-build`, `copilot-studio-agent-design` |
| Pro-code agents on Microsoft Foundry over this product's data | `foundry-agents-architect` (this marketplace) | `assessment-interview`, `agent-design` |
| Agent governance, agent identity, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | `governance-assessment`, `responsible-ai-review` |
| Sales feature configuration (forecasts, sequences, conversation intelligence, Copilot, Sales Qualification Agent, LinkedIn solution) | None; a person configures it | The configuration checklist in the build brief |

## How to hand off

1. Finish the decision first and record it (`architecture-decision-record`).
2. Write the build brief (see `build-handoff`): decision, tables and columns or screens, environment placeholder, solution and publisher prefix, acceptance checks.
3. Name the official skill and tell the user to run it with that brief, or give the configuration checklist if no plugin covers it.
4. Do not reimplement what an official plugin does, and do not improvise unsupported methods (for example writing to Sales configuration tables directly) for settings Microsoft exposes only in the app.
