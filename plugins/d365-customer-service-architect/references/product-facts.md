# Customer Service and Contact Center facts

Checked against Microsoft Learn and Microsoft's Dynamics 365 pricing pages on 2026-11-27. Prices are US list prices in USD, paid yearly, before any enterprise agreement or negotiated discount. Microsoft's pricing pages say their prices are for information only and the price at checkout or in a quote applies. The machine-readable copy is `skills/licensing-estimate/scripts/pricing.json`; if this page and that file disagree, the file wins and this page needs fixing.

If more than three months have passed since the date above, re-check every source before quoting a figure. Contract terms live in the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/p/?LinkId=866544); Learn and the pricing pages summarize it.

## Product names you will meet

| Name in the product | What it is | Source |
|---|---|---|
| Dynamics 365 Customer Service | Case management, knowledge, SLAs and entitlements, service scheduling, Copilot in Customer Service, built on Dataverse | [Customer Service overview](https://learn.microsoft.com/dynamics365/customer-service/implement/overview) |
| Dynamics 365 Contact Center | Channels (chat, voice, SMS, social, Microsoft Teams, custom messaging), unified routing, AI agents and Copilot, usable with Customer Service or with another CRM | [Contact Center overview](https://learn.microsoft.com/dynamics365/contact-center/implement/overview-contact-center) |
| Copilot Service workspace | The multisession representative app. Representatives must use it to receive work through unified routing. | [Copilot Service workspace](https://learn.microsoft.com/dynamics365/contact-center/use/ccw-overview), [unified routing overview](https://learn.microsoft.com/dynamics365/customer-service/administer/overview-unified-routing) |
| Copilot Service admin center | The admin app for channels, workstreams, queues, routing, service terms (SLAs and entitlements), experience profiles and Copilot settings | [Customer Service overview](https://learn.microsoft.com/dynamics365/customer-service/implement/overview) |
| Customer Service Hub | Single-session app. Not available to new organizations with Enterprise licenses since February 2025; still supported for existing organizations and for other license types such as Professional | [Deprecations](https://learn.microsoft.com/dynamics365/customer-service/implement/deprecations-customer-service) |
| Contact Center workspace (preview) | Conversation-focused representative experience in a browser or embedded in another CRM. Preview, not for production. | [Contact Center workspace](https://learn.microsoft.com/dynamics365/contact-center/use/contact-center-workspace-overview) |
| Microsoft Contact Center Intelligence | AI layer (Customer Assist Agent for self service, biometric authentication, quality management) for Dynamics 365 Contact Center and non-Microsoft contact center platforms | [Contact Center Intelligence overview](https://learn.microsoft.com/contact-center-intelligence/implement/overview-contact-center-intelligence) |

Microsoft now calls Copilot Studio bots "agents" and human agents "customer service representatives". Older pages and UI labels may still use the old terms.

## Published list prices

| License | List price | What the pricing page says it includes | Source |
|---|---|---|---|
| Dynamics 365 Customer Service Professional | $50 per user per month | Customer Service without Teams integration and without Copilot in Customer Service | [Customer Service pricing](https://www.microsoft.com/dynamics-365/products/customer-service/pricing) |
| Dynamics 365 Customer Service Enterprise | Listed on the pricing page; held as quote needed in this plugin's `pricing.json` so it matches the other plugins in this marketplace (pass the current figure with `--price`) | Teams integration and Copilot in Customer Service. Customer Service agents need Copilot Credits, sold separately. | Same page |
| Dynamics 365 Customer Service Premium | $195 per user per month | Enterprise plus base Copilot Credit capacity (the amount is not stated on the page) | Same page |
| Dynamics 365 Contact Center | $110 per user per month | Voice and digital channels. Discount pricing exists when bought with Customer Service Enterprise; that price is not published. | [Contact Center pricing](https://www.microsoft.com/dynamics-365/products/contact-center/pricing) |
| Dynamics 365 Contact Center Digital | $95 per user per month | Digital channels | Same page |
| Dynamics 365 Contact Center Voice | $95 per user per month | Voice channel | Same page |
| Copilot Credits, pay-as-you-go | $0.01 per Copilot Credit | Agent and AI feature consumption | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) |
| Copilot Studio capacity pack (25,000 Copilot Credits) | $200 per pack per month, US list price checked 2026-11-27; a quote overrides it | Prepaid tenant capacity | [Copilot Studio pricing](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio) |
| Voice telephony (Azure Communication Services) | Not published as a Dynamics price: Azure pricing or quote | Phone numbers, calling minutes, SMS. "Priced separately" per the Contact Center pricing page. | Same page; [voice channel FAQ](https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-faqs) |
| Digital messaging capacity | Bought through Copilot Studio per the pricing page footnote; no unit price on the page | Messaging capacity for Contact Center | [Contact Center pricing](https://www.microsoft.com/dynamics-365/products/contact-center/pricing) |
| Power Pages pay-as-you-go | $4 per authenticated and $0.30 per anonymous active user per site per month | Support sites | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) |

Never quote a price that is not in `pricing.json` or the customer's quote.

## Rules that change the design

- **Restricted tables decide Customer Service versus a custom build.** Creating, updating or deleting rows in the Case (`incident`) and SLA (`sla`) tables needs Customer Service Professional or Enterprise. Entitlement, Knowledge article (`knowledgearticle`) and Routing rule set (`routingrule`) need Customer Service Enterprise. Users with only Power Apps, Power Automate, Power Pages or Copilot Studio licenses can create cases and manage cases they created themselves (employee self service, creating a case on behalf of a customer), and read other cases, but cannot update, resolve, route, assign, merge or otherwise act as a service representative on cases others created. Reading any restricted table needs no Dynamics 365 license. Source: [Restricted tables](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-restricted-entities).
- **Professional is not a cheaper Enterprise.** Entitlements, knowledge authoring and routing rule sets are Enterprise tables; Copilot in Customer Service and Teams integration are Enterprise features per the pricing page. Check every requirement against these before recommending Professional.
- **Copilot in Customer Service versus Customer Service agents.** Copilot features (ask a question, write an email, case and conversation summaries) come with Enterprise. The Case Management Agent, Customer Intent Agent, Customer Knowledge Management Agent and Quality Evaluation Agent consume Copilot Credits through prepaid capacity or pay-as-you-go linked to the environment; when the quota is depleted the capability stops until capacity is added. Sources: [Customer Service pricing](https://www.microsoft.com/dynamics-365/products/customer-service/pricing), [consumption-based billing](https://learn.microsoft.com/dynamics365/customer-service/administer/setup-pay-as-you-go).
- **Copilot region and data movement.** Ask a question, compose an email and summaries are generally available in North America only and in preview in other supported regions. Outside the in-region geographies Learn lists, data movement across regions must be allowed in the Power Platform admin center before opting in. Source: [Manage Copilot features](https://learn.microsoft.com/dynamics365/customer-service/administer/configure-copilot-features).
- **Microsoft 365 Copilot inside the app** needs a Dynamics 365 Enterprise or Premium license for Dataverse grounding, and a Microsoft 365 Copilot license for Work IQ beyond Dataverse. Source: [Use Microsoft 365 Copilot in Customer Service](https://learn.microsoft.com/dynamics365/customer-service/use/use-microsoft-365-copilot).
- **Self service agents bill per use.** Copilot Studio agents connected to Contact Center use Copilot Credits by feature (classic answer 1, generative answer 2, agent action 5, tenant graph grounding 10, agent flow actions 13 per 100). Customer Assist Agents on the Customer Conversation harness consume credits by conversation complexity and modality (digital, GenAI voice, premium voice), and Voice Biometrics adds credits; Microsoft publishes ranges, not fixed rates, so estimate with Microsoft's estimator and label it. Sources: [billing rates](https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management), [usage-based billing](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview), [Customer Conversation harness costs](https://learn.microsoft.com/power-platform/admin/manage-usage-customer-conversation-harness).
- **Voice runs on Azure Communication Services.** Numbers come from Azure Communication Services (one number per tenant through the Azure portal; bulk or specific numbers by special order) or from your own carrier through Azure direct routing with a certified Session Border Controller. Direct routing does not support emergency calling in the voice channel and does not support SMS. Phone numbers bought through a resource linked to an environment cannot be moved to another environment. Sources: [voice channel FAQ](https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-faqs), [bring your own carrier](https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-bring-your-own-number), [region availability](https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-region-availability), [connect to Azure Communication Services](https://learn.microsoft.com/dynamics365/customer-service/administer/voice-channel-acs-resource).
- **Unified routing is off by default** when only Customer Service is installed, and basic routing can route cases only. Source: [Manage unified routing](https://learn.microsoft.com/dynamics365/customer-service/administer/provision-unified-routing), [unified routing FAQ](https://learn.microsoft.com/dynamics365/customer-service/administer/unified-routing-faqs).
- **Conversation diagnostics need a managed environment** and an Azure Monitor subscription (Application Insights). Source: [unified routing FAQ](https://learn.microsoft.com/dynamics365/customer-service/administer/unified-routing-faqs).
- **Team Members** users get the Customer Service Team Member app to create cases for their own support needs, comment and search knowledge; they are not service representatives. Source: [Customer Service overview](https://learn.microsoft.com/dynamics365/customer-service/implement/overview).

## Deprecations and dates to design around

From [Deprecations in Customer Service](https://learn.microsoft.com/dynamics365/customer-service/implement/deprecations-customer-service) unless noted. Do not design new work on anything in this list.

| Feature | Status | Use instead |
|---|---|---|
| Forecasting for case and conversation volumes | Deprecated; support ends and the feature is removed October 30, 2026 | Forecast scenarios in workforce engagement management |
| Apple Messages for Business channel | Deprecated July 17, 2026; removal from Copilot Service admin center at a future date | Another channel; ask Microsoft Support for options |
| Customer support swarming (preview) | Deprecated February 8, 2026, no longer supported | Embedded Microsoft Teams chat on the record |
| AI-suggested article keywords and descriptions | Deprecated December 15, 2025; support ended January 31, 2026 | Fill forms using Copilot |
| D365 Service MCP Server | Deprecated November 24, 2025 | Dynamics 365 CX MCP Server - Service through Agent 365 Tooling Gateway |
| Omnichannel agent and supervisor dashboards in Copilot Service workspace | Deprecated December 1, 2025; support ends December 1, 2026 | Inbox and Omnichannel real-time analytics report |
| Unified Service Desk | Deprecated from April 1, 2026 | Copilot Service workspace |
| Diagnostics in unified routing | Removal March 31, 2026 | Conversation diagnostics in Azure Application Insights |
| Historical analytics dashboards for unified routing | Removed after August 31, 2025 | Current historical analytics reports |
| Effort estimation model in unified routing | Removed June 2, 2025 | Routing on skills, intent and priority |
| Case and knowledge suggestions in smart assist | Not supported from June 2, 2025 | Copilot for representatives |
| Customer Service Hub for new Enterprise organizations | Removed February 2025 | Copilot Service workspace |
| Legacy omnichannel provisioning in the Power Platform admin center | Deprecated October 2024 | Provisioning in Copilot Service admin center |
| WeChat, SMS (Telesign), Telegram and Kik custom messaging, Google's Business Messages | Removed in 2024 | Other channels or custom messaging |
| Omnichannel Administration app, Omnichannel admin center, Omnichannel for Customer Service agent app | Removed | Copilot Service admin center and Copilot Service workspace |
| Standard SLAs (SLA Type = Standard) | Deprecated, removal in a future major release | Enhanced SLAs configured in Copilot Service admin center |
| Contracts, contract lines and contract templates | Not supported since April 1, 2022 | Entitlements |
| KbArticle, KbArticleComment, KbArticleTemplate | Not supported since October 1, 2021 | KnowledgeArticle |
| setContextProvider for authenticated chat | Not supported since October 1, 2021 | JWT token for authenticated chat |
