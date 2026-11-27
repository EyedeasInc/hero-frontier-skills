# Hypervelocity engineer

AI skills for delivering software with GitHub Copilot on the Microsoft stack, safely and measurably. The plugin checks whether your team, repositories and policies are ready, sets up Copilot plans, cost controls, content exclusion and MCP allowlists, organizes repository context, runs changes through the Research, Plan, Implement, Review workflow with human gates, puts guardrails on Copilot cloud agent, defines quality gates, and measures impact on delivery rather than usage. For Power Platform, it is the code delivery partner for an architect's build handoff: code apps, PCF components and Dataverse plug-ins built with Microsoft's own plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft or GitHub product. Grounded in GitHub Docs and Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [HVE Core](https://github.com/microsoft/hve-core) (Microsoft ISE): The Research, Plan, Implement, Review and Follow-up lifecycle.
- [Power Platform skills](https://github.com/microsoft/power-platform-skills) (Microsoft): The build tooling that Power Platform code handoffs go to.
- [Dataverse skills](https://github.com/microsoft/Dataverse-skills) (Microsoft): The build tooling that Dataverse code handoffs go to.
- [Arindam Choudhury](https://pnp.github.io/blog/post/microsoft-hve-core-governed-agentic-engineering/): An independent practitioner review of HVE Core.
- [Jonathan Peppers](https://devblogs.microsoft.com/dotnet/maui-team-copilot-tips/): Running the coding agent on a large repository.
- [Eldrick Wega](https://devblogs.microsoft.com/all-things-azure/measuring-actual-ai-impact-for-engineering-with-apache-devlake/): Usage metrics show adoption, not impact.
- [Tomas Prokop](https://sessionize.com/prokopus) (Microsoft MVP, Business Applications; co-founder of NETWORG): Behavior-level UI testing with AI.
- [TALXIS DevKit CLI](https://github.com/TALXIS/tools-cli) (NETWORG; main contributor Tomas Prokop): Local-first Dataverse scaffolding for coding agents, as optional tooling to evaluate.
- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## Built on HVE Core

[HVE Core](https://github.com/microsoft/hve-core) is Microsoft's open source agentic SDLC framework for GitHub Copilot (MIT). This plugin installs alongside it and treats it as the engine: the `RPI Agent` and `/rpi-research`, `/rpi-plan`, `/rpi-implement`, `/rpi-review` and related skills run the work; the `Code Review`, `Security Reviewer` and `Dependency Reviewer` agents review it; `/hve-builder` authors Copilot customizations. This plugin adds what sits around them: readiness and decision logs, plan and policy choices, cost from GitHub published prices, gate ownership, cloud agent guardrails, measurement and Power Platform specifics. See [references/hve-core-map.md](references/hve-core-map.md) for the full map.

```bash
copilot plugin marketplace add microsoft/hve-core
copilot plugin install hve-core@hve-core
```

## What makes it different

- **It refuses to guess.** The readiness assessment keeps a decision log where every statement is a decision, assumption, constraint, open item or observed evidence, with an owner and date.
- **It never quotes prices from memory.** A bundled calculator reads GitHub published Copilot prices and AI credit allowances with the date checked, and marks an estimate incomplete until credit use comes from real usage data or a pilot.
- **People keep the judgment.** Every gate has a named human owner, and nothing here removes human approval or the cloud agent's built-in protections without a recorded decision.

## Skills

| Skill | What it does |
|---|---|
| `/readiness-assessment` | Interview across people, plans and policies, repositories, delivery pipeline, data handling and measurement, with a decision log and a verdict per track. |
| `/copilot-setup` | Plans per group, seat and AI credit estimate, budgets and the paid usage policy, feature and model policies, content exclusion and its limits, MCP allowlists. |
| `/repo-context` | `copilot-instructions.md`, path instructions, `AGENTS.md`, custom agents, skills, the prompt file deprecation path and the HVE Core install route. |
| `/research-plan-implement` | When to use RPI, which autonomy mode, gates with owners, and where phase artifacts live, mapped to HVE Core's RPI skills. |
| `/coding-agent-workflows` | Copilot cloud agent from agent ready issues to reviewed pull requests, setup steps, firewall, protections and audit. |
| `/quality-gates` | Tests, code scanning, secret scanning, dependency review, Copilot code review settings and required human approval. |
| `/measure-impact` | Baseline, GitHub usage metrics joined with delivery outcomes, adoption tiers, and the vanity metrics to avoid. |
| `/power-platform-code-handoff` | Code apps, PCF and Dataverse plug-ins with Microsoft's plugins, credentials kept out of agent sessions, and the ALM path. |

Agents: `readiness-analyst` (read-only evidence and gap analysis) and `delivery-reviewer` (read-only review of a plan or pull request against the gates).

## Builds on

Listed with tested versions in [upstream.json](upstream.json): HVE Core 3.2.2 (commit `b4c08a5`), Microsoft's `code-apps-preview`, `pcf`, `model-apps` and `canvas-apps` plugins, the `dataverse` plugin, the Microsoft Learn, GitHub and Dataverse MCP servers, and the `power-platform-architect` plugin in this marketplace for upstream architecture decisions. Coverage was checked against the public GH-300 GitHub Copilot study guide ([references/gh-300-coverage.md](references/gh-300-coverage.md)).

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install hypervelocity-engineer@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install code-apps-preview@power-platform-skills
/plugin install pcf@power-platform-skills
/plugin install model-apps@power-platform-skills
/plugin install canvas-apps@power-platform-skills
/plugin marketplace add microsoft/Dataverse-skills
/plugin install dataverse@dataverse-skills
```

No Claude Code marketplace entry is confirmed for these, so follow each project's own setup:

- `hve-core`: [microsoft/hve-core](https://github.com/microsoft/hve-core)

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `github-mcp-server`: [github/github-mcp-server](https://github.com/github/github-mcp-server)
- `dataverse-mcp`: `<envUrl>/api/mcp`

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "We have 90 developers on Copilot Business and want to switch on the cloud agent. Are we ready? Here are our five main repositories."
- "Estimate Copilot for 80 developers on Business and 12 platform engineers on Enterprise. Usage export attached."
- "Our finance sheet still counts premium requests. Is that still how Copilot Business is billed?"
- "Write the copilot-instructions and path instructions for this repo, and tell me which surfaces read each file."
- "This change touches our API contract and the database. Walk me through RPI with HVE Core and tell me who owns each gate."
- "Copilot opened a pull request from an issue. What must happen before we merge it?"
- "Set the quality gates for our payments repo, including Copilot code review."
- "Leadership wants proof Copilot is working. What do we measure, and what should we stop reporting?"
- "The Power Platform architect handed us briefs for a code app, two PCF controls and a plug-in. Plan the build with Copilot."

## Evals

Graded test prompts for every skill are in [`evals/hypervelocity-engineer/`](../../evals/hypervelocity-engineer).

## License

MIT. HVE Core is MIT licensed by Microsoft and is credited, not copied. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
