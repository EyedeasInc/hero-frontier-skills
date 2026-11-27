# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, propose options, record, save; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions. Adapted for Field Service in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot, August 14, 2026 | MIT | 2026-11-27 |
| Scott LeFante | Person |  | Treating incident types as standardized playbooks rather than labels: ordered service tasks, rolled up durations, linked parts and billable services, required characteristics, attached procedures, mandatory tasks before closing, and comparing estimated with actual durations each quarter. Used in `solution-fit` and the assessment question bank. | ["The Incident Type Trap: How to Build a True Work Order Playbook in D365 Field Service"](https://dynamicscommunities.com/ug/dynamics-ce-crm-ug/the-incident-type-trap-how-to-build-a-true-work-order-playbook-in-d365-field-service/), Dynamics Communities, September 4, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Sabih Ahmed Khan | Person |  | Explaining scheduling to customers as requirements rather than work orders: the schedule board, the schedule assistant, single resource optimization and Resource Scheduling Optimization each fulfill requirements, and booking status feeds back into work order status. Used in `solution-fit`. | ["Understanding Scheduling in Dynamics 365 Field Service"](https://sabihahmedkhanblog.wordpress.com/2026/04/24/understanding-scheduling-in-dynamics-365-field-service/), April 24, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Shelley Sunjka | Person | Gestisoft | An IT runbook view of offline mode: decide the conflict rule deliberately, plan for features that need a signal, set sync timing per table and Wi-Fi only sync for limited data plans, keep offline users on the classic interface, test releases in a sandbox, secure devices with Intune, and reset the app when a device is returned. Each point was checked against Learn and is cited there in `mobile-offline-strategy`. | ["The IT Runbook for Dynamics 365 Field Service Offline Mode"](https://www.gestisoft.com/en/blog/dynamics-365-field-service-offline), October 21, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Field notes on assessment structure, licensing traps and handoff to Microsoft's plugins. Only facts Microsoft documents publicly are included, and each is linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins and services (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `Dataverse-skills` (dataverse), `power-platform-skills` (model-apps, mobile-app, canvas-apps, power-automate), `skills-for-copilot-studio`, the Microsoft Learn, Dataverse and Dynamics 365 ERP MCP servers, the Field Service tools in Service Agent, Copilot in Field Service and the Scheduling Operations Agent. Microsoft also publishes a three part blog series on offline mode for the Field Service mobile app; Learn links to [part 1](https://www.microsoft.com/en-us/dynamics-365/blog/it-professional/2023/11/06/best-practices-for-offline-mode-in-the-field-service-mobile-app-part-1/).

## Microsoft Learn (authoritative)

Product and deprecations
- Field Service overview: https://learn.microsoft.com/dynamics365/field-service/overview
- Feature deprecations: https://learn.microsoft.com/dynamics365/field-service/deprecations-field-service
- Universal Resource Scheduling deprecations: https://learn.microsoft.com/dynamics365/common-scheduler/deprecations
- AI capabilities in Dynamics 365: https://learn.microsoft.com/dynamics365/copilot/ai-get-started
- Copilot in Field Service: https://learn.microsoft.com/dynamics365/field-service/copilot-overview
- Service Agent MCP tools for Field Service: https://learn.microsoft.com/dynamics365/field-service/service-agent-mcp-tools-overview

Scheduling
- Resource Scheduling Optimization overview: https://learn.microsoft.com/dynamics365/field-service/rso-overview
- Optimization goals: https://learn.microsoft.com/dynamics365/field-service/rso-optimization-goal
- Optimization scopes: https://learn.microsoft.com/dynamics365/field-service/rso-optimization-scope
- Scheduling Operations Agent: https://learn.microsoft.com/dynamics365/field-service/soa-overview
- Scheduling Operations Agent setup and billing: https://learn.microsoft.com/dynamics365/field-service/soa-setup
- Scheduling Operations Agent limits: https://learn.microsoft.com/dynamics365/field-service/soa-limits

Mobile
- Mobile app overview: https://learn.microsoft.com/dynamics365/field-service/mobile/overview
- Set up the mobile app: https://learn.microsoft.com/dynamics365/field-service/mobile/set-up-field-service-mobile
- Offline profile: https://learn.microsoft.com/dynamics365/field-service/mobile/set-up-offline-profile
- Offline profile best practices and limitations: https://learn.microsoft.com/dynamics365/field-service/mobile/best-practices-limitations-offline-profile
- Offline data sync and conflicts: https://learn.microsoft.com/dynamics365/field-service/mobile/offline-data-sync
- Resolve sync conflicts: https://learn.microsoft.com/power-apps/mobile/resolve-sync-conflicts

Inventory, assets and IoT
- Inventory, purchasing and returns: https://learn.microsoft.com/dynamics365/field-service/inventory-purchasing-returns-overview
- Connected Field Service architecture: https://learn.microsoft.com/dynamics365/field-service/connected-field-service-architecture
- Azure IoT Central is evolving: https://learn.microsoft.com/azure/iot-central/core/iot-central-evolution

Integration
- Field Service integration with Project Operations: https://learn.microsoft.com/dynamics365/field-service/project-operations-integration
- Deployment models: https://learn.microsoft.com/dynamics365/field-service/project-operations-integration-deployment-models
- Field Service and Supply Chain Management: https://learn.microsoft.com/dynamics365/field-service/supply-chain-field-service-integration
- Business Central integration with Field Service: https://learn.microsoft.com/dynamics365/business-central/admin-integrate-field-service
- Field Service with SAP reference architecture: https://learn.microsoft.com/dynamics365/guidance/reference-architectures/field-service-sap-architecture
- Dual-write and virtual tables: https://learn.microsoft.com/power-platform/developer/unified-experience/finance-operations-dev-overview

Licensing
- Buy Field Service licenses: https://learn.microsoft.com/dynamics365/field-service/buy-fs
- Users, licenses and security roles: https://learn.microsoft.com/dynamics365/field-service/users-licenses-permissions
- Get Resource Scheduling Optimization: https://learn.microsoft.com/dynamics365/field-service/rso-get-install
- Team Members license: https://learn.microsoft.com/dynamics365/get-started/team-members-license
- Dataverse MCP FAQ: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp-faq
- Field Service pricing (Microsoft): https://www.microsoft.com/dynamics-365/products/field-service/pricing

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
