# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, propose options, record, save; classify statements as decision, assumption, constraint or open item; never invent answers; recommend an independent review at the end. Adapted for Customer Service in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot, August 14, 2026 | MIT | 2026-11-27 |
| Kelly Simpson | Person | TTEC Digital | Use basic routing for small, predictable intake and unified routing when channels, skills or dynamic priority matter; grow routing in steps rather than writing many rules up front; set up queues, then resources, skills and capacity profiles; size capacity profiles by channel and by representative experience. Used in `routing-and-channels`. | ["Mastering Dynamics CCaaS: Workstreams vs Unified Routing"](https://thepowerofmarketing.co.uk/d365blog/mastering-dynamics-ccaas-workstreams-vs-unified-routing), The Power of D365 Blog | No license stated (paraphrased, linked) | 2026-11-27 |
| Mo Faheem | Person |  | Write each SLA promise as one sentence with its target and warning point before configuring; choose the clock start on purpose; decide pause behavior early because it cannot be changed on a saved SLA item; scope items with an applicability condition; keep notifications for cases that need a person; control who can change priority, because a change can cancel a KPI instance. Used in `case-and-knowledge-design`, checked against Learn. | ["SLAs Your Agents Can Actually See"](https://d365update.com/slas-your-agents-can-actually-see/), August 3, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Tim Leung | Person |  | Restricted tables as the deciding factor when a custom Power Apps build looks cheaper than Dynamics 365, and checking the current list on Learn because it changes. The post dates from 2021; this plugin uses Microsoft's current restricted tables page for the rules. Used in `solution-fit`. | ["Licensing: What are Dataverse Restricted tables?"](https://powerappsguide.com/blog/post/licensing-what-are-dataverse-restricted-tables), March 26, 2021 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Carl de Souza | Person |  | A hands-on walk through Copilot in Customer Service (case summaries regenerated after new activity, drafted email and chat replies with cited sources, opt-out settings). Copilot settings have since moved and been renamed; this plugin follows the current Learn pages. Used in `copilot-and-agents`. | ["Exploring Features in Copilot for Customer Service Dynamics 365"](https://carldesouza.com/exploring-features-in-copilot-for-customer-service-dynamics-365/), February 27, 2024 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Dian Taylor | Person | 6X Microsoft Business Applications MVP; Director at RSM US LLP | Service Agent field testing (response time, missed Microsoft 365 items, run it alongside Copilot in Customer Service) and its chat based configuration; email governance policies (flag first, simulation, warn overrides, attachment limits, regenerate rather than edit instructions); verbatim knowledge answers and when to use them; Quality Evaluation Agent setup gotchas; disposition code and rich message gotchas; Workforce Engagement Management data imports. Used in `copilot-and-agents`, `case-and-knowledge-design` and `routing-and-channels`. Microsoft Learn is followed where details differ. | D365 Goddess blog: ["Meet Service Agent: Everything you need to know"](https://d365goddess.com/meet-service-agent-everything-you-need-to-know/), July 28, 2026; ["How to enable and configure Service Agent in D365"](https://d365goddess.com/enable-configure-service-agent/), August 11, 2026; ["How to configure governance in D365 Customer Service"](https://d365goddess.com/governance-d365cs/), September 15, 2026; ["How to Set Up Verbatim Knowledge Responses in Dynamics 365"](https://d365goddess.com/verbatim-responses/), June 23, 2026; ["D365 Quality Evaluation Agent: Step-by-Step Configuration Guide"](https://d365goddess.com/setup_qea/), June 9, 2026; ["Disposition Codes Explained"](https://d365goddess.com/disposition-codes-d365cs/), February 3, 2026; ["How to use Rich Messaging in Customer Service"](https://d365goddess.com/rich-media-messages/), December 23, 2025; ["A Complete Guide to Workforce Engagement Management: Importing External Data"](https://d365goddess.com/https-d365goddess-com-d365-wem-part-3/), November 24, 2026; status from her [Sessionize profile](https://sessionize.com/dian--taylor) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Structure of the AI skills, the decision log, the licensing calculator and the reviewer agents, shared with the `power-platform-architect` plugin in this marketplace. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `Dataverse-skills` (dataverse), `power-platform-skills` (model-apps, power-automate, power-pages), `skills-for-copilot-studio` (copilot-studio), `copilot-studio-plugin` (mcs-assistant), the Microsoft Learn MCP server and the Dynamics 365 CX MCP Server - Service. All plugins listed are MIT licensed.

## Microsoft Learn and Microsoft pricing (authoritative)

Products, apps and deprecations
- Customer Service overview: https://learn.microsoft.com/dynamics365/customer-service/implement/overview
- Contact Center overview: https://learn.microsoft.com/dynamics365/contact-center/implement/overview-contact-center
- Introduction to Contact Center channels: https://learn.microsoft.com/dynamics365/customer-service/implement/introduction-omnichannel
- Copilot Service workspace: https://learn.microsoft.com/dynamics365/contact-center/use/ccw-overview
- Deprecations in Customer Service: https://learn.microsoft.com/dynamics365/customer-service/implement/deprecations-customer-service
- Reference architectures for digital contact centers: https://learn.microsoft.com/dynamics365/guidance/reference-architectures/contact-center-overview
- Contact Center Intelligence overview: https://learn.microsoft.com/contact-center-intelligence/implement/overview-contact-center-intelligence

Licensing and pricing
- Customer Service pricing: https://www.microsoft.com/dynamics-365/products/customer-service/pricing
- Contact Center pricing: https://www.microsoft.com/dynamics-365/products/contact-center/pricing
- Dynamics 365 Licensing Guide: https://go.microsoft.com/fwlink/p/?LinkId=866544
- Restricted tables requiring Dynamics 365 licenses: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-restricted-entities
- Consumption-based billing for Copilot and agents in Dynamics 365: https://learn.microsoft.com/dynamics365/customer-service/administer/setup-pay-as-you-go
- Copilot Studio billing rates: https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management
- Usage-based billing (Customer Conversation harness): https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview
- Manage costs for the Customer Conversation harness: https://learn.microsoft.com/power-platform/admin/manage-usage-customer-conversation-harness
- Pay-as-you-go meters: https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters
- Request limits and allocations: https://learn.microsoft.com/power-platform/admin/api-request-limits-allocations

Routing and channels
- Unified routing overview: https://learn.microsoft.com/dynamics365/customer-service/administer/overview-unified-routing
- Unified routing best practices: https://learn.microsoft.com/dynamics365/customer-service/administer/unified-routing-best-practices
- Manage unified routing: https://learn.microsoft.com/dynamics365/customer-service/administer/provision-unified-routing
- Unified routing FAQ: https://learn.microsoft.com/dynamics365/customer-service/administer/unified-routing-faqs
- Queues for unified routing: https://learn.microsoft.com/dynamics365/customer-service/administer/queues-omnichannel
- Service quotas: https://learn.microsoft.com/dynamics365/customer-service/implement/service-quotas
- Provision channels: https://learn.microsoft.com/dynamics365/contact-center/implement/provision-channels
- Overview of channels: https://learn.microsoft.com/dynamics365/customer-service/use/channels
- Voice channel FAQ: https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-faqs
- Bring your own carrier: https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-bring-your-own-number
- Voice channel region availability: https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-region-availability
- Connect to Azure Communication Services: https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-acs-resource
- Extend Contact Center (Channel Integration Framework, custom messaging): https://learn.microsoft.com/dynamics365/customer-service/develop/extend-omnichannel
- Embedded experience in Salesforce: https://learn.microsoft.com/dynamics365/contact-center/administer/set-up-embedded-experience
- Connector for Salesforce: https://learn.microsoft.com/dynamics365/contact-center/administer/configure-salesforce-connector
- Manage context variables: https://learn.microsoft.com/dynamics365/customer-service/administer/manage-context-variables

Cases, SLAs, entitlements and knowledge
- Configure service-level agreements: https://learn.microsoft.com/dynamics365/customer-service/administer/define-service-level-agreements
- Create entitlements: https://learn.microsoft.com/dynamics365/customer-service/administer/create-entitlement-define-support-terms-customer
- Entitlement templates: https://learn.microsoft.com/dynamics365/customer-service/administer/set-up-entitlements-templates
- Create and manage knowledge articles: https://learn.microsoft.com/dynamics365/customer-service/use/customer-service-hub-user-guide-knowledge-article
- Search knowledge articles: https://learn.microsoft.com/dynamics365/customer-service/use/search-knowledge-articles-csh
- Search the knowledge base on portals: https://learn.microsoft.com/dynamics365/customer-service/use/knowledge-base-search-methods
- Power Pages Dynamics 365 templates (customer self-service): https://learn.microsoft.com/power-pages/templates/dynamics-365-apps/overview
- Manage cases in Power Pages: https://learn.microsoft.com/power-pages/templates/dynamics-365-apps/case-management

Copilot and agents
- Manage Copilot features in Customer Service: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-copilot-features
- Agents, Copilot and AI capabilities in Dynamics 365 apps: https://learn.microsoft.com/dynamics365/copilot/ai-get-started
- Contact center agents: https://learn.microsoft.com/dynamics365/contact-center/administer/overview-contact-center-agents
- Customer Intent Agent: https://learn.microsoft.com/dynamics365/contact-center/administer/manage-customer-intent-agent
- Case Management Agent with custom Copilot Studio agents: https://learn.microsoft.com/dynamics365/customer-service/develop/case-management-agent-integration
- Integrate a Copilot agent: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-bot-virtual-agent
- Context variables for AI agents: https://learn.microsoft.com/dynamics365/customer-service/administer/context-variables-for-bot
- Configure handoff to Dynamics 365 Customer Service (Copilot Studio): https://learn.microsoft.com/microsoft-copilot-studio/configuration-hand-off-omnichannel
- Customer Conversation harness: https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/overview-customer-conversation
- Use Microsoft 365 Copilot in Customer Service: https://learn.microsoft.com/dynamics365/customer-service/use/use-microsoft-365-copilot
- Service Agent: https://learn.microsoft.com/dynamics365/customer-service/use/use-service-agent
- Dynamics 365 CX MCP Server - Service: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-customer-service-mcp-server
- Power Pages site agent with Omnichannel: https://learn.microsoft.com/power-pages/configure/omnichannel

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
