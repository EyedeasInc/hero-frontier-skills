# Dynamics 365 Human Resources architect

AI skills that help you decide whether and how to use Dynamics 365 Human Resources, what it will cost, how hire to retire processes and payroll integration should work, and how sensitive HR data stays protected, before anyone opens Feature management. The plugin runs a structured assessment, compares Human Resources with the Human Resources module in Finance and with a custom Power Apps build, estimates licensing from Microsoft's published prices, designs processes, integrations, security and privacy, records decisions, and hands build work to Microsoft's official plugins and shared infrastructure decisions to the Finance and Operations architect.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Parag Chapre](https://www.paragchapre.com/dynamics-365-human-resources-in-2026/) (Microsoft MVP, Dynamics 365 Finance and Operations, Human Resources and Power Platform, as stated in his author bio): Treating Human Resources as the hub for recruiting, onboarding and employee experience, and checking each new capability.
- [Nour Othman](https://www.nourothman.com/post/positions-in-dynamics-365-hr): Jobs as templates for positions.
- [André Arnaud de Calavon](https://dynamicspedia.com/2020/07/about-the-private-location-security-in-finance-operations-and-human-resources/): Private location security.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It works on today's product.** Human Resources runs on the finance and operations apps infrastructure; the standalone infrastructure is retired. Deprecations, retirement dates and preview features are tracked with Learn sources in [references/product-facts.md](references/product-facts.md).
- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and a date. Country rules always need the customer's source.
- **It never quotes prices from memory.** A bundled calculator reads Microsoft's published prices with the date they were checked, and says which lines need a customer quote.
- **It treats HR data as the most sensitive data in the company.** Security roles, private contact data, hidden balances, data subject requests, retention, and every place HR data leaves Human Resources (Dataverse, payroll providers, careers sites, Teams, agents) are reviewed.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery, a few questions at a time, with a decision log kept across sessions. Never fills gaps with guesses. |
| `/solution-fit` | Human Resources in its own environment or the Finance environment, the Human Resources module in Finance, a custom Power Apps build, or Human Resources plus extensions; fit gap with GA, preview and retired status. |
| `/licensing-estimate` | Full, self service, attach and Team Members licenses per persona, Recruiting add-on extras, Copilot Credits for HR agents and ERP MCP tool calls, and the rules that change the bill. |
| `/process-design` | Hire to retire on Microsoft's business process areas: positions, recruiting and onboarding, leave and absence, compensation and benefits, performance and growth, offboarding, with a configuration workbook. |
| `/payroll-and-integrations` | Third party payroll through the payroll integration API, Finance postings, virtual tables versus dual-write, Project Operations, recruiting and LinkedIn, Teams, agents and the Dynamics 365 ERP MCP server. |
| `/security-and-privacy` | Data classification, roles and separation of duties, private location security, sensitive data logging, boundary review, data subject requests and retention. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences and Microsoft Learn sources. |
| `/build-handoff` | Build order, configuration and extension briefs, and the shared decision brief for the Finance and Operations architect, with `hypervelocity-engineer` for the delivery workflow when the build is in code. |

Agents: `hr-architecture-reviewer` (read-only second opinion with a privacy focus) and `hr-licensing-analyst` (calculator plus licensing rule checks).

## Builds on

Microsoft's official plugins and MCP servers, with the versions this plugin was tested against, are listed in [upstream.json](upstream.json): the `dataverse` plugin (including `dv-connect` and `erp-xpp`), `model-apps`, `canvas-apps`, `power-automate` and `power-pages` from `power-platform-skills`, `skills-for-copilot-studio`, the Dynamics 365 ERP MCP server and the Microsoft Learn MCP server. It hands Power Platform depth to `power-platform-architect` and analytics to `fabric-powerbi-architect` in this marketplace.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install d365-human-resources-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install d365-human-resources-architect@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/Dataverse-skills
/plugin install dataverse@dataverse-skills
/plugin marketplace add microsoft/power-platform-skills
/plugin install model-apps@power-platform-skills
/plugin install canvas-apps@power-platform-skills
/plugin install power-automate@power-platform-skills
/plugin install power-pages@power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `dynamics-365-erp-mcp`: [learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp)

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install fabric-powerbi-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
/plugin install d365-finance-operations-architect@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Run an HR assessment for Contoso: 2,600 people in three countries, Finance is live on finance and operations, payroll is outsourced."
- "Here is our HR workshop transcript. Pre-fill the assessment and list what is still open."
- "Should we use Dynamics 365 Human Resources or build our HR processes in Power Apps? We have 180 employees."
- "Estimate licensing: 14 HR staff, 4 payroll accountants who already have Finance, 2,300 employees and 280 managers on self service, the Recruiting add-on, and an Ask HR agent with 3,000 conversations a month."
- "Design the leave and absence process for two countries with different accrual rules."
- "How do we connect our payroll provider? It needs worker, position and compensation data every pay period."
- "Can a Copilot Studio agent read leave balances without seeing salaries?"
- "We came from standalone Human Resources. Which integrations broke in the merge?"
- "Write the shared decisions we need from the Finance and Operations architect."

## Evals

Graded test prompts for every skill are in [`evals/d365-human-resources-architect/`](../../evals/d365-human-resources-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
