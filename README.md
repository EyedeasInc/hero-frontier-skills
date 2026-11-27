# Hero Skills

AI plugins for the Microsoft business stack, from [Zero to Hero Academy](https://fromzerotoheroes.com).

Each plugin builds on Microsoft's official AI plugins and MCP servers, then adds what they leave out: the judgment, patterns and gotchas that experienced practitioners in the Power Platform and Dynamics 365 community have published over years of real projects. Every piece of community knowledge is paraphrased, credited to its author and linked back to the original.

The plugins work in Claude Code, GitHub Copilot (CLI and VS Code) and other clients that read the open plugin format.

## Plugins

### Engineers

Cross-stack transformation work for executive and delivery leaders.

| Plugin | What it does | Builds on |
|---|---|---|
| [frontier-engineer](plugins/frontier-engineer) | For executive teams: a requirements interview that never invents answers, a map of what you already license, solution options across Microsoft 365 and Copilot, Dynamics 365 including Business Central, Power Platform, Azure, Microsoft Foundry and Fabric, licensing per option, architecture validation and a board-ready brief. | Microsoft's `azure-skills`, `work-iq`, `agent365-skills` and `skills-for-fabric` plugins, Dynamics 365, Fabric, Foundry and Microsoft Learn MCP servers, and the Hero product architects |
| [hypervelocity-engineer](plugins/hypervelocity-engineer) | For delivery teams: AI-assisted software delivery with GitHub Copilot. A readiness assessment with a decision log that never guesses, Copilot plans and AI credit estimates from GitHub published prices, policies, content exclusion and MCP allowlists, repository context, the Research, Plan, Implement, Review workflow with human gates, cloud agent guardrails, quality gates, impact measurement without vanity metrics, and code handoff for Power Apps code apps, PCF and Dataverse plug-ins. | Microsoft's open source HVE Core, the `code-apps-preview`, `pcf`, `model-apps`, `canvas-apps` and `dataverse` plugins, GitHub Docs, the Microsoft Learn, GitHub and Dataverse MCP servers |

### Platform architects

One platform, every app built on it.

| Plugin | What it does | Builds on |
|---|---|---|
| [power-platform-architect](plugins/power-platform-architect) | Decide what to build on Power Platform and what it costs: assessment interview with a decision log, component selection across Power Apps, Power Pages, Power Automate, Dataverse and Copilot Studio, licensing and capacity estimates, environment strategy, ALM, DLP and governance, architecture decision records. | Microsoft's `power-platform-skills` plugins, the `dataverse` plugin, the Copilot Studio plugins and MCP server, Power CAT's architecture advisor, the Microsoft Learn MCP server |
| [fabric-powerbi-architect](plugins/fabric-powerbi-architect) | The data and reporting layer under business apps: Fabric capacity sizing and Power BI licensing (including the F64 viewer threshold and Fabric IQ consumption), Link to Fabric for Dataverse and Dynamics 365, semantic model and report standards, Fabric IQ design with ontology, data agents and operations agents. | Microsoft's `skills-for-fabric` plugins, the Fabric Core, Power BI Authoring, Fabric IQ, data agent and ontology MCP servers |
| [copilot-agents-architect](plugins/copilot-agents-architect) | Decide how to use Microsoft 365 Copilot and its agents, low code first: assessment interview with a decision log, extend or build from Copilot as is through prebuilt agents, Agent Builder, declarative agents and Copilot Studio, agent design, grounding with Work IQ, Copilot Credits estimates from Microsoft published rates, adoption plans, agent ALM, ADRs. | Microsoft's Copilot Studio plugins (`copilot-studio`, `mcs-assistant`) and MCP server, the `work-iq` plugins including Microsoft 365 Agents Toolkit, `agent365-skills`, the Work IQ and Microsoft Learn MCP servers |
| [foundry-agents-architect](plugins/foundry-agents-architect) | Pro-code AI apps and agents on Microsoft Foundry: assessment interview with a decision log, model and deployment type selection, private networking, keyless auth and Foundry roles, Foundry IQ retrieval, Foundry Agent Service design (prompt and hosted agents, tools, memory, MCP, A2A, approvals), evaluation and red teaming plans, guardrails, observability and CI/CD, cost estimates that flag every quote-needed line, ADRs. | Microsoft's `azure-skills` plugins (azure with the microsoft-foundry skill, foundry-iq-skills, azure-cost, azure-observability), the Foundry, Azure and Microsoft Learn MCP servers |
| [ai-governance-architect](plugins/ai-governance-architect) | Observe, govern and secure every AI app, Copilot and agent, whatever it was built with: governance assessment with a decision log, agent registry and lifecycle on Microsoft Agent 365, agent identity and Conditional Access with Entra Agent ID, oversharing, labels and DLP with Purview, Defender threat protection, audit and retention, a policy pack mapped to Microsoft controls, responsible AI reviews, Copilot rollout gates, licensing from Microsoft published prices, ADRs. | Microsoft's `agent365`, `copilot-studio` and `powercat-governance` plugins, the Microsoft MCP Server for IT Admins and the Microsoft Learn MCP server |

### Product architects

Deep judgment for one product line.

| Plugin | What it does | Builds on |
|---|---|---|
| [power-pages-architect](plugins/power-pages-architect) | The Power Pages architect, a superset of Microsoft's plugin: run an assessment interview with a decision log, decide classic (non-SPA) or SPA code site from Microsoft Learn, record ADRs, plan security and licensing, then build classic sites record by record: pages, templates, forms, lists, navigation, Liquid, Web API, web roles, table and column permissions, headers, licensing estimates. SPA work goes to Microsoft's plugin. | Microsoft's `power-pages` plugin, the Dataverse Web API and the `pac` CLI |
| [d365-sales-architect](plugins/d365-sales-architect) | Decide how to serve a sales organization with Dynamics 365 Sales: assessment interview with a decision log, license fit per persona across Sales Professional, Enterprise, Premium, Relationship Sales and a custom Power Apps build, licensing estimates, data model, process and security design, Outlook, Teams, ERP, Customer Insights and LinkedIn integration, Copilot and sales agents, ADRs and build handoff. | Microsoft's `dataverse`, `model-apps` and `power-automate` plugins, the Copilot Studio plugins and MCP server, the Dynamics 365 Sales, Dataverse and Microsoft Learn MCP servers |
| [d365-customer-service-architect](plugins/d365-customer-service-architect) | Decide how to deliver customer service on Dynamics 365: assessment interview with a decision log, Customer Service Professional, Enterprise or Premium versus Contact Center versus a custom Power Apps build, licensing with license fit checks, unified routing and channels (chat, voice, digital messaging), cases, SLAs, entitlements and knowledge, Copilot and self service agents, ADRs and build handoff. | Microsoft's `dataverse`, `model-apps`, `power-automate`, `power-pages` and `copilot-studio` plugins, the Microsoft Learn MCP server and the Dynamics 365 Service MCP server |
| [d365-field-service-architect](plugins/d365-field-service-architect) | Decide how to use Dynamics 365 Field Service and what it costs: assessment interview with a decision log, solution fit across work orders, scheduling, Resource Scheduling Optimization, the mobile app, inventory, assets and IoT and Copilot, Field Service versus a Power Apps build, licensing from Microsoft published prices, mobile offline strategy, integration patterns, ADRs. | Microsoft's `dataverse` plugin, the `power-platform-skills` plugins, the Dataverse, Dynamics 365 ERP and Microsoft Learn MCP servers, Copilot in Field Service and the Scheduling Operations Agent |
| [d365-project-operations-architect](plugins/d365-project-operations-architect) | Decide how to deploy Dynamics 365 Project Operations and what it costs: assessment interview with a decision log, deployment fit (Core, integrated with ERP, Business Central, Planner premium), licensing from Microsoft published prices, quote to cash design, resource management, ADRs. | Microsoft's `dataverse` plugin, the `power-platform-skills` plugins, the Dataverse, Dynamics 365 ERP and Microsoft Learn MCP servers, Copilot in Project Operations and its agents |
| [d365-finance-operations-architect](plugins/d365-finance-operations-architect) | Decide what to implement on Dynamics 365 Finance, Supply Chain Management and Commerce and what it costs: assessment interview with a decision log, solution fit including when Business Central fits better, base and attach licensing with PPR, AOS and capacity math, environments and ALM in the Power Platform admin center, extensibility, integration patterns, data migration, Copilot and ERP MCP agents, ADRs. | Microsoft's `dataverse` plugin (`erp-xpp`, `erp-sql`), the Dynamics 365 ERP MCP server, the Copilot Studio plugins, the Microsoft Learn MCP server |
| [d365-human-resources-architect](plugins/d365-human-resources-architect) | Decide how to run HR on Dynamics 365 Human Resources: assessment interview with a decision log, solution fit versus the Finance HR module or a custom Power Apps build, licensing estimates, hire to retire process design, third party payroll through the payroll integration API, HR data privacy and security roles, ADRs, build handoff. | Microsoft's `dataverse` plugin, the `power-platform-skills` plugins, the Copilot Studio plugins, the Dynamics 365 ERP MCP server, the Microsoft Learn MCP server |
| [d365-business-central-architect](plugins/d365-business-central-architect) | Decide whether Business Central online fits and what it costs: assessment interview with a decision log, Business Central versus finance and operations fit, editions, environments and storage, licensing and agent Copilot Credits, AppSource versus per tenant extensions with AL upgrade discipline, integrations, data migration, Copilot and agents, ADRs and build handoff. | The AL Language extension and AL MCP server, AL-Go for GitHub, the Business Central MCP server, Microsoft's `dataverse`, `power-automate` and `copilot-studio` plugins, the Microsoft Learn MCP server |

More plugins join the catalog as they are built.

## Install

Install any plugin by name. **Upgrading from `powerpages-non-spa-site`?** It is now `power-pages-architect`: remove the old plugin and install the new name.

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-skills
/plugin install frontier-engineer@hero-skills
/plugin install power-pages-architect@hero-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-skills
copilot plugin install frontier-engineer@hero-skills
copilot plugin install power-pages-architect@hero-skills
```

### GitHub Copilot in VS Code

Add the marketplace in `settings.json`, then install from the Extensions view (`@agentPlugins`) or **Chat: Plugins**:

```json
"chat.plugins.marketplaces": ["EyedeasInc/hero-skills"]
```

## Where the knowledge comes from

1. **Microsoft Learn and Microsoft's official plugins come first.** When community advice and Microsoft disagree, Microsoft's guidance wins and the plugin says so.
2. **Community specialists add depth.** Techniques from MVPs and practitioners are paraphrased, never copied, and every plugin keeps a credits file that names each author and links to their work.
3. **Sources that forbid commercial reuse are left out.** See [KNOWLEDGE_POLICY.md](KNOWLEDGE_POLICY.md).

## Community

Thank you to the MVPs, practitioners, teams and open source maintainers whose public work these plugins build on. [COMMUNITY.md](COMMUNITY.md) lists every one of them, with links to their work and the plugins that draw on it.

<!-- community:top -->
Credited across the most plugins: Mamdouh Ibrahim (14 plugins), Elliot Margot (4 plugins), Reza Dorrani (2 plugins), Tim Leung (2 plugins) and Tomas Prokop (2 plugins).
<!-- /community:top -->

## Contributing

Specialists, corrections and new patterns are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code and plugin content are released under the [MIT License](LICENSE). Community authors keep the rights to their own published work; this repository only paraphrases and links to it.

Not a Microsoft product. Microsoft, Power Pages, Dataverse and Dynamics 365 are trademarks of the Microsoft group of companies.
