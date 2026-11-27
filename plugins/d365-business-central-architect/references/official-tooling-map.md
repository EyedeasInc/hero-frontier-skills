# Official tooling map

Which Microsoft tool, plugin or service does the hands-on work for each decision this plugin makes. Tested versions are in `../upstream.json`. This plugin decides and writes briefs; it does not configure tenants or write production AL itself.

| Work | Microsoft tool | Notes |
|---|---|---|
| Environments, apps, updates, capacity, notifications, PTE upload | Business Central admin center and the [Admin Center API](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/administration-center-api) | Internal admin or partner with delegated admin. |
| AL extensions | [AL Language extension](https://marketplace.visualstudio.com/items?itemName=ms-dynamics-smb.al) for Visual Studio Code | Analyzers: CodeCop, UICop, PerTenantExtensionCop, AppSourceCop. |
| AI assisted AL development | [AI agent tools for AL](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/al-agent-tools/al-agent-tools-overview): Language Model tools in Visual Studio Code, AL MCP server (`altool launchmcpserver`), AL LSP server | AL Language extension 17.0 and later. |
| CI/CD for AL | [AL-Go for GitHub](https://github.com/microsoft/AL-Go) (AL-Go-PTE, AL-Go-AppSource) | MIT. Azure DevOps pipelines are an alternative. |
| Business Central data for AI agents | [Business Central MCP server](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/configure-mcp-server) | `https://mcp.businesscentral.dynamics.com`; configurations on the **Model Context Protocol (MCP) Server Configurations** page. |
| Copilot Studio agents over Business Central | Microsoft's `copilot-studio` plugin (`microsoft/skills-for-copilot-studio`) | Uses the MCP server or the Business Central connector. |
| Cloud flows | Microsoft's `power-automate` plugin (`microsoft/power-platform-skills`) | **Dynamics 365 Business Central** connector (Premium). |
| Dataverse, virtual tables, Dynamics 365 Sales side | Microsoft's `dataverse` plugin (`microsoft/Dataverse-skills`) | Business Central Virtual Table app from Marketplace. |
| Data migration | [Cloud migration](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/migrate-data) in Business Central, configuration packages, QuickBooks migration extensions | See `skills/data-migration`. |
| Analytics | Business Central Power BI apps, [Fabric data mirroring](https://learn.microsoft.com/dynamics365/business-central/admin-fabric) | Fabric capacity and Power BI licensing: `fabric-powerbi-architect` plugin in this marketplace. |
| Delivery workflow when a component is built in code (AL extensions, API pages, Azure integration code) | `hypervelocity-engineer` (this marketplace), alongside the Microsoft tool that builds it | Start with `research-plan-implement`, `quality-gates`. |
| Copilot Studio or Microsoft 365 Copilot agent design beyond the prebuilt agents, Copilot Credits, agent ALM | `copilot-agents-architect` (this marketplace) | Start with `extend-or-build`, `copilot-studio-agent-design`. |
| Pro-code agents on Microsoft Foundry over this product's data | `foundry-agents-architect` (this marketplace) | Start with `assessment-interview`, `agent-design`. |
| Agent governance, agent identity, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | Start with `governance-assessment`, `responsible-ai-review`. |
| Grounding | [Microsoft Learn MCP server](https://learn.microsoft.com/api/mcp) | `microsoft_docs_search`, `microsoft_docs_fetch`. |

Install the Microsoft plugins you need alongside this one:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install power-automate@power-platform-skills
/plugin marketplace add microsoft/Dataverse-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
```
