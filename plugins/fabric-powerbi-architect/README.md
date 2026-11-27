# Fabric and Power BI architect

AI skills for the data and reporting layer under every business application. Microsoft's Fabric and Power BI tooling is strong, so this plugin stays thin and adds the decisions people get wrong: how big a capacity to buy and how to license creators and viewers, how to get Dataverse and Dynamics 365 data into Fabric, and what a good semantic model and report look like.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are credited in [references/community-credits.md](references/community-credits.md).

## Skills

| Skill | What it does |
|---|---|
| `/capacity-licensing` | F SKU sizing method (estimate, measure, monitor), the F64 viewer threshold, Pro versus PPU versus capacity, guardrails. A script ranks licensing strategies from quoted prices. |
| `/link-to-fabric` | Dataverse connector, Link to Fabric or Synapse Link; Link to Fabric prerequisites, tables and change tracking, finance and operations tables, Dataverse storage impact, security in Fabric. |
| `/semantic-model-standards` | Star schema, storage mode, date table, relationships, DAX hygiene, row-level security, naming, ALM, report performance and accessibility, with a review checklist. |

Agent: `model-reviewer` (read-only review of Power BI Project files against the standards).

## Builds on

Listed in [upstream.json](upstream.json): Microsoft's `skills-for-fabric` plugins (fabric-skills, powerbi-authoring), the `dataverse` plugin, and the Microsoft Learn, Fabric Core, Power BI Authoring and Fabric IQ MCP servers.

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-skills
/plugin install fabric-powerbi-architect@hero-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-skills
copilot plugin install fabric-powerbi-architect@hero-skills
```

## Try it

- "12 report creators and 400 viewers. Pro for everyone, or a capacity? Here are our quoted prices."
- "We want sales and service data from Dynamics 365 in Fabric. What do we need before we turn on Link to Fabric?"
- "Can we include finance and operations tables in the same link?"
- "Review this Power BI Project folder against your standards."
- "Direct Lake, import or DirectQuery for a model on our Dataverse data?"

## Evals

Graded test prompts for every skill are in [`evals/fabric-powerbi-architect/`](../../evals/fabric-powerbi-architect).

## License

MIT.
