---
name: integration-patterns
description: "Design how Dynamics 365 Field Service integrates with finance, inventory and project systems: the Field Service and Project Operations integration (Project Operations Core or integrated with ERP, dual-write to Dynamics 365 Finance and Supply Chain Management), migrating off the legacy Field Service integration with finance and operations applications before February 28, 2027, dual-write versus virtual tables, the Business Central integration (Project or Project and Service type), SAP and other ERPs through Dataverse, Service Bus and Logic Apps, inventory journals, and the Dynamics 365 ERP and Dataverse MCP servers for agents. WHEN: integrate Field Service with Finance and Operations, Field Service ERP integration, Field Service inventory in Supply Chain Management, dual-write for Field Service, virtual entities, legacy finance and operations integration deprecation, Field Service and Business Central, Field Service and SAP, project-linked work orders, who issues the invoice."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Field Service integration patterns

Start from one question: **which system owns inventory, pricing, invoicing and the ledger?** Every pattern below follows from that answer. Record it as a load-bearing decision before drawing any interface.

## The date that drives everything

The Field Service integration with finance and operations applications is not available after **February 28, 2027**, and transitions to the Field Service and Project Operations integration. Environments that already use it keep it until then; new environments no longer see the **Install Finance and Operations** toggle. The Data Integrator templates for Field Service also end February 28, 2027. Never design new work on either. Source: [Feature deprecations](https://learn.microsoft.com/dynamics365/field-service/deprecations-field-service).

## Choose the pattern

| Customer landscape | Pattern | What it means | Source |
|---|---|---|---|
| Field Service only, simple truck stock, invoices from Field Service | **Field Service native** | Field Service is the system of record for inventory and billing; export to an accounting package if needed | [Inventory overview](https://learn.microsoft.com/dynamics365/field-service/inventory-purchasing-returns-overview) |
| Field Service plus Project Operations, no Microsoft ERP (or a third party ERP downstream) | **Project Operations Core** | Field Service keeps inventory; Project Operations owns estimates, actuals, approvals and proforma invoices; final invoice and ledger in an external process or ERP; no dual-write | [Deployment models](https://learn.microsoft.com/dynamics365/field-service/project-operations-integration-deployment-models) |
| Field Service with Dynamics 365 Finance and Supply Chain Management | **Project Operations integrated with ERP** | Supply Chain Management owns inventory and validation (Field Service hides inventory features and shows warehouses read only); Finance owns accounting, revenue recognition and the final invoice; dual-write between Dataverse and finance and operations. Only the installing user needs a Project Operations license when Project Operations is just the integration layer | [Integration overview](https://learn.microsoft.com/dynamics365/field-service/project-operations-integration), same deployment models page |
| Already on the legacy finance and operations integration | **Migrate** to the Project Operations integration | Plan before February 28, 2027; Microsoft publishes guidance to migrate legacy work orders | [What's new in the integration](https://learn.microsoft.com/dynamics365/field-service/project-operations-whats-new) |
| Business Central | **Business Central Field Service integration** | Through Dataverse: **Project** type maps work order products and services to project journal lines, resources to bookable resources, locations to warehouses; **Project and Service** type (Premium experience) also couples work orders with service orders. Synchronization is job queue based, not real time; Business Central virtual tables give live item availability | [Integrate with Field Service](https://learn.microsoft.com/dynamics365/business-central/admin-integrate-field-service) |
| SAP or another ERP | **Dataverse integration through middleware** | Microsoft's reference architecture uses Dataverse, Azure Service Bus, Logic Apps and API Management; inventory journals can carry Field Service inventory transactions to the ERP | [Field Service with SAP](https://learn.microsoft.com/dynamics365/guidance/reference-architectures/field-service-sap-architecture) |
| Supply Chain Management for warehouses, assets and purchase orders only | Two-way integration of warehouse, customer asset, purchase order and receipt tables | Users only need a license for the app they use | [Field Service and Supply Chain Management](https://learn.microsoft.com/dynamics365/field-service/supply-chain-field-service-integration) |

When the integration with Project Operations is on, native Field Service invoicing is suppressed for project-linked work orders and billing follows Project Operations. Hand the project and billing design to the `d365-project-operations-architect` plugin (`deployment-fit`, `quote-to-cash-design`).

## Dual-write or virtual tables

Both connect Dataverse and finance and operations apps ([unified developer overview](https://learn.microsoft.com/power-platform/developer/unified-experience/finance-operations-dev-overview)):

| Need | Use | Watch for |
|---|---|---|
| The same record must exist in both systems and stay in sync both ways (customers, products, project data) | **Dual-write** | One finance and operations environment to one Dataverse environment; integration keys must match on both sides; company striping; initial sync planning; the Project Operations integration depends on it |
| Read or update finance and operations data from Dataverse without copying it (item availability, on hand, vendor details) | **Virtual tables** | No local copy, so performance depends on the source; check security mapping |
| Bulk analytics | Neither: Link to Fabric | Hand to `fabric-powerbi-architect` |

## Agents and MCP

- The **Dataverse MCP server** (`<envUrl>/api/mcp`, or the `@microsoft/dataverse` local proxy) lets MCP clients read and write Field Service tables under the user's security roles. Charges apply for agents built outside Copilot Studio unless the user holds qualifying Dynamics 365 Premium or Microsoft 365 Copilot licenses. Source: [Dataverse MCP FAQ](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp-faq).
- The **Dynamics 365 ERP MCP server** exposes finance and operations data, forms and actions; outside Copilot Studio it bills 0.1 Copilot Credits per tool call, with exemptions for Finance Premium and Supply Chain Management Premium users. Source: [MCP for finance and operations apps](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp).
- **Service Agent** exposes Field Service MCP tools (preview, gated enrollment). Discover tools at runtime; names and inputs can change. Source: [Field Service MCP tools](https://learn.microsoft.com/dynamics365/field-service/service-agent-mcp-tools-overview).

## Interface design checklist

For each interface write: source and target, trigger and direction, volume per day, latency needed, the technology (built-in integration, dual-write, virtual table, Business Central sync, middleware), error handling and retry, monitoring owner, and the security identity it runs as. Use placeholders (`https://contoso.crm.dynamics.com`, `https://contoso.operations.dynamics.com`, `<envUrl>`).

Check before you finish:

1. Exactly one system of record per domain (customers, products, inventory, prices, invoices, ledger).
2. No dependency on the legacy finance and operations integration or Data Integrator templates.
3. Licensing for integration users and for anyone working in both apps (`licensing-estimate`).
4. Environment pairing: dual-write needs a one to one pairing; sandbox pairs mirror production. Use `dataverse` `/dv-connect` to confirm which finance and operations endpoint an environment is linked to.
5. Inventory transactions only happen online (inventory validation does not run offline).

## Output

An integration section or `<customer>-fs-integration.md`: the system of record table, the pattern chosen and why, an interface list, a migration plan if the legacy integration is in use, risks and open items. Offer an ADR for the system of record and the integration pattern.
