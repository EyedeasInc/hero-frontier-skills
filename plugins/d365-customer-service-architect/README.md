# Dynamics 365 Customer Service architect

AI skills that help you decide how to deliver customer service on Dynamics 365, what it will cost, and how to hand it to build, before anyone opens Copilot Service admin center. The plugin runs a structured assessment, chooses between Customer Service Professional, Enterprise or Premium, Contact Center and a custom Power Apps build, estimates licensing from Microsoft's published list prices, designs unified routing and channels (chat, voice, digital messaging), cases, SLAs, entitlements and knowledge, Copilot and self service agents, records decisions, and hands the work to Microsoft's official plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn and Microsoft's pricing pages; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Kelly Simpson](https://thepowerofmarketing.co.uk/d365blog/mastering-dynamics-ccaas-workstreams-vs-unified-routing) (TTEC Digital): Choosing basic or unified routing and growing routing in steps.
- [Mo Faheem](https://d365update.com/slas-your-agents-can-actually-see/): Writing each SLA promise down clearly before configuring it.
- [Tim Leung](https://powerappsguide.com/blog/post/licensing-what-are-dataverse-restricted-tables): Restricted tables as the deciding factor against a custom Power Apps build.
- [Carl de Souza](https://carldesouza.com/exploring-features-in-copilot-for-customer-service-dynamics-365/): A hands-on walk through Copilot in Customer Service.
- [Dian Taylor](https://sessionize.com/dian--taylor) (6X Microsoft Business Applications MVP; Director at RSM US LLP): Service Agent field testing.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** Seat counts, call volumes and SLA targets go into a decision log as decisions, assumptions, constraints or open items with an owner and a date.
- **It checks license fit, not just price.** Restricted tables decide who can work cases, entitlements, knowledge and routing rules, so the calculator flags designs a license cannot support, including custom Power Apps builds on the Case table.
- **It never guesses a price.** Prices come from Microsoft's pricing pages and Learn with the date checked. Where Microsoft publishes none (Contact Center attach discount, telephony), the estimate says a customer quote is needed.
- **It keeps up with deprecations.** Customer Service Hub for new Enterprise organizations, Unified Service Desk, standard SLAs, contracts, routing diagnostics, forecasting and more are listed with their replacements.

## Skills

| Skill | What it does |
|---|---|
| `/assessment-interview` | Structured discovery, a few questions at a time, with a decision log kept across sessions. Never fills gaps with guesses. |
| `/solution-fit` | Fit matrix per seat group: Customer Service Professional, Enterprise or Premium, Contact Center with Customer Service or another CRM, Copilot Studio self service only, or a custom Power Apps build. |
| `/licensing-estimate` | Seats, Contact Center channels, Copilot Credits, telephony and a Power Pages support site from published list prices, with license fit checks and quote-needed lines. |
| `/routing-and-channels` | Channels and telephony, workstreams, queues, classification, skills, capacity, assignment methods, operating hours, overflow, fallback, context variables. |
| `/case-and-knowledge-design` | Case types and lifecycle, enhanced SLAs, entitlements, knowledge lifecycle and publishing. |
| `/copilot-and-agents` | Copilot for representatives, Customer Service agents, self service with Copilot Studio or the Customer Assist Agent, handoff, MCP access, governance and billing. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences and sources. |
| `/build-handoff` | Build order and briefs for Microsoft's plugins and for admin center configuration, with `hypervelocity-engineer` for the delivery workflow when the build is in code. |

Agents: `architecture-reviewer` (read-only second opinion on a design) and `licensing-analyst` (calculator plus licensing rule checks).

## Builds on

Microsoft's official plugins and MCP servers, with the versions this plugin was tested against, are listed in [upstream.json](upstream.json): `dataverse`, `model-apps`, `power-automate`, `power-pages`, `copilot-studio`, `mcs-assistant`, the Microsoft Learn MCP server and the Dynamics 365 CX MCP Server - Service. It also works with `power-platform-architect` and `power-pages-architect` from this marketplace.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install d365-customer-service-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install d365-customer-service-architect@hero-frontier-skills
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
/plugin install power-pages@power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
/plugin marketplace add microsoft/copilot-studio-plugin
/plugin install mcs-assistant@copilot-studio-plugin
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `dynamics-365-cx-mcp-server-service`: `https://agent365.svc.cloud.microsoft/mcp/environments/<environment-id>/servers/mcp_D365CX_Service`

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install power-pages-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Run an assessment for a 60 person contact center: chat and voice, about 30,000 contacts a month, cases in Salesforce today."
- "Here is our RFP for a customer service platform. Pre-fill the assessment and list what is still open."
- "Do our back office handlers need Enterprise, or is Professional enough? They write knowledge articles."
- "Should we keep Salesforce and add Dynamics 365 Contact Center for voice, or move cases to Customer Service?"
- "Our CFO wants a custom Power Apps case app instead of Customer Service. Compare honestly."
- "Estimate licensing: 40 representatives on chat and voice, 15 back office, a website agent with 6,000 conversations a month, and a support portal."
- "Design unified routing for billing, technical and premium customers, with after-hours overflow."
- "We want to keep our phone numbers and carrier. What does that mean for the voice channel?"
- "Design SLAs: first response in 4 business hours, resolve in 3 days, paused while waiting on the customer."
- "Add a self service agent to the website that hands off to a representative with the case already created."
- "The design is approved. Write the build briefs and tell me which Microsoft plugin or admin page handles each part."

## Evals

Graded test prompts for every skill are in [`evals/d365-customer-service-architect/`](../../evals/d365-customer-service-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
