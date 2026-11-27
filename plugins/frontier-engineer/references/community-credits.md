# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community and open source techniques are paraphrased, never copied, and credited below with the date we last checked them. Where they differ from Microsoft Learn, the plugin follows Learn and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log discipline used by `assess-requirements`: a few questions per section, probe the constraint, propose options, record every statement as a decision, assumption, constraint or open item with a named owner, never invent answers, and flag load-bearing decisions. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot, August 14, 2026 | MIT | 2026-11-27 |
| Microsoft AI Decision Framework | Project | Microsoft | Naming the kind of AI problem first (AI for people's own work, AI in what the organization delivers, AI for building software); deciding in the order outcomes, behaviors, platforms; and asking about lifecycle stage, migration deadlines and governance path for each product. Used in `select-solution` and `references/decision-trees.md`. | [Microsoft AI Decision Framework](https://github.com/microsoft/Microsoft-AI-Decision-Framework) | MIT | 2026-11-27 |
| Elliot Margot | Person |  | Choosing between Agent Builder, Copilot Studio and Microsoft Foundry by builder, channel, logic, support model and growth path. | ["Agent Builder, Copilot Studio, or Azure AI Foundry: How We Decide for Every Client"](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/), Microsoft 365 and Power Platform Community blog, May 21, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Executive brief structure and the habit of pricing every option, not only the recommended one. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins and MCP servers (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `azure-skills` (azure, azure-cost, foundry-iq-skills), `work-iq` (workiq, microsoft-365-agents-toolkit), `agent365-skills`, `skills-for-fabric`, `power-cat-skills`, `Dataverse-skills`, and the Microsoft Learn, Work IQ, Dynamics 365 (Sales, CX Service, ERP, Business Central, AL), Fabric, Power BI Authoring, Fabric IQ, Foundry and Azure MCP servers.

## Microsoft Learn (authoritative)

Strategy and selection
- Cloud Adoption Framework, AI agent adoption strategy: https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/technology-solutions-plan-strategy
- Cloud Adoption Framework, AI strategy: https://learn.microsoft.com/azure/cloud-adoption-framework/ai/strategy
- Choose a custom AI agent development path (training): https://learn.microsoft.com/training/modules/choose-ai-agent-development-path/
- Microsoft 365 Copilot extensibility: https://learn.microsoft.com/microsoft-365/copilot/extensibility/overview
- Copilot Studio harnesses: https://learn.microsoft.com/microsoft-copilot-studio/harnesses-overview
- Work IQ: https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/
- Microsoft Agent 365: https://learn.microsoft.com/microsoft-agent-365/overview
- Dynamics 365 implementation guide: https://learn.microsoft.com/dynamics365/guidance/implementation-guide/overview
- Choose a platform for Dynamics 365 integration: https://learn.microsoft.com/dynamics365/guidance/implementation-guide/integrate-other-solutions-choose-platform
- Business Central overview: https://learn.microsoft.com/dynamics365/business-central/welcome
- Azure and Dynamics 365 scenarios: https://learn.microsoft.com/azure/architecture/solutions/dynamics-365-scenarios
- Azure landing zones: https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/
- Azure Well-Architected Framework: https://learn.microsoft.com/azure/well-architected/
- Power Platform Well-Architected: https://learn.microsoft.com/power-platform/well-architected/
- Fabric licenses: https://learn.microsoft.com/fabric/enterprise/licenses

Microsoft IQ
- Microsoft IQ documentation: https://learn.microsoft.com/microsoft-iq/
- What is Fabric IQ?: https://learn.microsoft.com/fabric/iq/overview
- What is Foundry IQ?: https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-foundry-iq
- Web IQ overview and pricing: https://learn.microsoft.com/web-iq/overview, https://learn.microsoft.com/web-iq/resources/pricing
- Partner Center, June 2026 (Work IQ API general availability and billing): https://learn.microsoft.com/partner-center/announcements/2026-june

AI Center of Excellence, ROI and responsible AI
- CAF, Establish an AI Center of Excellence: https://learn.microsoft.com/azure/cloud-adoption-framework/ai/center-of-excellence
- Build an agentic Center of Excellence (series): https://learn.microsoft.com/agents/center-of-excellence/
- Measure the ROI and business value of AI agents (series): https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-business-value-overview
- Plan licensing and cost for Copilot extensibility: https://learn.microsoft.com/plugins/cost-considerations
- CAF, responsible AI policies: https://learn.microsoft.com/azure/cloud-adoption-framework/ai/responsible-ai-policies
- Microsoft AI assurance and the Responsible AI Standard: https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence
- Compare declarative and custom engine agents: https://learn.microsoft.com/plugins/agents-overview
- Copilot Studio multi-agent orchestration patterns: https://learn.microsoft.com/microsoft-copilot-studio/guidance/multi-agent-patterns
- Exam AB-100 study guide (used as a coverage checklist only): https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-100

Industry lens (shared): `knowledge/industries/` in this repository, sourced from https://learn.microsoft.com/industry/ and the pages linked in each file.

Licensing
- Power Platform licensing FAQs: https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq
- Pay-as-you-go meters: https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters
- Copilot Studio billing rates: https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management
- Managed environments licensing: https://learn.microsoft.com/power-platform/admin/managed-environment-licensing
- Microsoft Copilot license options: https://learn.microsoft.com/copilot/plan/copilot-license-options
- Partner Center announcements, July 2026: https://learn.microsoft.com/partner-center/announcements/2026-july
- Business Central licensing: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/deployment/licensing
- Business Central access with Microsoft 365 licenses: https://learn.microsoft.com/dynamics365/business-central/admin-access-with-m365-license
- Dynamics 365 Licensing Guide: https://go.microsoft.com/fwlink/?LinkId=866544
- Power Platform Licensing Guide: https://go.microsoft.com/fwlink/?linkid=2085130

*Not a Microsoft product. Thanks to the authors above. If you are one of them and want your credit changed or removed, open an issue.*
