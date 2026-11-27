# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, propose options, record, save; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions. Adapted for Project Operations in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot, August 14, 2026 | MIT | 2026-11-27 |
| Jorge Rodriguez-Torres | Person | Encore Business Solutions | Walking project managers through generic resources as placeholders: forecast task dates, assign the generic resource with a role and resourcing unit, generate the requirement, then let a scheduler find a matching bookable resource. Used in `resource-management`. | ["Resource Requirements in Dynamics 365 Project Operations"](https://www.encorebusiness.com/blog/resource-requirements-d365-crm/), July 17, 2023 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| CloudFronts | Organization |  | A practitioner summary of resource types (users, contacts for subcontractors, generic placeholders), soft versus hard bookings, and skills and proficiency matching for capacity planning. Checked against Learn and cited there in `resource-management`. | ["Resource Management in Dynamics 365 Project Operations"](https://www.cloudfronts.com/blog/resource-management-in-dynamics-365-project-operations/), December 8, 2025 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| dynamicscrmgirl | Person |  | The invoicing checklist a project manager runs before a proforma: review contract performance, mark billing backlog lines ready to invoice, remember that only lines dated on or before the invoice date are included, and treat confirmed invoices as read only with corrections done by credit. Used in `quote-to-cash-design`. | ["Dynamics 365 Project Operations Part 5: Invoicing"](https://dynamicscrmgirl.wordpress.com/2021/08/24/dynamics-365-project-operations-part-5-invoicing/), August 24, 2021 | No license stated (paraphrased, linked) | 2026-11-27 |
| Sandeep Chaudhury | Person |  | An end to end walkthrough of the integrated deployment from lead to invoice: won quotes creating draft contracts, planning in the Project for the web engine, approvals, billing workbenches for time and material, milestones and retainers, and sales tax and revenue recognition handled in Finance. Used in `deployment-fit`. | ["Unify your Project centric business with Dynamics"](https://community.dynamics.com/blogs/post/?postid=f1850389-e999-4efa-b0da-7bcfc83d2218), Dynamics 365 Community, December 2020 | Terms of use of the Dynamics 365 Community (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Field notes on assessment structure, licensing traps and handoff to Microsoft's plugins. Only facts Microsoft documents publicly are included, and each is linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

Older community posts describe features that have since changed (for example product lines in integrated deployments). Where they differ from current Learn pages, the plugin follows Learn.

## Microsoft official plugins and services (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `Dataverse-skills` (dataverse), `power-platform-skills` (model-apps, power-automate), `skills-for-copilot-studio`, the Microsoft Learn, Dataverse and Dynamics 365 ERP MCP servers, and the Project Operations agents.

## Microsoft Learn (authoritative)

Deployment
- Determine your deployment type: https://learn.microsoft.com/dynamics365/project-operations/environment/determine-deployment-type
- Project Operations Core overview: https://learn.microsoft.com/dynamics365/project-operations/pro/project-operations-overview-lite
- Deploy Project Operations Core: https://learn.microsoft.com/dynamics365/project-operations/environment/lite-deployment
- Dual-write integration overview: https://learn.microsoft.com/dynamics365/project-operations/environment/resource-dual-write-overview
- Manufacturing deployment overview: https://learn.microsoft.com/dynamics365/project-operations/prod-pma/project-operations-prod-order-deployment-overview
- Move to the modern architecture: https://learn.microsoft.com/dynamics365/project-operations/prod-pma/move-to-modern-architecture
- Project Operations updates: https://learn.microsoft.com/dynamics365/project-operations/whats-new/project-operations-updates
- Removed or deprecated features: https://learn.microsoft.com/dynamics365/project-operations/whats-new/removed-depreciated-features-project
- Business Central and Dataverse: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/dataverse-integration-overview

Sales, pricing and billing
- Project contracts key concepts: https://learn.microsoft.com/dynamics365/project-operations/sales/contracts-key-concepts
- Project quotes key concepts: https://learn.microsoft.com/dynamics365/project-operations/sales/quotes-key-concepts
- Project price lists on contracts: https://learn.microsoft.com/dynamics365/project-operations/sales/contracts-manage-project-price-lists
- Pricing dimensions: https://learn.microsoft.com/dynamics365/project-operations/pricing-costing/pricing-dimensions-overview
- Billing hub: https://learn.microsoft.com/dynamics365/project-operations/proforma-invoicing/billing-hub
- Modern invoice form: https://learn.microsoft.com/dynamics365/project-operations/proforma-invoicing/modern-invoicing
- Subcontracting key concepts: https://learn.microsoft.com/dynamics365/project-operations/pro/subcontracting/key-concepts-subcontracting

Time, expense and approvals
- Time overview: https://learn.microsoft.com/dynamics365/project-operations/time/time-entry-overview
- Security and approvals: https://learn.microsoft.com/dynamics365/project-operations/approvals/approvals-security
- Team Member app: https://learn.microsoft.com/dynamics365/project-operations/team-member/project-operations-team-member

Resource management and planning
- Resource management key concepts: https://learn.microsoft.com/dynamics365/project-operations/resource-management/resource-management-key-concepts
- Resource management modes: https://learn.microsoft.com/dynamics365/project-operations/resource-management/resource-management-mode-overview
- Booking statuses: https://learn.microsoft.com/dynamics365/project-operations/resource-management/booking-status
- Project and task limitations: https://learn.microsoft.com/dynamics365/project-operations/project-management/project-and-task-limitations
- Project schedule APIs: https://learn.microsoft.com/dynamics365/project-operations/project-management/schedule-api-preview
- External scheduling: https://learn.microsoft.com/dynamics365/project-operations/project-management/external-scheduling

AI
- AI capabilities in Dynamics 365: https://learn.microsoft.com/dynamics365/copilot/ai-get-started
- Time Entry Agent: https://learn.microsoft.com/dynamics365/project-operations/time/enable-time-entry-agent
- Approvals Agent: https://learn.microsoft.com/dynamics365/project-operations/approvals/approvals-agent-intro
- Expense Agent: https://learn.microsoft.com/dynamics365/project-operations/expense/expense-agent-setup

Licensing
- Team Members license: https://learn.microsoft.com/dynamics365/get-started/team-members-license
- Project Operations pricing (Microsoft): https://www.microsoft.com/dynamics-365/products/project-operations/pricing
- Dataverse MCP FAQ: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp-faq

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
