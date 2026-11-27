# Deprecations and dates that affect Sales designs

Checked against Microsoft Learn on 2026-11-27. "Deprecated" means Microsoft intends to remove the feature; it keeps working and is supported until removal. Re-check [Removed or deprecated features in Dynamics 365 Sales](https://learn.microsoft.com/dynamics365/sales/deprecations-sales) and [Important changes coming in Power Apps, Power Automate and customer engagement apps](https://learn.microsoft.com/power-platform/important-changes-coming) before every new design.

Never design around anything in this list.

| Feature | Status and date | Use instead |
|---|---|---|
| Sales Close Agent | No new instances from September 30, 2026; existing instances removed October 30, 2026 | Sales Development agent (Microsoft Agent 365) |
| SharePoint MCP tools `msdyn_GetDocumentSearchResults` and `msdyn_SalesAnswerFromDocuments` | Deprecated August 2026 | Update customizations; check the current Sales MCP tool list |
| Sales Hub Dialer (preview) | Removed July 2026 | Microsoft Teams dialer |
| Link Dynamics 365 records to Teams channels | Deprecated May 2026 | Use Dynamics 365 in the browser |
| **Add to Dynamics 365** for Teams chat messages | Deprecated January 2026 | Sales agent capture of meeting takeaways, or activities logged in Dynamics 365 |
| Sales usage reports | Deprecated December 1, 2025 | Sample Power BI report from Microsoft (unsupported) or your own reports |
| Copilot document summary | Deprecated October 2025 | Summarization in Word |
| Copilot in Dynamics 365 Sales full-screen view; the **Show emails that need follow up** prompt | Deprecated September 2025 by region | Copilot side pane; the Sales agent |
| Native Exchange integration for relationship intelligence | Deprecated April 2025 | Server-side synchronization with Exchange |
| Sales Analytics and Process Analytics Power BI template apps | Deprecated May 2025 | Your own Power BI or Fabric reporting |
| Composing email in the Copilot side pane | Removed from January 2025 | Copilot email assist in the rich text editor |
| LinkedIn lead generation (Sales and Customer Insights Journeys) | Deprecated or removed December 2024 | A custom integration |
| Forecast snapshots | Deprecated June 30, 2024 | Forecast API with a daily sync |
| Playbooks | Deprecated July 2023 | Sequences |
| Standalone Sales Insights add-on | Deprecated 2023 | Sales Insights capabilities in the main Sales solution |
| Outbound marketing in Customer Insights Journeys | Not available to new customers since 2023; phased removal after June 30, 2025 | Real-time journeys |
| Recent communications card in the Sales agent | Deprecated September 2025 | Customer Communication card |

## Direction of travel Microsoft documents

- **Sales agent over Copilot in Dynamics 365 Sales.** Learn says the Sales agent in Microsoft 365 Copilot will become the preferred way to access Copilot assistance in Dynamics 365 Sales. Custom topics and skills built for Copilot in Dynamics 365 Sales must be rebuilt as declarative agents for the Sales agent; welcome card customization is not supported there ([Copilot in Dynamics 365 Sales FAQ](https://learn.microsoft.com/dynamics365/sales/sales-copilot-faq)).
- **Dynamics 365 App for Outlook with server-side synchronization** is the preferred Outlook integration; the legacy Dynamics 365 for Outlook add-in is not ([Outlook synchronization FAQ](https://learn.microsoft.com/dynamics365/outlook-addin/user-guide/frequently-asked-questions-synchronizing-records)).
- **Dynamics 365 Sales mobile app** over the legacy Dynamics 365 for phones and tablets app, except where full offline is required ([mobile app differences](https://learn.microsoft.com/dynamics365/sales/sales-mobile/mobile-apps-difference)).
- **Conversation intelligence data lives in Dataverse** (migrated in 2024), so it counts toward Dataverse capacity and follows Dataverse security, customer-managed keys and Lockbox ([migration note](https://learn.microsoft.com/dynamics365/sales/prepare-for-ci-migration-to-dataverse)).
