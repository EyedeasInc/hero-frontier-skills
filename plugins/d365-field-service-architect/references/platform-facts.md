# Field Service platform facts, dates and deprecations

Checked against Microsoft Learn on 2026-11-27. If more than three months have passed, re-check the linked pages (use the Microsoft Learn MCP tools when available) before you repeat a date. Microsoft Learn wins over anything here.

## Dates that change designs now

| Date | What happens | What to do | Source |
|---|---|---|---|
| December 31, 2026 | Dynamics 365 Guides and Remote Assist are no longer available. | Do not design around mixed reality guides or Remote Assist calls. Plan Teams calls, inspections and knowledge articles instead, and record the replacement as a decision. | [Feature deprecations](https://learn.microsoft.com/dynamics365/field-service/deprecations-field-service) |
| January 1, 2027 | Field Service side chat and Field Service App Skills (Copilot in Power Apps, Field Service) in the side pane retire. | Use Microsoft Copilot in Field Service for general chat in model-driven apps, and Service Agent (preview) for App Skills scenarios. | Same page |
| February 28, 2027 | The Field Service integration with finance and operations applications is no longer available. It transitions to the Field Service and Project Operations integration. Since Field Service 8.8.139.398, the **Install Finance and Operations** toggle is hidden in environments that do not already use it. The Data Integrator templates for Field Service also end on February 28, 2027. | Never propose the legacy integration for new work. Existing users plan migration to the Project Operations integration now. | Same page; [removed or deprecated platform features](https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/removed-deprecated-features-platform-updates) |
| September 20, 2029 | Existing Azure IoT Central solutions can run as they are until this date; Microsoft's guidance moves customers to Azure IoT Hub, Device Provisioning Service and Microsoft Fabric. | For Connected Field Service, choose IoT Hub for new work, not IoT Central. | [Azure IoT Central is evolving](https://learn.microsoft.com/azure/iot-central/core/iot-central-evolution) |

## Already removed or deprecated (do not propose)

- Outlook add-in, Teams app, Viva Connections and Planner integrations for Field Service: not supported after October 30, 2025.
- Reports deprecated in 2025: Resource and Utilization, Work order summary, the Resource Scheduling Optimization Admin and Optimization Summary reports, and the Remote Assist calls dashboard. Microsoft points to Microsoft Fabric for replacements (hand reporting to the `fabric-powerbi-architect` plugin).
- Predictive work duration reports, incident type AI suggestions and IoT alert suggestions: gone since November 2024.
- Field Service Mobile (Xamarin), Field Service on premises, drip scheduling in the mobile app: retired June 30, 2022.
- Connected Field Service device readings chart: removed, because Azure Time Series Insights retired on July 7, 2024.
- Universal Resource Scheduling: the legacy schedule board control and its hardcoded URL are deprecated; use the current schedule board. The configuration that auto creates bookings from appointments is deprecated. Source: [URS deprecations](https://learn.microsoft.com/dynamics365/common-scheduler/deprecations).
- Resource Scheduling Optimization: the **Locked bookings** objective and **Scheduling lock options** constraint are deprecated and have no effect; use booking lock options. Source: [optimization goals](https://learn.microsoft.com/dynamics365/field-service/rso-optimization-goal).

## Limits worth quoting

| Area | Limit | Source |
|---|---|---|
| Offline profile | Maximum of 15 linked tables in the Field Service Mobile offline profile, including downstream tables | [Offline profile best practices](https://learn.microsoft.com/dynamics365/field-service/mobile/best-practices-limitations-offline-profile) |
| Offline profile | Purchase Order, Agreements, RTV and RMA cannot be used offline; inventory validation, SharePoint documents, knowledge articles and Export to PDF do not work offline | Same page |
| Offline sync | Sync intervals from five minutes to one day per table; the default profile syncs bookings and work orders every five minutes and downloads bookings that start or end today or within the next seven days | [Set up the offline profile](https://learn.microsoft.com/dynamics365/field-service/mobile/set-up-offline-profile), [offline data sync](https://learn.microsoft.com/dynamics365/field-service/mobile/offline-data-sync) |
| Offline scripts | Keep custom calls to the offline database to two to four concurrent requests | Offline profile best practices |
| New mobile experience | Offline mode is not supported; offline users fall back to the Unified Interface experience; not available in the Windows app | [Set up the mobile app](https://learn.microsoft.com/dynamics365/field-service/mobile/set-up-field-service-mobile) |
| Resource Scheduling Optimization | Resources multiplied by jobs (open requirements plus existing bookings) in one optimization must be under 5 million; historical traffic supports up to 500 requirements per scope | [Optimization scopes](https://learn.microsoft.com/dynamics365/field-service/rso-optimization-scope), [optimization goals](https://learn.microsoft.com/dynamics365/field-service/rso-optimization-goal) |
| Scheduling Operations Agent (preview) | Interactive runs: up to five resources, 120 jobs and a 72 hour window; no Equipment, Pool or Facility resources, no requirement groups or multiday requirements, at most three breaks per day; does not use fields specific to Resource Scheduling Optimization | [Interactive optimizations](https://learn.microsoft.com/dynamics365/field-service/soa-interactive-optimizations), [limits](https://learn.microsoft.com/dynamics365/field-service/soa-limits) |
| Field Service integration with Project Operations | Native Field Service invoicing is suppressed for project-linked work orders; billing follows Project Operations | [Integration overview](https://learn.microsoft.com/dynamics365/field-service/project-operations-integration) |

## AI capabilities and how they are billed

- **Included with Field Service:** Copilot in the Field Service web app, work order summaries (enable separately for mobile), form fill assistance, row summaries, timeline highlights. Source: [Copilot in Field Service](https://learn.microsoft.com/dynamics365/field-service/copilot-side-pane), [AI capabilities in Dynamics 365](https://learn.microsoft.com/dynamics365/copilot/ai-get-started).
- **Preview:** AI-powered work order update in the new mobile experience, inspection templates from PDFs or images, Service Agent with Field Service tools (gated enrollment). Preview features are not meant for production; say so whenever you include one.
- **Consumption billed:** the Scheduling Operations Agent uses Copilot Credits; a single optimization consumes credits based on the number of resources in it. Prepaid packs and pay-as-you-go can be combined; prepaid is consumed first. Source: [Set up the Scheduling Operations Agent](https://learn.microsoft.com/dynamics365/field-service/soa-setup).
- **Dataverse MCP server:** since December 15, 2025, tool calls from agents built outside Copilot Studio are charged in Copilot Credits, unless the user holds qualifying Dynamics 365 Premium licenses or a Microsoft 365 Copilot license. Source: [Dataverse MCP FAQ](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp-faq).
