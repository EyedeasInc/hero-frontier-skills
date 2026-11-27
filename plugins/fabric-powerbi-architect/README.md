# Fabric and Power BI architect

AI skills for the data and reporting layer under every business application. Microsoft's Fabric and Power BI tooling is strong, so this plugin stays thin and adds the decisions people get wrong: how big a capacity to buy and how to license creators and viewers, how to get Dataverse and Dynamics 365 data into Fabric, what a good semantic model and report look like, and how to turn that data into business context for agents with Fabric IQ, data agents and operations agents.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Analysis Services Best Practice Rules (Michael Kovalsky and contributors)](https://github.com/microsoft/Analysis-Services/tree/master/BestPracticeRules) (Microsoft): The categories and intent of the Best Practice Analyzer rules.
- [Tabular Editor](https://github.com/TabularEditor/BestPracticeRules): The Best Practice Analyzer tool and its official rule collection, linked as further reading only.
- [Dynamics 365 FastTrack Implementation Assets](https://github.com/microsoft/Dynamics-365-FastTrack-Implementation-Assets/tree/master/Administration/Analytics/DataverseLink/DataIntegration/EntityUtil) (Microsoft Dynamics 365 FastTrack team): The EntityUtil solution for shaping finance and operations entities.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## Skills

| Skill | What it does |
|---|---|
| `/capacity-licensing` | F SKU sizing method (estimate, measure, monitor), the F64 viewer threshold, Pro versus PPU versus capacity, guardrails. A script ranks licensing strategies from quoted prices; a second script estimates daily capacity use of data agents, operations agents, planning and graph from Microsoft's published rates. |
| `/link-to-fabric` | Dataverse connector, Link to Fabric or Synapse Link; Link to Fabric prerequisites, tables and change tracking, finance and operations tables, Dataverse storage impact, security in Fabric. |
| `/fabric-iq-design` | Where Fabric IQ fits in Microsoft IQ (with Work IQ, Foundry IQ and Web IQ), choosing among semantic models, ontology, semantic views, graph and planning, generating an ontology from a semantic model, security and tenant settings, with preview and generally available status per item. |
| `/data-agent-design` | Fabric data agents: fit, prerequisites, sources and tables, instructions and example queries, least privilege sharing, publishing to Microsoft 365 Copilot, Copilot Studio, Microsoft Foundry and MCP clients, evaluation with the SDK, ALM and capacity impact. |
| `/operations-agent-design` | Real-Time Intelligence operations agents (preview): Activator or agent, playbook and rules (state versus transition conditions), actions with approval before autonomy, delegated identity, outbound access protection and consumption. |
| `/semantic-model-standards` | Star schema, storage mode, date table, relationships, DAX hygiene, row-level security, naming, ALM, report performance and accessibility, with a review checklist. |

Agent: `model-reviewer` (read-only review of Power BI Project files against the standards).

## Builds on

Listed in [upstream.json](upstream.json): Microsoft's `skills-for-fabric` plugins (fabric-skills, powerbi-authoring), the `dataverse` plugin, and the Microsoft Learn, Fabric Core, Power BI Authoring, Fabric IQ, Fabric data agent and ontology MCP servers.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install fabric-powerbi-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install fabric-powerbi-architect@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/skills-for-fabric
/plugin install fabric-skills@fabric-collection
/plugin install powerbi-authoring@fabric-collection
/plugin marketplace add microsoft/Dataverse-skills
/plugin install dataverse@dataverse-skills
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `fabric-core-mcp`: [learn.microsoft.com/rest/api/fabric/articles/mcp-servers/fabric-mcp-servers-list](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/fabric-mcp-servers-list)
- `powerbi-authoring-mcp`: [@microsoft/powerbi-modeling-mcp](https://www.npmjs.com/package/@microsoft/powerbi-modeling-mcp) (npm)
- `fabric-iq-mcp`: [learn.microsoft.com/fabric/iq/connectors/fabric-iq-mcp](https://learn.microsoft.com/fabric/iq/connectors/fabric-iq-mcp)
- `fabric-data-agent-mcp`: [learn.microsoft.com/fabric/data-science/data-agent-mcp-server](https://learn.microsoft.com/fabric/data-science/data-agent-mcp-server)
- `fabric-iq-ontology-mcp`: [learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-mcp-server](https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-mcp-server)
<!-- /companions -->

## Try it

- "12 report creators and 400 viewers. Pro for everyone, or a capacity? Here are our quoted prices."
- "We want sales and service data from Dynamics 365 in Fabric. What do we need before we turn on Link to Fabric?"
- "Can we include finance and operations tables in the same link?"
- "Review this Power BI Project folder against your standards."
- "Direct Lake, import or DirectQuery for a model on our Dataverse data?"
- "Do we need an ontology on top of our sales semantic model so Copilot understands Customer and Case?"
- "Design a data agent for sales managers in Teams. What permissions do they need on the semantic model?"
- "Watch freezer temperatures in our eventhouse and open a maintenance ticket when one drifts. Activator or an operations agent?"
- "600 data agent questions a day and two operations agents: will an F32 cope?"

## Evals

Graded test prompts for every skill are in [`evals/fabric-powerbi-architect/`](../../evals/fabric-powerbi-architect).

## License

MIT.
