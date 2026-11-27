# Copilot agents architect

AI skills that help you decide how to use Microsoft 365 Copilot and the agents built for it, before anyone opens Copilot Studio. The plugin runs a structured assessment, picks the lowest rung that meets each need (Copilot as is, a prebuilt agent, Agent Builder, a declarative agent, Copilot Studio, or a custom engine agent), designs the agent and its grounding with Work IQ, estimates Copilot Credits from Microsoft's published rates, plans ALM and adoption, records decisions, and then hands build work to Microsoft's official Copilot Studio, Work IQ and Agents Toolkit plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Elliot Margot](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/): Four questions to answer before picking a tool.
- [Andrew Connell](https://www.andrewconnell.com/articles/microsoft-365-copilot-extensibility-options-declarative-agents-copilot-studio/): Declarative agents as a middle path between Copilot Studio and full pro-code.
- [Daniel Christian](https://www.youtube.com/watch?v=dSXRWb1aTFI): Copilot Studio governance before makers start on the Microsoft Copilot harness.
- [Holger Imbery](https://dev.to/holgerimbery/copilot-studio-licensing-20je) (MVP, Copilot Studio): A practical licensing checklist.
- [Reza Dorrani](https://sessionize.com/reza) (Microsoft; Principal Program Manager, Power CAT): Copilot Studio workflows that separate deterministic blocks from AI blocks.
- [Pia Langenkrans](https://pnp.github.io/maturity-model/practical-scenarios/maturity-model-microsoft365-practical-scenarios-copilot-implementation.html) (MVP): Copilot adoption maturity levels, the warning that a successful pilot can plateau.
- [Microsoft 365 Maturity Model core team (Marc D Anderson, Simon Hudson, Simon Doy, Sharon Weaver, Mats Warnolf)](https://pnp.github.io/maturity-model/practical-scenarios/maturity-model-microsoft365-practical-scenarios-copilot-implementation.html): Copilot adoption maturity levels, the warning that a successful pilot can plateau.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **Low code first, with reasons.** Every recommendation names the requirement that rules out the cheaper rung below it, and states why each other option was rejected.
- **It refuses to invent answers or prices.** The assessment keeps a decision log with owners and dates. The calculator uses Microsoft Learn rates with the date checked, asks for quotes where Learn publishes no price, and labels estimates for usage-billed services.
- **It knows who pays.** It separates interactive use by Microsoft 365 Copilot licensed users from autonomous runs, external channels, computer use and the Microsoft Copilot harness, and checks that every capability works for every user group.
- **It decides; Microsoft builds.** Each design names the official Microsoft plugin and skill that builds it.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Discovery interview a few questions at a time, with a decision log kept across sessions. Never fills gaps with guesses. |
| `/extend-or-build` | Decision tree from Copilot as is to custom engine agent, harness choice, multi-agent check, licensing sanity check. |
| `/declarative-agent-design` | Agent Builder or pro-code declarative agent: instructions, starters, knowledge, actions, licensing fit per user group, distribution, evaluation set. |
| `/copilot-studio-agent-design` | Harness, orchestration, topics including Fallback, tools, agent flows, prompts, computer use, triggers, multi-agent, channels, models and credit drivers. |
| `/knowledge-and-grounding` | Work IQ, SharePoint, Dataverse, Copilot connectors and web: mechanism, owner, freshness, permission trimming, oversharing, cost. |
| `/copilot-credits-estimate` | Credits and cost per agent, pay-as-you-go versus packs, owned capacity and enforcement, Cloud PCs, license break-even. |
| `/adoption-plan` | Outcomes, readiness, sponsor and council, scenarios, pilot and champions, enablement, agent rollout, measurement, 30, 60, 90 days. |
| `/agent-alm` | Environments, solutions, pipelines or code-first, settings that are not solution aware, harness rules, evaluation gates, model upgrades. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences, preview dependencies and Microsoft Learn sources. |
| `/build-handoff` | Build order and briefs for Microsoft's official plugins, and hand offs to the other Hero plugins (`ai-governance-architect`, `foundry-agents-architect`, `power-platform-architect`, `hypervelocity-engineer`). |

Agents: `agent-design-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Builds on

Microsoft's official plugins and MCP servers, with tested versions, are listed in [upstream.json](upstream.json): `skills-for-copilot-studio` (copilot-studio), `copilot-studio-plugin` (mcs-assistant), the `work-iq` plugins (workiq, workiq-productivity, microsoft-365-agents-toolkit), `agent365-skills`, the Copilot Studio MCP server, the Work IQ MCP server and the Microsoft Learn MCP server.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install copilot-agents-architect@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
/plugin marketplace add microsoft/copilot-studio-plugin
/plugin install mcs-assistant@copilot-studio-plugin
/plugin marketplace add microsoft/work-iq
/plugin install workiq@work-iq
/plugin install workiq-productivity@work-iq
/plugin install microsoft-365-agents-toolkit@work-iq
/plugin marketplace add microsoft/agent365-skills
/plugin install agent365@agent365-skills
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `copilot-studio-mcp`: [@microsoft/copilot-studio-mcp](https://www.npmjs.com/package/@microsoft/copilot-studio-mcp) (npm)
- `work-iq-mcp`: [learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/mcp/overview](https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/mcp/overview)
- `workiq-local-mcp`: [@microsoft/workiq](https://www.npmjs.com/package/@microsoft/workiq) (npm)

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
/plugin install d365-sales-architect@hero-frontier-skills
/plugin install d365-customer-service-architect@hero-frontier-skills
/plugin install d365-field-service-architect@hero-frontier-skills
/plugin install d365-project-operations-architect@hero-frontier-skills
/plugin install d365-finance-operations-architect@hero-frontier-skills
/plugin install d365-human-resources-architect@hero-frontier-skills
/plugin install d365-business-central-architect@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Run an assessment: HR wants an agent that answers policy questions for 4,000 staff, 600 of whom have Microsoft 365 Copilot."
- "Should this be Agent Builder, a declarative agent or Copilot Studio? It needs to create tickets in ServiceNow."
- "Design a Copilot Studio agent for invoice intake that runs when an email arrives and enters data in a supplier portal with no API."
- "Which knowledge sources should the sales agent use, and will Copilot Chat users be able to use it?"
- "Estimate Copilot Credits: a website agent with 9,000 conversations a month and an autonomous agent with 1,500 runs."
- "Standard harness or Microsoft Copilot harness for account planning across CRM, email and large spreadsheets?"
- "Plan the rollout and adoption for Microsoft 365 Copilot and our first three agents."
- "How do we move our Copilot Studio agent from development to production with tests?"
- "Write an ADR for using pay-as-you-go instead of capacity packs."

## Evals

Graded test prompts for every skill are in [`evals/copilot-agents-architect/`](../../evals/copilot-agents-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
