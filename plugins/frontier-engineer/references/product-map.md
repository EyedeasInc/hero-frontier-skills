# Who does the depth, who does the build

The Frontier engineer stays at the level of the whole technology landscape. When a recommendation needs depth in one product line, hand over to the matching Hero specialist plugin. When it needs hands-on work, hand over to Microsoft's official plugin or MCP server. Versions are in `../upstream.json`.

| Product line | Hero specialist (depth) | Microsoft official base (hands-on) |
|---|---|---|
| Power Platform (Power Apps, Power Automate, Dataverse, environments, ALM, data policies) | `power-platform-architect` | `power-platform-skills` plugins, `dataverse`, Dataverse MCP |
| Power Pages sites (classic and SPA decision, non-SPA record-level build) | `power-pages-architect` | `power-pages` |
| Fabric and Power BI | `fabric-powerbi-architect` | `skills-for-fabric` (fabric-skills, powerbi-authoring), Fabric Core MCP, Power BI Authoring MCP, Fabric IQ MCP |
| Microsoft 365 Copilot, Agent Builder, declarative agents and Copilot Studio agents (low code first) | `copilot-agents-architect` | `skills-for-copilot-studio`, `copilot-studio-plugin`, Copilot Studio MCP, `work-iq` (workiq, microsoft-365-agents-toolkit), Work IQ MCP |
| Microsoft Foundry: pro-code AI apps and agents, models, Foundry IQ, evaluation | `foundry-agents-architect` | `azure-skills` (azure with microsoft-foundry, foundry-iq-skills, azure-cost, azure-observability), Foundry MCP, Azure MCP |
| AI governance and security across Copilot and agents (Agent 365, Entra Agent ID, Purview, Defender, responsible AI review) | `ai-governance-architect` | `agent365-skills`, `powercat-governance`, Microsoft MCP Server for IT Admins |
| AI-assisted software delivery with GitHub Copilot (any build in code: code apps, PCF, Dataverse plug-ins, X++, AL, Azure code) | `hypervelocity-engineer` | HVE Core, `code-apps-preview`, `pcf`, `dataverse`, GitHub MCP |
| Dynamics 365 Sales | `d365-sales-architect` | Dynamics 365 Sales MCP server, `dataverse`, `model-apps` |
| Dynamics 365 Customer Service and Contact Center | `d365-customer-service-architect` | Dynamics 365 CX MCP Server for Service, `dataverse`, `copilot-studio` |
| Dynamics 365 Field Service | `d365-field-service-architect` | Field Service MCP tools (preview), `dataverse`, `mobile-app` |
| Dynamics 365 Project Operations | `d365-project-operations-architect` | Dynamics 365 ERP MCP server, `dataverse` |
| Dynamics 365 Finance, Supply Chain Management and Commerce | `d365-finance-operations-architect` | Dynamics 365 ERP MCP server, `dataverse` (erp-sql, erp-xpp) |
| Dynamics 365 Human Resources | `d365-human-resources-architect` | Dynamics 365 ERP MCP server, `dataverse` (erp-xpp) |
| Dynamics 365 Business Central | `d365-business-central-architect` | Business Central MCP server, AL MCP server, AL-Go for GitHub |
| Azure infrastructure outside Foundry, Microsoft 365 workloads outside Copilot | none yet; use Microsoft Learn | `azure-skills`, Azure MCP |

Every Hero specialist above is a plugin in this marketplace (`EyedeasInc/hero-frontier-skills`); install it by name, for example `/plugin install d365-sales-architect@hero-frontier-skills`. Give it the requirements, decision log and the option chosen, so it starts from the decisions already made.

When no Hero specialist covers a line, say so plainly in the output ("no specialist plugin yet; this section is based on Microsoft Learn as of <date>"), keep recommendations at the decision level, and record what a specialist should review.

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
