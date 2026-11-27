# Dynamics 365 Field Service architect

AI skills that help you decide how to use Dynamics 365 Field Service, what it will cost, how technicians work without signal, and how it connects to your finance, inventory and project systems, before anyone configures an environment. The plugin runs a structured assessment, recommends which Field Service capabilities to use (or whether a Power Apps custom build fits better), estimates licensing from Microsoft published prices, designs the mobile and offline strategy and the integration pattern, records decisions, and hands build work to the product and to Microsoft's official plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Scott LeFante](https://dynamicscommunities.com/ug/dynamics-ce-crm-ug/the-incident-type-trap-how-to-build-a-true-work-order-playbook-in-d365-field-service/): Treating incident types as standardized playbooks rather than labels.
- [Sabih Ahmed Khan](https://sabihahmedkhanblog.wordpress.com/2026/04/24/understanding-scheduling-in-dynamics-365-field-service/): Explaining scheduling to customers as requirements rather than work orders.
- [Shelley Sunjka](https://www.gestisoft.com/en/blog/dynamics-365-field-service-offline) (Gestisoft): An IT runbook view of offline mode.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and date.
- **It never guesses a price.** The calculator uses only prices Microsoft publishes (Field Service, Field Service Contractor, Resource Scheduling Optimization, Copilot Credits) with the date checked, and marks every other line as needing the customer's quote.
- **It knows what is ending.** The legacy finance and operations integration (February 28, 2027), Guides and Remote Assist (December 31, 2026), side chat and App Skills (January 1, 2027) and the deprecated reports are kept out of new designs, and preview features are labelled.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery for service model, work orders, scheduling, devices and connectivity, inventory, assets and IoT, ERP and billing, and AI, a few questions at a time, with a decision log kept across sessions. |
| `/solution-fit` | Which capabilities to use: incident types as playbooks, agreements, schedule board, schedule assistant, Resource Scheduling Optimization or the Scheduling Operations Agent (preview), mobile app, inventory and purchasing, assets and Connected Field Service on IoT Hub, Copilot and agents, and Field Service versus a Power Apps custom build. |
| `/licensing-estimate` | Field Service, Contractor and attach licenses per group, Resource Scheduling Optimization per optimized resource, Copilot Credits, Azure for IoT, and a license-only custom build comparison. |
| `/mobile-offline-strategy` | Offline-first versus the new mobile experience, the offline profile and its limits, sync intervals, offline JavaScript, conflict detection, guest technicians, Intune and testing. |
| `/integration-patterns` | System of record, the Field Service and Project Operations integration (Core or integrated with ERP), migrating off the legacy integration, dual-write versus virtual tables, Business Central, SAP and other ERPs, and MCP servers for agents. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences and Microsoft Learn sources. |
| `/build-handoff` | Configuration and build order, briefs, reference data to migrate, and which product area or Microsoft plugin builds each part, with `hypervelocity-engineer` for the delivery workflow when the build is in code. |

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus licensing rule checks).

## Builds on

Microsoft's official plugins, MCP servers and services, with tested versions, are listed in [upstream.json](upstream.json): the `dataverse` plugin, `model-apps`, `mobile-app`, `canvas-apps` and `power-automate` from `power-platform-skills`, `skills-for-copilot-studio`, the Microsoft Learn, Dataverse and Dynamics 365 ERP MCP servers, the Field Service tools in Service Agent, Copilot in Field Service and the Scheduling Operations Agent. It pairs with `power-platform-architect`, `fabric-powerbi-architect` and `d365-project-operations-architect` in this marketplace.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install d365-field-service-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install d365-field-service-architect@hero-frontier-skills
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
/plugin install mobile-app@power-platform-skills
/plugin install canvas-apps@power-platform-skills
/plugin install power-automate@power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `dataverse-mcp`: [learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp)
- `field-service-service-agent-mcp-tools`: [learn.microsoft.com/dynamics365/field-service/service-agent-mcp-tools-overview](https://learn.microsoft.com/dynamics365/field-service/service-agent-mcp-tools-overview)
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

- "Start a Field Service assessment: 140 technicians across three regions, a dispatch team of 9, and contractors who do installations."
- "Here is our RFP. Pre-fill the assessment and list what is still open."
- "Do we need Resource Scheduling Optimization, or is the Scheduling Operations Agent enough for 40 technicians?"
- "Estimate licensing: 120 technicians, 8 dispatchers, 25 contractor technicians, RSO for all technicians."
- "Our technicians work in basements with no signal. Design the offline profile."
- "We use the Field Service integration with Finance and Operations today. What do we do before February 2027?"
- "Field Service or a Power Apps app for 30 inspectors who only fill in checklists?"
- "Write an ADR for keeping inventory in Supply Chain Management."
- "The design is approved. Write the configuration and build plan."

## Evals

Graded test prompts for every skill are in [`evals/d365-field-service-architect/`](../../evals/d365-field-service-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
