# Dynamics 365 Sales licensing facts

Checked against Microsoft Learn and Microsoft's Dynamics 365 Sales pricing page on 2026-11-27. The machine-readable copy is `skills/licensing-estimate/scripts/pricing.json`; if this page and that file disagree, the file wins and this page needs fixing. If more than three months have passed, re-check the sources before you quote anything.

The authoritative source for use rights is the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544). Learn summarizes it and links to it from most Sales licensing pages. When a question depends on contract terms, say what Learn states, point to the Licensing Guide, and record an open item for the customer's licensing partner.

## Prices: what is published and where

| License | Price | Where it is published | How this plugin uses it |
|---|---|---|---|
| Sales Professional | $65 per user per month, paid yearly | Microsoft's [Sales pricing page](https://www.microsoft.com/en-us/dynamics-365/products/sales/pricing), with the caveat that prices may not reflect the actual list price for every currency, country or region | Quote needed by default; shown only with `--use-pricing-page`, labelled |
| Sales Enterprise | $105 per user per month, paid yearly | Same page | Same |
| Sales Premium | $150 per user per month, paid yearly; the page says it includes 1,000 Copilot Credits per user per month | Same page | Same; the included credits are offset in the Copilot Credit estimate and flagged for confirmation |
| Microsoft Relationship Sales | Not published; 10-seat minimum, contact sales | Same page; Learn says it is not available for direct purchase ([Buy Dynamics 365 Sales](https://learn.microsoft.com/dynamics365/sales/buy-dynamics-365-sales)) | Quote needed |
| Dynamics 365 Team Members | Not published on Learn | Learn says pricing is in the Microsoft 365 admin center or from a partner ([Sales Team Member app](https://learn.microsoft.com/dynamics365/sales/sales-team-member)) | Quote needed |
| LinkedIn Sales Navigator Advanced Plus | Not published by Microsoft | LinkedIn | Quote needed |
| Microsoft 365 Copilot | Not taken from memory | Microsoft 365 licensing pages | Quote needed |
| Customer Insights (Data and Journeys) | Not published on Learn | Learn says it is licensed per tenant with capacity add-ons ([overview](https://learn.microsoft.com/dynamics365/customer-insights/data/overview)) | Quote needed |
| Power Apps Premium | $20 per user per month ($12 with 2,000+ new licenses) | [Licensing FAQ](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#power-apps) | Used for custom build comparisons and dashboard-only users |
| Copilot Credits pay-as-you-go | $0.01 per credit | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) | Used for agent estimates |
| Copilot Studio capacity pack | 25,000 credits per month; price not on Learn | [Copilot Studio licensing](https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing) | Quote needed |

Never quote a Sales price from memory or from a partner blog. Run the calculator.

## What each Sales license gives

| | Sales Professional | Sales Enterprise | Sales Premium |
|---|---|---|---|
| App | Sales Professional app | Sales Hub | Sales Hub |
| Positioning (Learn) | A sales automation solution; its tables are a subset of Sales Enterprise | Lead to cash, in-app marketing, advanced customization | Everything in Enterprise plus guided selling, relationship intelligence and predictive models |
| Sales accelerator (sequences) | Not listed for Professional; the Sequence Manager role applies to Enterprise and Premium | 1,500 sequence-connected records per month | No limit |
| Predictive lead and opportunity scoring | Not listed | 1,500 records per month | No limit |
| Conversation intelligence | Not listed | No limit (Teams calling hours included) | No limit |
| Relationship insights and who knows whom | Not listed | Basic, from Dynamics 365 data | Enhanced, from Dynamics 365 and Exchange data |
| Forecasting | Not listed; the Forecast Manager and Forecast User roles apply to Enterprise and Premium | Forecasting | Forecasting plus premium (predictive) forecasting |
| Sales agent in Microsoft 365 Copilot without a Microsoft 365 Copilot license | No | CRM data only | CRM data only |

Sources: [Welcome to Dynamics 365 Sales](https://learn.microsoft.com/dynamics365/sales/overview), [Digital selling capabilities in Sales Enterprise](https://learn.microsoft.com/dynamics365/sales/digital-selling#licensing-options), [Predefined security roles for Sales](https://learn.microsoft.com/dynamics365/sales/security-roles-for-sales#functional-roles), [Enable premium forecasting](https://learn.microsoft.com/dynamics365/sales/configure-premium-forecasting), [Use Sales agent in Microsoft 365 Copilot](https://learn.microsoft.com/microsoft-sales-copilot/use-sales-chat). Learn does not say whether the 1,500 monthly figures are per tenant or per user; record that as an open item for the licensing partner. Learn does not give a full Professional feature list: "not listed" means confirm in the Licensing Guide, not "unavailable".

## Rules that change designs

- **One out-of-the-box app per license.** Sales Hub and Sales Professional are licensed separately; a user may use only the app their license includes, even when both are visible ([Licenses and storage FAQs](https://learn.microsoft.com/dynamics365/sales/faq-licenses-storage)).
- **Team Members is a narrow license.** Users work in the Sales Team Member app: work with contacts, see accounts, leads and opportunities, add notes and activities. The app can hold up to 15 tables; after enforcement these users cannot open custom apps; the license adds no per-user Dataverse capacity. Use the Team Member conformance report in the Power Platform admin center to check real use ([Team Members license](https://learn.microsoft.com/dynamics365/get-started/team-members-license), [capacity FAQ](https://learn.microsoft.com/power-platform/admin/capacity-storage#frequently-asked-questions-about-storage-faq)).
- **Restricted tables.** Power Apps and Power Automate users can read any Sales table, but creating, updating or deleting a restricted table needs the matching Dynamics 365 license. For Sales, Learn lists the Goal table (Sales Professional or Sales Enterprise). The app user needs the license, not the maker ([Restricted tables](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-restricted-entities), [License requirements for tables](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-entity-licenses)).
- **Plug-ins and real-time workflows change licensing.** Tables with code plug-ins or real-time workflows need users of apps on those tables to hold a Power Apps or Power Automate license (or a Dynamics 365 license). Adding such logic later can change the license need of apps already in use ([License requirements for tables](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-entity-licenses)).
- **Power Automate in context only.** Sales Professional and Sales Enterprise include Power Automate for flows that run in the context of the Dynamics 365 app (same data sources). A flow unrelated to the app needs standalone Power Automate licensing ([Power Automate licensing FAQ](https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs#dynamics-365-license-questions)).
- **Sales agent data access.** With Microsoft 365 Copilot plus access to Dynamics 365 Sales, the Sales agent uses CRM data and Microsoft Graph (Outlook, Teams meetings and messages). Sales Enterprise or Premium users without Microsoft 365 Copilot get CRM data only. Sales Enterprise, Premium and Relationship Sales include the basic features of the Sales agent; premium features need Microsoft 365 Copilot ([Buy Dynamics 365 Sales](https://learn.microsoft.com/dynamics365/sales/buy-dynamics-365-sales)).
- **Copilot Credits for agents.** The Sales Qualification Agent needs a Copilot Studio license and uses the same capacity as other Copilot features in Copilot Studio ([Set up the Sales Qualification Agent](https://learn.microsoft.com/dynamics365/sales/configure-sales-qualification-agent)). Sales MCP server tools consume credits by feature (most are Text and generative AI tools basic, at 1 credit per 10 responses; record summaries are generative answers at 2) ([Sales MCP server](https://learn.microsoft.com/dynamics365/sales/model-context-protocol-sales-overview)). Some Dynamics 365 Sales licenses include monthly credits that do not carry over; allocate them to the Sales environment, because nothing else stops other agents in the tenant from using them ([Licenses and storage FAQs](https://learn.microsoft.com/dynamics365/sales/faq-licenses-storage#faqs-about-copilot-credits-bundled-with-specific-dynamics-365-sales-licenses)).
- **Microsoft 365 Copilot inclusion is narrow.** Classic answers, generative answers and tenant graph grounding are not charged when an agent runs in Copilot Chat, Teams or SharePoint under a Microsoft 365 Copilot user's identity. Autonomous runs, such as the Sales Qualification Agent working the lead queue, are billed ([Copilot Studio licensing](https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing)).
- **LinkedIn Sales Navigator.** The Dynamics 365 Sales integration needs Microsoft Relationship Sales (Sales Enterprise plus Sales Navigator Advanced Plus) or a Sales Navigator Advanced Plus license. One Learn page describes Relationship Sales as including Sales Navigator Enterprise; follow the integration page and confirm the edition with LinkedIn ([Integrate LinkedIn Sales Navigator](https://learn.microsoft.com/dynamics365/sales/linkedin/integrate-sales-navigator)).
- **Conversation intelligence on calls** needs Teams, Teams Phone, a Calling Plan or Direct Routing and assigned numbers for every seller who calls ([Teams calls with conversation intelligence](https://learn.microsoft.com/dynamics365/sales/digital-selling-microsoft-teams-calls)).
- **Premium forecasting** needs a specific Sales license and is not available in GCC, France or India ([Enable premium forecasting](https://learn.microsoft.com/dynamics365/sales/configure-premium-forecasting)).
- **Sales Insights storage.** Installing Sales Insights creates analytics tables that count against Dataverse file capacity ([Licenses and storage FAQs](https://learn.microsoft.com/dynamics365/sales/faq-licenses-storage#can-i-use-the-sales-hub-app-irrespective-of-my-license-type)).
- **License expiry.** When the Sales license expires the environment is disabled and data is deleted after 30 days, unless other related licenses remain in the tenant.
