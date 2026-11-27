# Dynamics 365 finance and operations architect

AI skills that help you decide what to implement on Dynamics 365 Finance, Supply Chain Management, Commerce and Project Operations integrated with ERP, what it will cost, and how to run it, before anyone writes a line of X++. The plugin runs a structured assessment, checks whether finance and operations is the right ERP at all, estimates base and attach licensing with compute and capacity, designs environments and ALM for the Power Platform admin center era, sets the extension, integration, migration and agent strategy, records decisions, and then hands build work to Microsoft's official tooling.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Adrià Ariste Santacreu](https://ariste.info/2026/11/lcs-ppac-migration/): Practical sequencing for moving environments from Lifecycle Services to the Power Platform admin center.
- [Alex Meyer](https://alexdmeyer.com/2021/01/25/current-state-of-d365fo-user-licensing/) (MVP): How the license requirement is derived from security objects.
- [Tayfun Sertan Yaman](https://devblog.sertanyaman.com/2020/08/21/how-to-integrate-with-d365-for-finance-and-operations/): A practitioner comparison of integration options.
- [Denis Trunin](https://denistrunin.com/integration-services/): Service-based integration design.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and a date.
- **It never quotes prices from memory.** The calculator uses the US list prices from Microsoft's product pricing pages, labelled as informational, lets the customer's quote override them, and marks the total incomplete until attach, Team Members and other unpublished prices are known.
- **It knows the dates.** The Lifecycle Services project freeze, the one-way move to the Power Platform admin center, Export to Data Lake stopping on November 30, 2026, the retired static ERP MCP server and the service update rules are built into the advice, each linked to Learn.
- **It decides; Microsoft builds.** X++ work goes to the `erp-xpp` AI skill in Microsoft's `dataverse` plugin; agents use the Dynamics 365 ERP MCP server.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery across legal entities, processes, users and roles, estate, environments, extensions, integrations, migration and agents, with a decision log kept across sessions. |
| `/solution-fit` | Finance and operations versus Business Central or Project Operations Core, apps and Premium editions, Commerce touchpoints, Project Operations deployment type, and where Power Platform should carry a gap instead of X++. |
| `/licensing-estimate` | Base and attach per persona, Team Members and Operations - Activity, Commerce add-ons, Power Platform Requests and the AOS ceiling, operations database capacity, and Copilot Credits for ERP MCP agents. |
| `/environment-and-alm` | Admin center or Lifecycle Services, topology, unified developer environments, unified packages and pipelines, copies and backups, service updates, and a safe LCS migration sequence. |
| `/extensibility-strategy` | The customization ladder, Chain of Command and extension rules, package and model planning, AX 2012 customizations, AI tools in X++, and an extension review checklist. |
| `/integration-patterns` | Dual-write, virtual tables, OData, custom services, DMF, business and data events, Fabric link and Synapse Link, middleware, with deprecated paths flagged. |
| `/data-migration` | Configuration versus migrated data, history, DMF tooling and performance, rehearsals, cutover and AX 2012 upgrade. |
| `/copilot-and-agents` | Copilot features, prebuilt agents, custom agents on the Dynamics 365 ERP MCP server, identities and roles, and Copilot Credit cost by client. |
| `/architecture-decision-record` | Numbered ADRs for the load-bearing ERP decisions with Microsoft Learn sources. |
| `/build-handoff` | Build order and briefs for Microsoft's tooling, and which tasks stay with admins or the partner, with `hypervelocity-engineer` for the delivery workflow when the build is in code. |

Agents: `architecture-reviewer` (read-only second opinion on a design) and `licensing-analyst` (calculator plus licensing rule checks).

## Builds on

Listed with tested versions in [upstream.json](upstream.json): Microsoft's `dataverse` plugin (including `erp-xpp` and `erp-sql`), `skills-for-copilot-studio`, the Dynamics 365 ERP MCP server, the Dataverse MCP server and the Microsoft Learn MCP server. Companions in this marketplace: `power-platform-architect` and `fabric-powerbi-architect`.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install d365-finance-operations-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install d365-finance-operations-architect@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/Dataverse-skills
/plugin install dataverse@dataverse-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
```

**MCP servers:**

- `dynamics-365-erp-mcp`: [learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp)
- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `dataverse-mcp`: [learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp)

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

- "Run an assessment for a manufacturer with six legal entities in four countries replacing AX 2012 R3."
- "Here is the RFP. Pre-fill the assessment and list what is still open."
- "We have 45 users and one warehouse. Is Dynamics 365 Finance right, or should we look at Business Central?"
- "Estimate licensing: 25 accountants, 12 buyers who also match invoices, 6 planners on Premium, 40 warehouse workers and 150 approvers. Here is our partner's quote."
- "We are on Lifecycle Services with Commerce. Can we migrate to the Power Platform admin center?"
- "Replace our cloud-hosted dev VMs and set up a pipeline for unified packages."
- "Should customer and product sync with Dynamics 365 Sales use dual-write or virtual tables?"
- "We still use Export to Data Lake. What now?"
- "Design an agent in GitHub Copilot that reads open purchase orders through the ERP MCP server. What does it cost and what role should it run as?"
- "The design is approved. Write the build briefs for the X++ work."

## Evals

Graded test prompts for every skill are in [`evals/d365-finance-operations-architect/`](../../evals/d365-finance-operations-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
