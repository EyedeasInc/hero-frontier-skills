# Dynamics 365 Project Operations architect

AI skills that help project-based businesses decide how to deploy Dynamics 365 Project Operations, what it will cost, and how selling, staffing, delivering and billing projects should work, before anyone configures a price list. The plugin runs a structured assessment, chooses the deployment type (Core, integrated with ERP, manufacturing scenarios or the move to the modern architecture, or a lighter product), estimates licensing from Microsoft published prices, designs quote to cash and resource management, records decisions, and hands build work to the product and to Microsoft's official plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Jorge Rodriguez-Torres](https://www.encorebusiness.com/blog/resource-requirements-d365-crm/) (Encore Business Solutions): Walking project managers through generic resources as placeholders.
- [CloudFronts](https://www.cloudfronts.com/blog/resource-management-in-dynamics-365-project-operations/): A practitioner summary of resource types.
- [dynamicscrmgirl](https://dynamicscrmgirl.wordpress.com/2021/08/24/dynamics-365-project-operations-part-5-invoicing/): The invoicing checklist a project manager runs before a proforma.
- [Sandeep Chaudhury](https://community.dynamics.com/blogs/post/?postid=f1850389-e999-4efa-b0da-7bcfc83d2218): An end to end walkthrough of the integrated deployment from lead to invoice.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and date.
- **It never guesses a price.** The calculator uses only prices Microsoft publishes (Project Operations, Copilot Credits) with the date checked, and marks Team Members, Finance, Business Central and attach lines as needing the customer's quote.
- **It decides the deployment first.** Where the ledger, tax and final invoice live drives everything else, so the plugin makes that an explicit, recorded decision and calls out irreversible steps.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery for business model, legal entities and ERP, contracts and billing, pricing, planning, resourcing, time and expense, invoicing and AI, a few questions at a time, with a decision log kept across sessions. |
| `/deployment-fit` | Core versus integrated with ERP versus manufacturing scenarios, the move to the modern architecture, Business Central options, and when Planner premium is enough; scheduling engine limits and environment checks. |
| `/licensing-estimate` | Full Project Operations, Team Members and attach per group, Finance and Business Central users, Copilot Credits for agents, and a license-only custom build comparison. |
| `/quote-to-cash-design` | Quotes, contracts, billing methods, not-to-exceed, pricing dimensions and price lists, time, expense and material capture, approvals and the Approvals Agent, proforma invoicing and what happens after it per deployment. |
| `/resource-management` | Central or hybrid mode, generic resources, requests and proposals, booking statuses, skills, shared resources with Field Service. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences and Microsoft Learn sources. |
| `/build-handoff` | Provisioning, dual-write, configuration and build order, briefs, data migration, and which product area or Microsoft plugin builds each part, with `hypervelocity-engineer` for the delivery workflow when the build is in code. |

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus licensing rule checks).

## Builds on

Microsoft's official plugins, MCP servers and services, with tested versions, are listed in [upstream.json](upstream.json): the `dataverse` plugin, `model-apps` and `power-automate` from `power-platform-skills`, `skills-for-copilot-studio`, the Microsoft Learn, Dataverse and Dynamics 365 ERP MCP servers, Copilot in Project Operations and the Time Entry, Approvals and Expense agents. It pairs with `power-platform-architect`, `fabric-powerbi-architect` and `d365-field-service-architect` in this marketplace.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install d365-project-operations-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install d365-project-operations-architect@hero-frontier-skills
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
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `dataverse-mcp`: [learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp)
- `dynamics-365-erp-mcp`: [learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp)

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
/plugin install fabric-powerbi-architect@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Start a Project Operations assessment for a 450 person consulting firm with three legal entities."
- "We invoice from NetSuite. Core or integrated?"
- "We run Finance with Project management and accounting. Should we move to the modern architecture?"
- "We are leaving Project Online. Do we need Project Operations or is Planner premium enough?"
- "Estimate licensing: 35 project managers, 6 resource managers, 400 consultants who only enter time, 5 project accountants in Finance."
- "Design pricing dimensions: rates vary by role, unit and overtime."
- "Central or hybrid resource management for a firm where project managers staff their own small projects?"
- "Write an ADR for using Project Operations Core with our existing ERP."
- "The design is approved. Write the configuration and build plan."

## Evals

Graded test prompts for every skill are in [`evals/d365-project-operations-architect/`](../../evals/d365-project-operations-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
