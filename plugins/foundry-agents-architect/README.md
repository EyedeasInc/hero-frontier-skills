# Foundry agents architect

AI skills that help you decide how to build pro-code AI apps and agents on Microsoft Foundry, what they will cost, and how to run them safely, before anyone provisions a resource. The plugin runs a structured assessment, selects models and deployment types, designs Foundry projects with private networking, keyless auth and least-privilege roles, designs retrieval with Foundry IQ and agents on Foundry Agent Service, writes evaluation, red teaming, guardrail and operations plans, structures costs without guessing rates, records decisions, and then hands build work to Microsoft's `azure-skills` plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Ronald Bosma](https://ronaldbosma.github.io/blog/2026/03/02/github-actions-workflow-for-azure-developer-cli-azd-templates/) (Microsoft MVP): Running `azd` in GitHub Actions.
- [Bart Wullems](https://bartwullems.blogspot.com/2026/04/microsoft-agent-frameworkbuilding-multi.html) (Microsoft MVP): Choosing an agent versus a deterministic workflow, and preferring plain functions where no reasoning is needed.
- [Elliot Margot](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/) (Witivio): When Microsoft Foundry is the right platform versus Copilot Studio or Agent Builder.
- [Pamela Fox](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/doing-rag-vector-search-is-not-enough/4161073) (Microsoft; Tech Community author Pamela_Fox): Why vector search alone is not enough for RAG.
- [rgarofalo](https://techcommunity.microsoft.com/blog/azurearchitectureblog/your-private-endpoint-does-not-cover-agent-egress-locking-down-azure-ai-foundry-/4547864) (Microsoft; Tech Community author): Field lessons on locking down Foundry.
- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and a date.
- **It checks platform fit first.** If a maker-led Copilot Studio agent would do, it says so before designing on Foundry.
- **It tracks what changes.** Preview flags and dated changes (classic agents retire March 31, 2027; the workflow designer is unsupported after December 1, 2026) are part of every design and ADR.
- **It never guesses a rate.** A bundled script turns token and resource assumptions into monthly quantities and marks every line that needs an Azure pricing calculator run or a quote.
- **It decides; Microsoft builds.** Each part of the design names the `azure-skills` skill and sub-skill that builds it.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Discovery interview with a decision log kept across sessions; platform fit check; never fills gaps with guesses. |
| `/model-selection` | Models per task (LLM, small, reasoning, multimodal, speech, embeddings), model router and routing mode, deployment type from residency and traffic, quota, PTU, lifecycle risk. |
| `/foundry-infrastructure` | Resource and project layout, basic or standard agent setup, inbound and egress network isolation, keyless auth, Foundry roles, agent identity, templates. |
| `/retrieval-design` | Foundry IQ knowledge bases and agentic retrieval or classic hybrid RAG, knowledge sources, Content Understanding ingestion, permission trimming, retrieval metrics. |
| `/agent-design` | Agent runtime, agent cards, tools and toolboxes, memory, single or multi-agent patterns, A2A, approvals and autonomy, migration from classic agents. |
| `/evaluation-plan` | Metrics and thresholds, built-in, composite and custom evaluators, datasets, CI gates, production evaluation, AI red teaming. |
| `/observability-and-operations` | Tracing, monitoring and alerts, audit, cost views, runbook, CI/CD with azd and gradual rollout. |
| `/responsible-ai-controls` | Guardrails at four intervention points, Prompt Shields, indirect prompt injection defenses, egress controls, data protection, evidence for governance. |
| `/cost-estimate` | Script-backed cost structure with token volumes, quote-needed lines and the levers that reduce cost. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences, preview and lifecycle risk, and Learn sources. |
| `/build-handoff` | Build order and briefs for Microsoft's `azure-skills` plugins, with `hypervelocity-engineer` for the delivery workflow of code the team writes, and hand offs to `copilot-agents-architect`, `ai-governance-architect` and `fabric-powerbi-architect`. |

Agents: `architecture-reviewer` (read-only second opinion on a design) and `evaluation-analyst` (judges evaluation and red teaming results against the plan).

## Builds on

Microsoft's plugins, MCP servers and tools, with the versions this plugin was tested against, are listed in [upstream.json](upstream.json): the `azure-skills` family (azure with the microsoft-foundry skill, foundry-iq-skills, azure-cost, azure-observability), the Foundry MCP Server, the Azure MCP Server and the Microsoft Learn MCP server, plus the ai-agent-evals GitHub Action, PyRIT and the foundry-samples templates. Coverage is checked against the public AI-103 study guide ([references/ai-103-coverage.md](references/ai-103-coverage.md)).

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install foundry-agents-architect@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/azure-skills
/plugin install azure@azure-skills
/plugin install foundry-iq-skills@azure-skills
/plugin install azure-cost@azure-skills
/plugin install azure-observability@azure-skills
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `foundry-mcp`: [mcp.ai.azure.com](https://mcp.ai.azure.com)
- `azure-mcp`: [@azure/mcp](https://www.npmjs.com/package/@azure/mcp) (npm)

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install fabric-powerbi-architect@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Run an assessment for a claims assistant that reads scanned forms, answers adjusters from our policy library and drafts letters for approval."
- "Our developers want a multi-agent system on Foundry. Do we need one, and which runtime?"
- "Prompts must stay in the EU and the endpoint must be private, including what the agent calls out to. Design the infrastructure."
- "We use the Connected Agents tool in classic agents. What replaces it and by when?"
- "Design retrieval over SharePoint and Blob content where users only see documents they already can."
- "Write the evaluation plan and the CI gate for the agent, and include red teaming."
- "Which guardrails do we need for an agent that reads customer emails and can issue refunds?"
- "Estimate monthly cost for 40,000 conversations, three model calls each, a hosted orchestrator and a Foundry IQ knowledge base."
- "The design is approved. Write the build briefs and tell me which Microsoft skill to run for each part."

## Evals

Graded test prompts for every skill are in [`evals/foundry-agents-architect/`](../../evals/foundry-agents-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
