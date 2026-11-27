# Handing work to Microsoft's official plugins and servers

This plugin decides what to build and why. Microsoft's tooling builds and runs it. Versions are in `../upstream.json` with the date they were tested.

Install Microsoft's Dataverse plugin (it carries the finance and operations AI skills `erp-xpp` and `erp-sql`):

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install dataverse@power-platform-skills
```

The plugin lives in `microsoft/Dataverse-skills`. Its X++ workflow runs `pac` commands that need Windows and PAC CLI 2.11.1 or later; it refuses to invent a macOS or Linux fallback.

| Decision this plugin made | Official tool | Start with | Notes |
|---|---|---|---|
| Connect to an environment, check the linked ERP URL and version | `dataverse` | `/dv-connect` | PAC takes the Dataverse URL (for example `https://contoso.crm.dynamics.com`) and resolves the linked finance and operations environment. |
| X++ package and model, classes, Chain of Command extensions, data entities, custom services | `dataverse` | `/erp-xpp` | `pac package init --package-type erp`, `pac tool xpp install`, `pac package compile --package-type erp`, `pac package deploy --package-type erp`, `pac package db-sync`. It never assumes a Full DB sync and never calls a deploy successful before PAC reports a terminal success. |
| AI tool built from X++ business logic (`ICustomAPI`) for agents | `dataverse` | `/erp-xpp` | Requires a unified developer environment and the Copilot for finance and operations packages ([Create AI tools](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-ai-plugins)). |
| Read a physical table on a unified developer environment for analysis | `dataverse` | `/erp-sql` | UDE only, Reader only, user supplies IP and reason; each grant invalidates earlier SQL credentials for that user. |
| Query ERP business data | `dataverse` | `/dv-query` | Through supported APIs. |
| Create or update ERP records, or import a DMF package | `dataverse` | `/dv-data` | Supported business APIs only; never direct SQL writes. |
| List or cancel ERP batch jobs | `dataverse` | `/dv-admin` | |
| Dataverse solutions for dual-write maps, virtual tables, Power Apps on ERP data | `dataverse` | `/dv-solution` | Pair with the `power-platform-architect` plugin for the Power Platform design. |
| Agent over finance and operations data and actions | Dynamics 365 ERP MCP server, `copilot-studio` | Add the **Dynamics 365 ERP MCP** server on the agent's **Tools** tab in Copilot Studio, or connect another client to `<erp-url>/mcp` | Add the client to **Allowed MCP Clients** first. |
| Reporting and analytics on ERP data | `fabric-powerbi-architect` (this marketplace) | `link-to-fabric` | Link to Microsoft Fabric replaces Export to Data Lake. |
| Power Apps and Power Automate design around the ERP (Copilot Studio agent design goes to `copilot-agents-architect`, below) | `power-platform-architect` (this marketplace) | `select-components`, `estimate-licensing` | |
| Delivery workflow when a component is built in code (X++, data entities, custom services, Azure integration code) | `hypervelocity-engineer` (this marketplace), alongside the Microsoft tool that builds it | `research-plan-implement`, `quality-gates` |  |
| Copilot Studio or Microsoft 365 Copilot agent design beyond the prebuilt agents, Copilot Credits, agent ALM | `copilot-agents-architect` (this marketplace) | `extend-or-build`, `copilot-studio-agent-design` |  |
| Pro-code agents on Microsoft Foundry over this product's data | `foundry-agents-architect` (this marketplace) | `assessment-interview`, `agent-design` |  |
| Agent governance, agent identity, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | `governance-assessment`, `responsible-ai-review` |  |

Not covered by any official AI skill today (say so, do not improvise): environment lifecycle operations in the Power Platform admin center (provisioning, copy, restore, service update settings), LCS to admin center migration, Commerce Scale Unit deployment, dual-write map configuration, Data management project design, and functional configuration. Those are admin center, finance and operations client or partner tasks. The `erp-xpp` skill says so itself.

## How to hand off

1. Finish the decision first, in the decision log or an ADR.
2. Write a build brief (see the `build-handoff` skill).
3. Name the official skill and tell the user to run it with that brief, on Windows for X++ work.
4. Never ask the official skill to do something it rules out (for example a Full DB sync without the user choosing it, or SQL writes).
