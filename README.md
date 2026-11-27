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

### Platform architects

One platform, every app built on it.

| Plugin | What it does | Builds on |
|---|---|---|
| [power-platform-architect](plugins/power-platform-architect) | Decide what to build on Power Platform and what it costs: assessment interview with a decision log, component selection across Power Apps, Power Pages, Power Automate, Dataverse and Copilot Studio, licensing and capacity estimates, environment strategy, ALM, DLP and governance, architecture decision records. | Microsoft's `power-platform-skills` plugins, the `dataverse` plugin, the Copilot Studio plugins and MCP server, Power CAT's architecture advisor, the Microsoft Learn MCP server |
| [fabric-powerbi-architect](plugins/fabric-powerbi-architect) | The data and reporting layer under business apps: Fabric capacity sizing and Power BI licensing (including the F64 viewer threshold), Link to Fabric for Dataverse and Dynamics 365, semantic model and report standards. | Microsoft's `skills-for-fabric` plugins, the Fabric Core, Power BI Authoring and Fabric IQ MCP servers |

### Product architects

Deep judgment for one product line.

| Plugin | What it does | Builds on |
|---|---|---|
| [power-pages-architect](plugins/power-pages-architect) | The Power Pages architect, a superset of Microsoft's plugin: run an assessment interview with a decision log, decide classic (non-SPA) or SPA code site from Microsoft Learn, record ADRs, plan security and licensing, then build classic sites record by record: pages, templates, forms, lists, navigation, Liquid, Web API, web roles, table and column permissions, headers, licensing estimates. SPA work goes to Microsoft's plugin. | Microsoft's `power-pages` plugin, the Dataverse Web API and the `pac` CLI |
| [d365-field-service-architect](plugins/d365-field-service-architect) | Decide how to use Dynamics 365 Field Service and what it costs: assessment interview with a decision log, solution fit across work orders, scheduling, Resource Scheduling Optimization, the mobile app, inventory, assets and IoT and Copilot, Field Service versus a Power Apps build, licensing from Microsoft published prices, mobile offline strategy, integration patterns, ADRs. | Microsoft's `dataverse` plugin, the `power-platform-skills` plugins, the Dataverse, Dynamics 365 ERP and Microsoft Learn MCP servers, Copilot in Field Service and the Scheduling Operations Agent |
| [d365-project-operations-architect](plugins/d365-project-operations-architect) | Decide how to deploy Dynamics 365 Project Operations and what it costs: assessment interview with a decision log, deployment fit (Core, integrated with ERP, Business Central, Planner premium), licensing from Microsoft published prices, quote to cash design, resource management, ADRs. | Microsoft's `dataverse` plugin, the `power-platform-skills` plugins, the Dataverse, Dynamics 365 ERP and Microsoft Learn MCP servers, Copilot in Project Operations and its agents |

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

## Contributing

Specialists, corrections and new patterns are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code and plugin content are released under the [MIT License](LICENSE). Community authors keep the rights to their own published work; this repository only paraphrases and links to it.

Not a Microsoft product. Microsoft, Power Pages, Dataverse and Dynamics 365 are trademarks of the Microsoft group of companies.
