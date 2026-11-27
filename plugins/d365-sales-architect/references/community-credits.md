# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, propose options, record, save; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions; Track A first. Borrowed for Dynamics 365 Sales and credited in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Tim Leung | Person |  | Why restricted tables exist (to stop lower-priced Power Apps plans replacing Dynamics 365 licenses), that Power Apps users can read but not write them, and that the Team Members license can suit read-mostly users. Used in `solution-fit` and `licensing-estimate`. We take the restricted table list and prices from Microsoft, not from the post. | ["Licensing: What are Dataverse restricted tables?"](https://powerappsguide.com/blog/post/licensing-what-are-dataverse-restricted-tables), March 26, 2021 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Jukka Niiranen | Person |  | Microsoft's shift from per-seat licensing to consumption through Copilot Credits, why credit spend is hard to forecast for knowledge work, and the open question of who pays for autonomous agents. Used in `copilot-and-agents` and `licensing-estimate` to insist on a measured pilot before a credit budget. | ["Copilot Credits are changing the licensing conversation"](https://licensing.guide/copilot-credits-are-changing-the-licensing-conversation/), The Licensing Guide, September 14, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Riccardo Gregori | Person |  | How record ownership across business units is switched on per environment and how the `AlwaysMoveRecordToOwnerBusinessUnit` and `DoNotRemoveRolesOnChangeBusinessUnit` database settings change what happens when an owner or a user's business unit changes. Used in `data-model-and-process`; the settings themselves are documented on Learn. | ["Record ownership across business units under the hood"](https://dev.to/_neronotte/record-ownership-across-business-units-under-the-hood-2l15), DEV Community, April 9, 2025 | No license stated (paraphrased, linked) | 2026-11-27 |
| Amey Holden | Person |  | Customer Insights Journeys does not update Contact Point Consent on its own when people reply STOP or START to text messages, so a flow has to keep consent in sync. Used in `integration-patterns` for the marketing hand-off. | [Post on syncing text message STOP and START replies with Contact Point Consent](https://www.ameyholden.com/articles/sync-text-message-sms-stop-start-consent-customer-insights-journeys), October 26, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Field notes on Sales licensing traps, agent rollouts and the Sales Hub versus custom app decision. Only facts that Microsoft documents publicly are included, and each is linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

Sources reviewed and left out: a partner blog on the Sales Qualification Agent whose license forbids commercial use and derivative works.

## Microsoft official plugins (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `Dataverse-skills` (dataverse), `power-platform-skills` (model-apps, power-automate), `skills-for-copilot-studio`, `copilot-studio-plugin` (mcs-assistant), the Copilot Studio MCP server, the Dynamics 365 Sales MCP server, the Dataverse MCP server and the Microsoft Learn MCP server. The plugins are MIT licensed.

## Microsoft Learn (authoritative)

Product and licensing
- Welcome to Dynamics 365 Sales: https://learn.microsoft.com/dynamics365/sales/overview
- Buy Dynamics 365 Sales: https://learn.microsoft.com/dynamics365/sales/buy-dynamics-365-sales
- Digital selling capabilities in Sales Enterprise: https://learn.microsoft.com/dynamics365/sales/digital-selling
- Licenses and storage FAQs: https://learn.microsoft.com/dynamics365/sales/faq-licenses-storage
- Upgrade your Dynamics 365 Sales license: https://learn.microsoft.com/dynamics365/sales/upgrade-sales-license
- Dynamics 365 Team Members license: https://learn.microsoft.com/dynamics365/get-started/team-members-license
- Sales Team Member app: https://learn.microsoft.com/dynamics365/sales/sales-team-member
- Restricted tables: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-restricted-entities
- License requirements for tables: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-entity-licenses
- Power Automate licensing FAQ, Dynamics 365: https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs#dynamics-365-license-questions
- Dynamics 365 Licensing Guide: https://go.microsoft.com/fwlink/?LinkId=866544
- Dynamics 365 Sales pricing page (Microsoft): https://www.microsoft.com/en-us/dynamics-365/products/sales/pricing

Apps, data model and process
- Sales Hub app versus a custom app: https://learn.microsoft.com/dynamics365/sales/saleshub-customapp
- UI/UX guidance for implementations with Dynamics 365 Sales: https://learn.microsoft.com/dynamics365/guidance/develop/ui-ux-guidance-sales-implementations
- Predefined security roles for Sales: https://learn.microsoft.com/dynamics365/sales/security-roles-for-sales
- Business process flows overview: https://learn.microsoft.com/power-automate/business-process-flows-overview
- Ownership-based security, business units and the matrix structure: https://learn.microsoft.com/power-platform/admin/wp-security-cds
- Modernized business units: https://learn.microsoft.com/power-platform/admin/modernized-business-units-security
- Hierarchy security: https://learn.microsoft.com/power-platform/admin/hierarchy-security
- Configure forecasts: https://learn.microsoft.com/dynamics365/sales/configure-forecast
- Forecasts with a custom rollup entity: https://learn.microsoft.com/dynamics365/sales/configure-forecast-using-custom-rollup-entity
- Enable premium forecasting: https://learn.microsoft.com/dynamics365/sales/configure-premium-forecasting

Integration
- Set up email by integrating with Exchange: https://learn.microsoft.com/dynamics365/sales/configure-email
- Deploy Dynamics 365 App for Outlook: https://learn.microsoft.com/dynamics365/outlook-app/deploy-dynamics-365-app-for-outlook
- Teams calls with conversation intelligence: https://learn.microsoft.com/dynamics365/sales/digital-selling-microsoft-teams-calls
- Conversation intelligence FAQs: https://learn.microsoft.com/dynamics365/sales/faq-conversation-intelligence
- Integrate LinkedIn Sales Navigator: https://learn.microsoft.com/dynamics365/sales/linkedin/integrate-sales-navigator
- Use Dynamics 365 Sales from Business Central: https://learn.microsoft.com/dynamics365/business-central/marketing-integrate-dynamicscrm
- Prospect-to-cash in dual-write: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/dual-write-prospect-to-cash
- Customer Card Add-in (Customer Insights Data): https://learn.microsoft.com/dynamics365/customer-insights/data/customer-card-add-in
- Qualify leads in real-time journeys: https://learn.microsoft.com/dynamics365/customer-insights/journeys/real-time-marketing-qualify-leads
- Outbound marketing removal notes: https://learn.microsoft.com/dynamics365/customer-insights/journeys/outbound-removal-notes

Copilot and agents
- Copilot in Dynamics 365 Sales overview: https://learn.microsoft.com/dynamics365/sales/copilot-overview
- Copilot in Dynamics 365 Sales FAQ: https://learn.microsoft.com/dynamics365/sales/sales-copilot-faq
- Sales agent in Microsoft 365 Copilot: https://learn.microsoft.com/microsoft-sales-copilot/use-sales-chat
- Agents in Dynamics 365 apps: https://learn.microsoft.com/dynamics365/copilot/ai-get-started#dynamics-365-sales
- Set up the Sales Qualification Agent: https://learn.microsoft.com/dynamics365/sales/configure-sales-qualification-agent
- Sales Qualification Agent reference architecture: https://learn.microsoft.com/dynamics365/guidance/reference-architectures/sales-qualification-agent
- Copilot Studio agents provisioned by the sales agents: https://learn.microsoft.com/dynamics365/sales/ai-agents-apps
- Dynamics 365 Sales MCP server: https://learn.microsoft.com/dynamics365/sales/model-context-protocol-sales-overview
- Dataverse MCP server: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp
- Copilot Studio billing rates: https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management
- Copilot Studio licensing: https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing

Deprecations
- Removed or deprecated features in Dynamics 365 Sales: https://learn.microsoft.com/dynamics365/sales/deprecations-sales
- Removed or deprecated features in Customer Insights Journeys: https://learn.microsoft.com/dynamics365/customer-insights/journeys/removed-deprecated-features

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
