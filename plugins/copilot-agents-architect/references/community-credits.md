# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, probe, record each statement as a decision, assumption, constraint or open item, never invent answers, flag load-bearing decisions. Adapted for Copilot and agents in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Elliot Margot | Person |  | Four questions to answer before picking a tool (who builds and maintains it, where people use it, how complex the logic is, who owns it after go-live), and the common mistakes of reaching for pro-code too early or starting in Agent Builder when requirements will clearly grow. Used in `extend-or-build`. | ["Agent Builder, Copilot Studio, or Azure AI Foundry: How We Decide for Every Client"](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/), Microsoft 365 and Power Platform Community blog, May 21, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Andrew Connell | Person |  | Declarative agents as a middle path between Copilot Studio and full pro-code: source control and rollback of agent files, access to Microsoft 365 knowledge such as email, people and Teams messages, and the caveat that multi-agent orchestration is not built in. Used in `extend-or-build` and `declarative-agent-design`. Where his 2025 comparison differs from current Learn (Copilot Studio now has code-first source control and A2A), the plugin follows Learn. | ["Extending Microsoft 365 Copilot: Declarative Agent Alternative to Copilot Studio"](https://www.andrewconnell.com/articles/microsoft-365-copilot-extensibility-options-declarative-agents-copilot-studio/), August 19, 2025 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Daniel Christian | Person |  | Copilot Studio governance before makers start on the Microsoft Copilot harness (cap environment credit draw from the tenant pool, choose a billing model, a governed place to learn and test, a CoE review); agents versus workflows as the orchestrator for multi-agent solutions; inline agents in workflows not being registered in Agent 365; five tips for custom agents (internal or external, dedicated environments, consumption plan, solutions, reporting). Verified from his video descriptions and chapter lists, not transcripts. Used in `copilot-credits-estimate`, `copilot-studio-agent-design` and `agent-alm`. Microsoft Learn is followed where details differ. | YouTube: ["Five Tips To Build Custom Agents In Copilot Studio"](https://www.youtube.com/watch?v=dSXRWb1aTFI), June 30, 2025; ["Immediate Actions to Govern Copilot Studio's GitHub Copilot Harness"](https://www.youtube.com/watch?v=nmKF_FvFvEQ), August 16, 2026; ["5 Things You MUST Do Before Using the New Copilot Studio Experience"](https://www.youtube.com/watch?v=2LhcTQAnXdA), August 23, 2026; ["How & Why to Use Inline Agents in Copilot Studio Workflows"](https://www.youtube.com/watch?v=Gy9uC2HpsGc), September 7, 2026; ["Agents and Workflows Compared for Multi-Agent Solutions"](https://www.youtube.com/watch?v=ZHLNUenQAGw), October 4, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Holger Imbery | Person | MVP, Copilot Studio | A practical licensing checklist: link pay-as-you-go as a backup to packs, remember that test chat is free and capacity does not roll over, and forecast with Microsoft's estimator before committing. Used in `copilot-credits-estimate`. Prices in his post are not used; the calculator only uses Microsoft Learn figures. | ["Copilot Studio Licensing"](https://dev.to/holgerimbery/copilot-studio-licensing-20je), DEV Community, September 13, 2025 | No license stated (paraphrased, linked) | 2026-11-27 |
| Reza Dorrani | Person | Microsoft; Principal Program Manager, Power CAT | Copilot Studio workflows that separate deterministic blocks from AI blocks (agent, prompt, classify, Microsoft 365 Copilot, human review), classify for routing instead of nested conditions, and an AI document approval pattern with structured agent output, a deterministic approval step and an audit trail. Verified from his video descriptions, not transcripts. Used in `copilot-studio-agent-design`. | YouTube: ["Copilot Studio NEW Workflows Full Tutorial"](https://www.youtube.com/watch?v=wJHZGHp1spo), May 26, 2026; ["Copilot Studio Workflows: AI Document Approvals for SharePoint"](https://www.youtube.com/watch?v=a7iiDHEwZwo), July 6, 2026; status from his [Sessionize profile](https://sessionize.com/reza) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Pia Langenkrans | Person | MVP | Copilot adoption maturity levels, the warning that a successful pilot can plateau, measuring business outcomes instead of licenses or prompt counts, fixing content early, and giving champions structure and protected time. Used in `adoption-plan`. | ["Practical Scenarios: Implementing Microsoft 365 Copilot Organization-Wide"](https://pnp.github.io/maturity-model/practical-scenarios/maturity-model-microsoft365-practical-scenarios-copilot-implementation.html), pnp/maturity-model | MIT | 2026-11-27 |
| Microsoft 365 Maturity Model core team (Marc D Anderson, Simon Hudson, Simon Doy, Sharon Weaver, Mats Warnolf) | Team |  | Copilot adoption maturity levels, the warning that a successful pilot can plateau, measuring business outcomes instead of licenses or prompt counts, fixing content early, and giving champions structure and protected time. Used in `adoption-plan`. | ["Practical Scenarios: Implementing Microsoft 365 Copilot Organization-Wide"](https://pnp.github.io/maturity-model/practical-scenarios/maturity-model-microsoft365-practical-scenarios-copilot-implementation.html), pnp/maturity-model | MIT | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Field notes on harness choice, credit traps (autonomous runs, computer use, the Microsoft Copilot harness), and ALM gates for agents. Only facts that Microsoft documents publicly are included, each linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `skills-for-copilot-studio` (copilot-studio), `copilot-studio-plugin` (mcs-assistant), `work-iq` (workiq, workiq-productivity, microsoft-365-agents-toolkit), `agent365-skills` (agent365), the Copilot Studio MCP server, the Work IQ MCP server and the Microsoft Learn MCP server.

## Microsoft Learn (authoritative)

Extensibility and agents
- Ways to extend Microsoft 365 Copilot: https://learn.microsoft.com/microsoft-365/copilot/extensibility/overview
- Compare declarative and custom engine agents: https://learn.microsoft.com/plugins/agents-overview
- Declarative agents: https://learn.microsoft.com/plugins/overview-declarative-agent
- Choose between Agent Builder and Copilot Studio: https://learn.microsoft.com/plugins/copilot-studio-experience
- Choose capabilities for your plugin: https://learn.microsoft.com/plugins/choose-plugin-components
- Development environment, agent capabilities and licensing models: https://learn.microsoft.com/plugins/prerequisites
- Plan licensing and cost: https://learn.microsoft.com/plugins/cost-considerations
- Build Copilot-powered apps: https://learn.microsoft.com/microsoft-365/copilot/extensibility/apps-agents-overview
- Agent Store: https://learn.microsoft.com/copilot/manage/copilot-agent-store
- Agent installation and governance: https://learn.microsoft.com/copilot/manage/copilot-agent-install

Work IQ
- Work IQ overview: https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/
- Work IQ MCP overview: https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/mcp/overview
- Work IQ in Copilot Studio: https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/add-work-iq
- Copilot connectors with Work IQ: https://learn.microsoft.com/microsoft-365/copilot/connectors/connectors-in-work-iq-apis
- Business Applications in Work IQ: https://learn.microsoft.com/power-apps/maker/data-platform/business-applications-work-iq

Copilot Studio
- Harnesses: https://learn.microsoft.com/microsoft-copilot-studio/harnesses-overview
- Compare harnesses: https://learn.microsoft.com/microsoft-copilot-studio/guidance/choose-harness
- Generative orchestration: https://learn.microsoft.com/microsoft-copilot-studio/advanced-generative-actions
- Language understanding guidance: https://learn.microsoft.com/microsoft-copilot-studio/guidance/language-understanding
- Fallback topic: https://learn.microsoft.com/microsoft-copilot-studio/guidance/fallback-topic
- Add other agents: https://learn.microsoft.com/microsoft-copilot-studio/authoring-add-other-agents
- A2A agents: https://learn.microsoft.com/microsoft-copilot-studio/add-agent-agent-to-agent
- Computer use: https://learn.microsoft.com/microsoft-copilot-studio/computer-use
- Knowledge sources: https://learn.microsoft.com/microsoft-copilot-studio/knowledge-add-existing-copilot
- Unstructured data: https://learn.microsoft.com/microsoft-copilot-studio/knowledge-unstructured-data
- Choose knowledge sources (admin): https://learn.microsoft.com/microsoft-copilot-studio/choose-knowledge-sources
- Quotas and limits: https://learn.microsoft.com/microsoft-copilot-studio/requirements-quotas
- ALM guidance: https://learn.microsoft.com/microsoft-copilot-studio/guidance/alm
- Export and import agents with solutions: https://learn.microsoft.com/microsoft-copilot-studio/authoring-solutions-import-export
- What's new: https://learn.microsoft.com/microsoft-copilot-studio/whats-new

Licensing and billing
- Billing rates and management: https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management
- Standard harness licensing: https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing
- Usage-based billing (Microsoft Copilot harness): https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview
- Usage-based billing and cost management for Copilot Credits: https://learn.microsoft.com/copilot/plan/usage-based-billing-overview-copilot-credits
- Copilot pay-as-you-go: https://learn.microsoft.com/copilot/plan/pay-as-you-go-overview
- Capacity packs for Copilot Chat: https://learn.microsoft.com/copilot/implement/copilot-capacity-packs
- Agents in Copilot Chat: https://learn.microsoft.com/copilot/manage/manage-agents-copilot-chat
- License options: https://learn.microsoft.com/copilot/plan/copilot-license-options
- Pay-as-you-go meters (Power Platform): https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters
- Windows 365 for Agents pricing: https://learn.microsoft.com/windows-365/agents/pricing-paygo-always-available

Adoption
- Copilot adoption guide for IT admins: https://learn.microsoft.com/copilot/adopt/enablement-resources
- Measurement and reporting: https://learn.microsoft.com/copilot/implement/copilot-controls-measurement-reporting
- Microsoft Adoption: https://adoption.microsoft.com/copilot

Coverage
- AB-100 study guide: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-100

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
