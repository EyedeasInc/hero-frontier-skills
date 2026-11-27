# Power Platform architect

AI skills that help you decide what to build on Power Platform, what it will cost, and how to run it safely, before anyone opens a maker portal. The plugin runs a structured assessment, recommends a composed solution across Power Apps, Power Pages, Power Automate, Dataverse and Copilot Studio, estimates licensing from Microsoft list prices, designs environments, ALM and governance, records decisions, and then hands build work to Microsoft's official Power Platform plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Tim Hanewich](https://github.com/github/awesome-copilot/tree/main/skills/power-platform-architect): The idea of a component cheat sheet keyed to user needs.
- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Benedikt Bergmann](https://benediktbergmann.eu/) (MVP): Moving downstream environments to managed solutions.
- [Matthew Devaney](https://www.matthewdevaney.com/power-apps-coding-standards-for-canvas-apps/): Agreeing canvas app coding standards up front.
- [Shane Young](https://sessionize.com/shane-young/) (Microsoft MVP; PowerApps911): Choosing the Power Platform tool by the job.
- [Reza Dorrani](https://sessionize.com/reza) (Microsoft; Principal Program Manager, Power CAT): Choosing the app type from the job.
- [Tomas Prokop](https://sessionize.com/prokopus) (Microsoft MVP, Business Applications; co-founder of NETWORG): How Dataverse import options decide deployment speed.
- [Elliot Margot](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/): Choosing between Agent Builder, Copilot Studio and Microsoft Foundry by owner, channel, logic, support model and growth path.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and a date. Gaps stay open until someone who knows closes them.
- **It never quotes prices from memory.** A bundled calculator reads Microsoft Learn list prices with the date they were checked, and asks for the customer's quote where Learn publishes no price.
- **It decides; Microsoft builds.** Each component in the design names the official Microsoft plugin and skill that builds it.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery interview, a few questions at a time, with a decision log kept across sessions. Never fills gaps with guesses. |
| `/select-components` | Composed recommendation per persona and capability: model-driven, canvas, code app, native mobile, Power Pages, cloud and desktop flows, Dataverse or another system of record, Copilot Studio harness or AI prompts. |
| `/estimate-licensing` | Per user versus pay-as-you-go by user group, Power Automate licenses, Copilot Credits, Dataverse capacity, and the rules that change the bill. |
| `/environment-strategy` | Default environment, routing, environment groups, managed environments and their licensing impact, regions, dev, test and production chains. |
| `/alm-strategy` | Solutions and publishers, managed downstream, connection references and environment variables, Git integration, pipelines versus Azure DevOps versus GitHub Actions, quality gates. |
| `/governance-dlp` | Data policies, advanced connector policies, default environment policy, managed environment controls, AI switches, and the admin center operating model that replaces the CoE Starter Kit. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences and Microsoft Learn sources. |
| `/build-handoff` | Build order and briefs for Microsoft's official plugins, with `hypervelocity-engineer` for the delivery workflow when a component is built in code (code apps, PCF, Dataverse plug-ins). |

Agents: `architecture-reviewer` (read-only second opinion on a design) and `licensing-analyst` (calculator plus licensing rule checks).

## Builds on

Microsoft's official plugins and MCP servers, with the versions this plugin was tested against, are listed in [upstream.json](upstream.json): the `power-platform-skills` family (canvas-apps, code-apps-preview, mobile-app, power-apps-mobile-extension, model-apps, pcf, mcp-apps, power-automate, power-pages, process-intelligence), the `dataverse` plugin, `skills-for-copilot-studio`, `copilot-studio-plugin`, Power CAT's architecture advisor and governance plugins, the Copilot Studio MCP server and the Microsoft Learn MCP server.

Install the Microsoft plugins you need alongside this one:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install dataverse@power-platform-skills
/plugin install model-apps@power-platform-skills
/plugin install power-automate@power-platform-skills
```

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-skills
/plugin install power-platform-architect@hero-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-skills
copilot plugin install power-platform-architect@hero-skills
```

## Try it

- "Run an assessment for a field service app: 120 technicians on phones, a back office of 25, and customers who need to book visits online."
- "Here is the transcript of our discovery workshop. Pre-fill the assessment, and list what is still open."
- "Should the technician app be canvas, model-driven, a code app or a native mobile app? We need offline and photos."
- "Estimate licensing: 300 occasional approvers, 40 active a month, one app; 25 back office users on three apps; a service desk agent with 2,000 conversations a month."
- "We want to turn on managed environments for the default environment. What does that do to licensing?"
- "Pipelines in Power Platform or GitHub Actions? We have a separate test tenant."
- "Design the data policies for the default environment and for a finance environment group."
- "Write an ADR for using Dataverse instead of SharePoint lists."
- "The design is approved. Write the build briefs and tell me which Microsoft plugin to run for each part."

## Evals

Graded test prompts for every skill are in [`evals/power-platform-architect/`](../../evals/power-platform-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
