# Dynamics 365 Sales architect

AI skills that help you decide how to serve a sales organization with Dynamics 365 Sales before anyone assigns a license: which tier each persona needs, whether Sales Hub, a custom model-driven app or a custom Power Apps CRM fits, what it costs, how the data model, processes and security should look, how it connects to Outlook, Teams, the ERP, marketing and LinkedIn, and where Copilot, the Sales agent and the autonomous sales agents earn their Copilot Credits. Then it hands build work to Microsoft's official plugins and writes checklists for what only the product can configure.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Tim Leung](https://powerappsguide.com/blog/post/licensing-what-are-dataverse-restricted-tables): Why restricted tables exist.
- [Jukka Niiranen](https://licensing.guide/copilot-credits-are-changing-the-licensing-conversation/): Microsoft's shift from per-seat licensing to consumption through Copilot Credits, why credit spend is hard to forecast for knowledge work.
- [Riccardo Gregori](https://dev.to/_neronotte/record-ownership-across-business-units-under-the-hood-2l15): Record ownership across business units and the settings that change it.
- [Amey Holden](https://www.ameyholden.com/articles/sync-text-message-sms-stop-start-consent-customer-insights-journeys): Keeping text message consent in sync in Customer Insights Journeys.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and a date.
- **It never guesses a price.** Sales seats use the US list prices from Microsoft's Sales pricing page, labelled with Microsoft's caveat, and your quote always overrides them; prices Microsoft does not publish say "quote needed" until you supply a quote. Power Apps and Copilot Credit prices come from Learn with the date checked.
- **It knows what each tier really includes.** Forecasting, sequences, predictive scoring, conversation intelligence, relationship insights and Sales agent access are checked per persona, along with Team Members limits and restricted tables.
- **It tracks deprecations.** The Sales Close Agent, the Sales Hub Dialer, playbooks, forecast snapshots, outbound marketing and other retired paths are flagged with dates and replacements.

## AI skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery for a sales organization, a few questions at a time, with a decision log kept across sessions. Never fills gaps with guesses. |
| `/solution-fit` | License per persona (Professional, Enterprise, Premium, Relationship Sales, Team Members, Power Apps), Sales Hub versus custom apps, Dynamics 365 Sales versus a custom Power Apps CRM. |
| `/licensing-estimate` | Seats, LinkedIn, Copilot Credits for agents with included credits, a custom build comparison, and the rules that change the bill. |
| `/data-model-and-process` | Standard tables extended not duplicated, business process flows within limits, forecasting and sequences, business units, teams, hierarchy and column security. |
| `/integration-patterns` | Server-side synchronization and Outlook, Teams dialer and conversation intelligence, Business Central or dual-write, Customer Insights Journeys and Data, LinkedIn Sales Navigator. |
| `/copilot-and-agents` | Copilot in Dynamics 365 Sales, the Sales agent, the Sales Qualification and Opportunity agents, the Sales MCP server and custom agents, with prerequisites, consent, credits and a rollout plan. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences and Microsoft Learn sources. |
| `/build-handoff` | Build order, briefs for Microsoft's plugins, and configuration checklists for Sales settings, with `hypervelocity-engineer` for the delivery workflow when the build is in code. |

Agents: `architecture-reviewer` (read-only second opinion on a design) and `licensing-analyst` (calculator plus licensing rule checks).

## Builds on

Listed with tested versions in [upstream.json](upstream.json): Microsoft's `dataverse`, `model-apps` and `power-automate` plugins, `skills-for-copilot-studio`, `copilot-studio-plugin`, the Copilot Studio MCP server, the Dynamics 365 Sales MCP server, the Dataverse MCP server and the Microsoft Learn MCP server, plus the `power-platform-architect` and `fabric-powerbi-architect` plugins in this marketplace for environments, governance and reporting.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install d365-sales-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install d365-sales-architect@hero-frontier-skills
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
/plugin install power-automate@power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
/plugin marketplace add microsoft/copilot-studio-plugin
/plugin install mcs-assistant@copilot-studio-plugin
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `dynamics-365-sales-mcp`: [learn.microsoft.com/dynamics365/sales/model-context-protocol-sales-overview](https://learn.microsoft.com/dynamics365/sales/model-context-protocol-sales-overview)
- `dataverse-mcp`: [learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp)
- `copilot-studio-mcp`: [@microsoft/copilot-studio-mcp](https://www.npmjs.com/package/@microsoft/copilot-studio-mcp) (npm)

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install fabric-powerbi-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Start a Dynamics 365 Sales assessment for Contoso: 60 sellers moving off spreadsheets, an ERP on Business Central, and marketing in Customer Insights Journeys."
- "Here are our workshop notes. Pre-fill the assessment and list what is still open."
- "Sales Professional or Enterprise for 25 partner managers who need forecasting?"
- "Should we build our own CRM on Power Apps instead of buying Sales? Compare three years."
- "Estimate licensing: 40 account executives on Premium, 25 inside sales on Enterprise, 15 support staff, and the Sales Qualification Agent on 3,000 leads a month."
- "Design business units for three regions with a shared inside sales team."
- "How should quotes and prices flow between Sales and Supply Chain Management?"
- "Should our sellers use Copilot in Dynamics 365 Sales or the Sales agent? Half of them have Microsoft 365 Copilot."
- "Write an ADR for running the Sales Qualification Agent in research only mode."
- "The design is approved. Write the build briefs and the configuration checklists."

## Evals

Graded test prompts for every skill are in [`evals/d365-sales-architect/`](../../evals/d365-sales-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
