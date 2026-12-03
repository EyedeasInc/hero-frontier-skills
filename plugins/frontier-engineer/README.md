# Frontier engineer

AI skills for the AI or Frontier Transformation Engineer: the person who sits with an executive team, works out what they actually need, and recommends the right mix of Microsoft technology they already own or are weighing. Microsoft 365 and Copilot, Dynamics 365 including Business Central, Power Platform, Copilot Studio, Azure, Microsoft Foundry, Fabric and GitHub, compared on outcomes, cost and risk, with every claim traced to Microsoft Learn.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log discipline used by `assess-requirements`.
- [Microsoft AI Decision Framework](https://github.com/microsoft/Microsoft-AI-Decision-Framework) (Microsoft): Naming the kind of AI problem first.
- [Elliot Margot](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/): Choosing between Agent Builder, Copilot Studio and Microsoft Foundry by builder, channel, logic, support model and growth path.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It refuses to invent answers.** The requirements interview keeps a decision log; gaps stay open, with owners, until someone who knows closes them.
- **It never invents prices.** List prices come from Microsoft Learn and Microsoft's official pricing pages with the date checked, and the customer's quote always overrides them. For products with no published price (Microsoft 365 E3 and E5, Dynamics 365 Team Members, Fabric capacity), it uses the customer's quote and labels the estimate incomplete until it has one.
- **It prices every option.** The board sees two or three real options, each with cost, time to value, risk and what it reuses from the current state.
- **It knows when to hand over.** Power Platform depth goes to `power-platform-architect`, data and reporting to `fabric-powerbi-architect`, and hands-on work to Microsoft's official plugins and MCP servers.

## Skills

| Skill | What it does |
|---|---|
| `/assess-requirements` | Multi-session executive interview across outcomes, current state, capabilities, constraints and decision criteria, with a decision log that never fills gaps with guesses. |
| `/map-current-state` | What the customer already licenses, what is unused, where data and systems live, built only from exports and answers. |
| `/select-solution` | Two or three options across Microsoft 365, Dynamics 365, Business Central, Power Platform, Azure, Foundry and Fabric, from decision trees grounded in Learn, including extend Microsoft 365 Copilot vs build a custom agent and multi-agent designs with A2A and MCP. |
| `/estimate-licensing` | Licensing per option from Learn list prices and the customer's quotes, including Copilot Credits for agents. |
| `/validate-architecture` | Governance, security, AI, limits, lifecycle, integration, operations and licensing checks with Learn sources, plus a responsible AI and agent governance pass (Responsible AI Standard, agent security, data residency, audit trails) that hands depth to `ai-governance-architect` and the customer's governance specialists. |
| `/microsoft-iq-strategy` | Which Microsoft IQ layer gives each agent its context (Work IQ, Fabric IQ, Foundry IQ, Web IQ), readiness per layer, preview status and the billing model Microsoft documents for each. |
| `/ai-coe-operating-model` | An AI Center of Excellence charter from the Cloud Adoption Framework and Microsoft's agentic CoE guidance: sponsor, structure, roles and RACI, intake and prioritization, risk-tiered guardrails, funding, metrics, community and rhythm. |
| `/roi-and-tco` | ROI criteria and total cost of ownership for an AI solution, build vs buy vs extend on the same assumptions, with a script that flags every quote-needed line. |
| `/executive-brief` | A board-ready recommendation: the decision asked for, options, costs, risks, roadmap and citations. |

An **industry lens** in the repository's shared [`knowledge/industries/`](../../knowledge/industries) folder (financial services, healthcare, manufacturing, retail, public sector, nonprofit, energy) feeds discovery questions, regulations and Microsoft industry offerings into `assess-requirements`, `validate-architecture` and `executive-brief`.

Agents: `independent-reviewer` (read-only second opinion before the board) and `state-analyst` (parses admin center exports into the current state map).

## Builds on

Listed with tested versions in [upstream.json](upstream.json): Microsoft's `azure-skills`, `work-iq`, `agent365-skills`, `skills-for-fabric`, `power-cat-skills` and `Dataverse-skills` plugins; the Microsoft Learn, Work IQ, Dynamics 365 (Sales, CX Service, ERP, Business Central, AL), Fabric, Power BI Authoring, Fabric IQ, Foundry and Azure MCP servers; and the Hero `power-platform-architect` and `fabric-powerbi-architect` plugins.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install frontier-engineer@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install frontier-engineer@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/azure-skills
/plugin install azure@azure-skills
/plugin install azure-cost@azure-skills
/plugin install foundry-iq-skills@azure-skills
/plugin marketplace add microsoft/work-iq
/plugin install workiq@work-iq
/plugin install microsoft-365-agents-toolkit@work-iq
/plugin marketplace add microsoft/agent365-skills
/plugin install agent365@agent365-skills
/plugin marketplace add microsoft/skills-for-fabric
/plugin install fabric-skills@fabric-collection
/plugin marketplace add microsoft/power-cat-skills
/plugin install powercat-architecture-advisor@power-cat-skills
/plugin marketplace add microsoft/Dataverse-skills
/plugin install dataverse@dataverse-skills
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `work-iq-mcp`: [learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/mcp/overview](https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/mcp/overview)
- `dynamics-365-sales-mcp`: [learn.microsoft.com/dynamics365/sales/connect-agents-to-model-context-protocol](https://learn.microsoft.com/dynamics365/sales/connect-agents-to-model-context-protocol)
- `dynamics-365-cx-service-mcp`: [learn.microsoft.com/dynamics365/customer-service/develop/connect-agent-model-context-protocol](https://learn.microsoft.com/dynamics365/customer-service/develop/connect-agent-model-context-protocol)
- `dynamics-365-erp-mcp`: [learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp)
- `business-central-mcp`: [learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/configure-mcp-server](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/configure-mcp-server)
- `al-mcp`: [learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/al-agent-tools/al-mcp-server](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/al-agent-tools/al-mcp-server)
- `fabric-core-mcp`: [learn.microsoft.com/rest/api/fabric/articles/mcp-servers/fabric-mcp-servers-list](https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/fabric-mcp-servers-list)
- `powerbi-authoring-mcp`: [@microsoft/powerbi-modeling-mcp](https://www.npmjs.com/package/@microsoft/powerbi-modeling-mcp) (npm)
- `fabric-iq-mcp`: [learn.microsoft.com/fabric/iq/connectors/fabric-iq-mcp](https://learn.microsoft.com/fabric/iq/connectors/fabric-iq-mcp)
- `foundry-mcp`: [learn.microsoft.com/azure/foundry/mcp/get-started](https://learn.microsoft.com/azure/foundry/mcp/get-started)
- `azure-mcp`: [@azure/mcp](https://www.npmjs.com/package/@azure/mcp) (npm)

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install fabric-powerbi-architect@hero-frontier-skills
/plugin install power-pages-architect@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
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

- "We are a 180-person distributor on an old ERP and spreadsheets. Leadership wants an AI plan. Start the assessment."
- "Here are our Microsoft 365 and Power Platform admin center exports. Map what we already own and what we are not using."
- "Business Central or Dynamics 365 Finance for three legal entities in two countries?"
- "Should our customer service assistant be built in Copilot Studio, Microsoft Foundry, or Agent Builder in Microsoft 365 Copilot?"
- "Price options A, B and C. Our partner quoted Dynamics 365 Customer Service at a discount; use their figure."
- "Validate the recommendation before the steering committee."
- "Which Microsoft IQ layers does our dispatch agent need, and are we ready for them?"
- "Design an AI Center of Excellence for our 60 ungoverned Copilot Studio agents."
- "Build the ROI and three-year TCO for the HR agent: extend Copilot, build in Copilot Studio, or buy."
- "One agent or several for HR, IT and purchase orders, and how do they talk to each other?"
- "Write the board paper for option B."

## Evals

Graded test prompts for every skill are in [`evals/frontier-engineer/`](../../evals/frontier-engineer).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
