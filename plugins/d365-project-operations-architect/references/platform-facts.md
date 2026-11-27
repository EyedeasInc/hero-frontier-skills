# Project Operations platform facts, dates and limits

Checked against Microsoft Learn on 2026-11-27. If more than three months have passed, re-check the linked pages (use the Microsoft Learn MCP tools when available) before you repeat a date. Microsoft Learn wins over anything here.

## Deployment types

| Deployment | Runs on | Covers | Final invoice and ledger | Source |
|---|---|---|---|---|
| **Project Operations Core** (also called Lite) | Dataverse only | Project-based sales on Dynamics 365 Sales, planning with the Project for the web scheduling engine, multidimensional pricing and costing for labor, category pricing for expenses, Universal Resource Scheduling, time and basic expense tracking, proforma invoicing to send to a financial system | A third-party ERP or financial system; sales tax, exchange rates, reimbursements and non-project expenses also live there | [Project Operations Core overview](https://learn.microsoft.com/dynamics365/project-operations/pro/project-operations-overview-lite) |
| **Project Operations integrated with ERP** (resource and non-stocked scenarios) | Dataverse plus Dynamics 365 Finance (and Supply Chain Management when inventory is involved), connected by dual-write | Everything in Core, plus project accounting, revenue recognition, expense management with policies, sales tax and exchange rates, subcontract purchase orders and vendor invoices in Finance | Finance | [Dual-write integration overview](https://learn.microsoft.com/dynamics365/project-operations/environment/resource-dual-write-overview) |
| **Project Operations for manufacturing (production or stocked) scenarios** | Finance and Supply Chain Management (Project management and accounting) | Work breakdown structures, stocked inventory for projects, sales and marketing module, cost and bill rates, project resource management, expense management, revenue recognition | Finance | [Manufacturing deployment overview](https://learn.microsoft.com/dynamics365/project-operations/prod-pma/project-operations-prod-order-deployment-overview) |

- Start a new deployment with Microsoft's guided installation flow; it routes to the right admin portal. Source: [Determine your deployment type](https://learn.microsoft.com/dynamics365/project-operations/environment/determine-deployment-type).
- **Move to the modern architecture:** from Finance 10.0.43, legal entities that use Project management and accounting can opt in to the Dataverse based architecture; from 10.0.45 existing projects can be completed while new projects are created in Dataverse. After a new project is created in Dataverse you cannot opt out. Test in a sandbox first. Source: [Move to the modern architecture](https://learn.microsoft.com/dynamics365/project-operations/prod-pma/move-to-modern-architecture).
- To run Core in an environment that already has dual-write solutions, uninstall the Project Operations dual-write solutions and set **Solution Upgrade Behavior** to **Project Operations Core Only**; removing company pricing dimensions needs a Microsoft support ticket. Source: [Deploy Project Operations Core](https://learn.microsoft.com/dynamics365/project-operations/environment/lite-deployment).
- Dual-write is one finance and operations environment to one Dataverse environment, and Project Operations integrated with ERP needs Dual-write orchestration version 2.3.1.15 or higher. Sources: [dual-write FAQ](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/dual-write/dual-write-faq), [Project Operations updates](https://learn.microsoft.com/dynamics365/project-operations/whats-new/project-operations-updates).

## Dates that change designs

| Date | What happens | What to do | Source |
|---|---|---|---|
| August 1, 2025 | Microsoft Project for the web retired as a standalone product; its capabilities continue in Microsoft Planner (Planner premium). Inside Project Operations, Project for the web remains the only task scheduling engine. | Say "Planner premium" for standalone work management; inside Project Operations say "the Project for the web scheduling engine" | [Project for the web service description](https://learn.microsoft.com/office365/servicedescriptions/project-online-service-description/project-web-service-description), [PSA end of life FAQ](https://learn.microsoft.com/dynamics365/project-operations/psa/psa-eol-faq) |
| February 16, 2026 | New Lifecycle Services project creation is frozen for new customers of Finance, Supply Chain Management and Project Operations; administration moves to the Power Platform admin center (an exception process exists) | Plan integrated deployments in the Power Platform admin center | [Removed or deprecated platform features](https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/removed-deprecated-features-platform-updates) |
| September 30, 2026 | Microsoft Project Online retired | Customers leaving Project Online choose between Planner premium, Project Server Subscription Edition and Project Operations; there is no automatic migration | [Project Online service description](https://learn.microsoft.com/office365/servicedescriptions/project-online-service-description/microsoft-project-online-service-description) |
| November 30, 2026 | Export to Azure Data Lake permanently stops for finance and operations apps | Use Azure Synapse Link or Link to Fabric for analytics (hand to `fabric-powerbi-architect`) | Removed or deprecated platform features |
| February 28, 2027 | The legacy Field Service integration with finance and operations applications ends and transitions to the Field Service and Project Operations integration | Field service work billed through projects uses the Project Operations integration | [Field Service deprecations](https://learn.microsoft.com/dynamics365/field-service/deprecations-field-service) |

Project Service Automation has evolved into Project Operations; customers still on it need Project Operations licenses for all active users before upgrading, and the Project Operations license does not include the Project desktop client. Source: [Upgrade from Project Service Automation](https://learn.microsoft.com/dynamics365/project-operations/psa/upgrade-project-operations-non-stocked).

## Limits worth quoting

| Area | Limit | Source |
|---|---|---|
| Work breakdown structure per project | 3,000 tasks, 1,000 resources, 2,000 successor links, 15 years duration, 10 custom fields, 20 checklist items per task | [Project and task limitations](https://learn.microsoft.com/dynamics365/project-operations/project-management/project-and-task-limitations) |
| Per task | 10 hierarchy levels, 20 links, 50 assigned resources, leaf task up to 1,250 days | Same page |
| Project schedule APIs | Only users with a Microsoft Project license can call them (not application, system or integration users); 200 operations per OperationSet; 10 open OperationSets per user | [Project schedule APIs](https://learn.microsoft.com/dynamics365/project-operations/project-management/schedule-api-preview) |
| Externally scheduled projects | No Copilot task generation, limited generic resource fulfillment, quote and contract line import capped at 500 tasks | [External scheduling](https://learn.microsoft.com/dynamics365/project-operations/project-management/external-scheduling) |
| Project price lists | No overlapping date effectivity; overlapping price lists price the transaction at zero | [Manage project price lists on contracts](https://learn.microsoft.com/dynamics365/project-operations/sales/contracts-manage-project-price-lists) |
| Team Member app extensibility | Up to 15 entities | [Team Member app](https://learn.microsoft.com/dynamics365/project-operations/team-member/project-operations-team-member) |

## AI capabilities

| Capability | Status | Notes | Source |
|---|---|---|---|
| Copilot for project (WBS generation from a name and description, risks, status reports), Copilot in time entry | Available | Not available on externally scheduled projects | [AI capabilities in Dynamics 365](https://learn.microsoft.com/dynamics365/copilot/ai-get-started) |
| Time Entry Agent | Production-ready preview | Needs version 4.140.0.239 or later; an admin activates flows, enables the feature and publishes the agent from Copilot Studio | [Enable the Time Entry Agent](https://learn.microsoft.com/dynamics365/project-operations/time/enable-time-entry-agent) |
| Approvals Agent | Production-ready preview | Reviews time, expense and material entries against uploaded policy documents; marks entries **Ready for approval** or **Needs review** | [Approvals Agent](https://learn.microsoft.com/dynamics365/project-operations/approvals/approvals-agent-intro) |
| Expense Agent | Production-ready preview | Integrated with ERP and manufacturing deployments only; reads receipts from a shared mailbox through flows and Dataverse virtual entities | [Expense Agent](https://learn.microsoft.com/dynamics365/project-operations/expense/expense-agent-setup) |

Production-ready previews are subject to supplemental terms of use; say so in any design that relies on them. Prebuilt agents need Copilot Credits, which the Project Operations license does not include (Microsoft's pricing page states this).
