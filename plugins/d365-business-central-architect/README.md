# Dynamics 365 Business Central architect

AI skills that help you decide whether Business Central online fits, what it will cost, and how to keep it updatable, before anyone signs a statement of work. The plugin runs a structured assessment, checks Business Central against Finance and Operations signals, lays out editions, environments and companies, estimates licensing from published Microsoft figures, sets extension and AL upgrade discipline, designs integrations, data migration and agents, records decisions, and hands build work to the partner and to Microsoft's tools.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Stefano Demiliani](https://demiliani.com/2025/07/22/dynamics-365-business-central-checking-for-breaking-changes-on-obsoleted-internal-and-onprem-objects/) (MVP): AppSourceCop breaking change checks, maintenance windows and security for AI agents.
- [Freddy Kristiansen](https://freddysblog.com/2022/05/06/deployment-strategies-and-al-go-for-github/): A per-tenant extension environment chain that ends in approved production deployments.
- [Arend-Jan Kauffmann](https://www.kauffmann.nl/2024/08/22/custom-apis-and-schemaversion-2-0/): Custom API schema version 2.0 pitfalls and designing agents as AL extensions.
- [Yun Zhu](https://yzhums.com/77607/) (MVP): The API Overview page, configuration package cautions and license checks.
- [Eric Wauters (waldo)](https://waldo.be/2026/02/24/troubleshooting-series-ep5-telemetry/): Telemetry as the evidence for online troubleshooting, and Fabric mirroring for reporting.
- [Dmitry Katson](https://katson.com/spec-driven-development-the-way-to-build-apps-with-agents/) (MVP): Spec first development with coding agents.
- [AL-Go for GitHub](https://github.com/microsoft/AL-Go) (Microsoft): AL-Go-PTE and AL-Go-AppSource templates, continuous deployment to sandboxes and manual deployment to production.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and a date.
- **It is honest about fit.** It names the signals that point to Finance and Operations and hands off instead of stretching Business Central.
- **It never quotes prices from memory.** A bundled calculator uses Learn prices and the labelled US list prices from Microsoft's Business Central pricing page (the CSP quote overrides them), and asks for the CSP quote for everything Microsoft does not publish.
- **It plans for the update calendar.** Every extension, integration and migration decision is checked against the April and October major updates and Microsoft's published deprecations.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery interview, a few questions at a time, with a decision log kept across sessions. Never fills gaps with guesses. |
| `/solution-fit` | Business Central or a Finance and Operations assessment, Essentials or Premium per company, environment and company topology, update windows and the admin center operating model. |
| `/licensing-estimate` | Essentials, Premium, Team Member and Device licenses, External Accountant and Microsoft 365 access, environments, database capacity, agent Copilot Credits, Power Platform and Power BI lines. |
| `/extension-strategy` | Configuration, standard features, AppSource or per-tenant extension per gap; AL upgrade discipline, analyzers, preview testing, AL-Go for GitHub and AI agent tools for AL. |
| `/integration-patterns` | APIs v2.0, custom APIs, webhooks, Power Platform connector, Dataverse synchronization and virtual tables, Dynamics 365 Sales, MCP server, Fabric mirroring, sized against API limits. |
| `/data-migration` | Supported paths from Business Central on-premises, GP, SL, NAV, QuickBooks and other systems; scope and history; rehearsals, reconciliation and cut-over. |
| `/copilot-and-agents` | Included Copilot features versus billable agents (Sales Order, Payables, Expense), credit estimates, billing setup, permissions and review, MCP server and custom agents. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences and Microsoft Learn sources. |
| `/build-handoff` | Build order, work packages and briefs for the partner and Microsoft's tools, with `hypervelocity-engineer` for the delivery workflow when the build is in code. |

Agents: `architecture-reviewer` (read-only second opinion on a design) and `licensing-analyst` (calculator plus licensing rule checks, and CSP quote comparison).

## Builds on

Microsoft tooling and MCP servers, with the versions this plugin was tested against, are listed in [upstream.json](upstream.json): the AL Language extension with the AL MCP server and AL agent tools, AL-Go for GitHub, Microsoft's `dataverse`, `power-automate` and `copilot-studio` plugins, the Business Central MCP server and the Microsoft Learn MCP server. Companion plugins in this marketplace: `power-platform-architect`, `fabric-powerbi-architect` and `frontier-engineer`.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install d365-business-central-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install d365-business-central-architect@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/Dataverse-skills
/plugin install dataverse@dataverse-skills
/plugin marketplace add microsoft/power-platform-skills
/plugin install power-automate@power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
```

No Claude Code marketplace entry is confirmed for these, so follow each project's own setup:

- `al-language-extension`: [ms-dynamics-smb.al](https://marketplace.visualstudio.com/items?itemName=ms-dynamics-smb.al) (Visual Studio Code Marketplace)
- `al-go`: [microsoft/AL-Go](https://github.com/microsoft/AL-Go)

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `business-central-mcp`: [mcp.businesscentral.dynamics.com](https://mcp.businesscentral.dynamics.com)
- `al-mcp-server`: `altool launchmcpserver (AL Language extension 17.0 and later)`

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install fabric-powerbi-architect@hero-frontier-skills
/plugin install frontier-engineer@hero-frontier-skills
/plugin install d365-finance-operations-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Run an assessment for a distributor moving from Dynamics GP: two companies in the US and Canada, 18 finance and sales users, a warehouse with four scanners."
- "Here is our RFP. Pre-fill the assessment and list what is still open."
- "We have 14 legal entities in 11 countries, process manufacturing and a shared service center. Is Business Central right?"
- "Estimate licensing: 12 Premium users in the manufacturing company, 30 Team Members for approvals, 3 shop floor devices, two production environments, and the Payables Agent for 500 invoices a month."
- "Should we buy the AppSource app for EDI or build a per-tenant extension?"
- "Our extension failed the October update. What is the process, and what happens if we miss the grace period?"
- "Design the integration with our ecommerce site: 30,000 order lines a day, stock updates every five minutes."
- "Connect Copilot Studio to Business Central so sales reps can check customer balances. What can it write?"
- "Write an ADR for bringing two years of summarized history instead of full detail."

## Evals

Graded test prompts for every skill are in [`evals/d365-business-central-architect/`](../../evals/d365-business-central-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
