# Who does the depth, who does the build

The Frontier engineer stays at the level of the whole estate. When a recommendation needs depth in one product line, hand over to the matching Hero architect. When it needs hands-on work, hand over to Microsoft's official plugin or MCP server. Versions are in `../upstream.json`.

| Product line | Hero architect (depth) | Microsoft official base (hands-on) |
|---|---|---|
| Power Platform (Power Apps, Power Pages, Power Automate, Dataverse, Copilot Studio) | `power-platform-architect` | `power-platform-skills` plugins, `dataverse`, `skills-for-copilot-studio`, `copilot-studio-plugin`, Copilot Studio MCP |
| Power Pages non-SPA sites | `powerpages-non-spa-site` | `power-pages` |
| Fabric and Power BI | `fabric-powerbi-architect` | `skills-for-fabric` (fabric-skills, powerbi-authoring), Fabric Core MCP, Power BI Authoring MCP, Fabric IQ MCP |
| Microsoft 365 Copilot and agents | none yet; use Microsoft Learn | `work-iq` (workiq, microsoft-365-agents-toolkit), `agent365-skills`, Work IQ MCP |
| Azure and Microsoft Foundry | none yet; use Microsoft Learn | `azure-skills` (azure, azure-cost, foundry-iq-skills), Foundry MCP, Azure MCP |
| Dynamics 365 Sales | none yet; use Microsoft Learn | Dynamics 365 Sales MCP server, `dataverse` |
| Dynamics 365 Customer Service and Contact Center | none yet; use Microsoft Learn | Dynamics 365 CX MCP Server for Service |
| Dynamics 365 Field Service | none yet; use Microsoft Learn | Field Service MCP tools (preview), `mobile-app` |
| Dynamics 365 Finance, Supply Chain, Project Operations, Human Resources | none yet; use Microsoft Learn | Dynamics 365 ERP MCP server, `dataverse` (erp-sql, erp-xpp) |
| Dynamics 365 Business Central | none yet; use Microsoft Learn | Business Central MCP server, AL MCP server |

When no Hero architect exists, say so plainly in the output ("no specialist plugin yet; this section is based on Microsoft Learn as of <date>"), keep recommendations at the decision level, and record what a specialist should review.

Install commands for Microsoft marketplaces:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin marketplace add microsoft/azure-skills
/plugin marketplace add microsoft/work-iq
/plugin marketplace add microsoft/agent365-skills
/plugin marketplace add microsoft/skills-for-fabric
/plugin marketplace add microsoft/power-cat-skills
```

The Microsoft Learn MCP server is at `https://learn.microsoft.com/api/mcp`. Add it to any MCP client and use `microsoft_docs_search` and `microsoft_docs_fetch` to ground statements.
