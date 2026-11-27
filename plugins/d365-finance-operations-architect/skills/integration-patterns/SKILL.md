---
name: integration-patterns
description: "Choose the integration pattern for each finance and operations data flow: dual-write, virtual tables (virtual entities), OData, custom X++ services, Data management framework (package API, recurring integrations), business events and data events, Link to Microsoft Fabric and Azure Synapse Link for analytics, middleware (Logic Apps, Service Bus, API Management) and hybrid on-premises systems. Applies volume, latency, direction and ownership rules, flags deprecated paths (Export to Data Lake stops November 30, 2026; BYOD has no date but should not be used for new work), and designs error handling and monitoring. WHEN: integrate Dynamics 365 Finance with, dual-write or virtual tables, OData or DMF, business events, real-time integration, nightly batch import, integrate with Sales or Field Service, replace Export to Data Lake, BYOD replacement, integration architecture for finance and operations."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Integration patterns for finance and operations

Read the integration list in the assessment (D2, D4). For each flow you need: source, target, direction, records per day and per peak hour, latency the business needs, system of record, and who is alerted when it fails. Missing values become open items.

## Step 1: Pick the pattern per flow

| Need | Pattern | Use | Avoid when | Source |
|---|---|---|---|---|
| Same record mastered in Dataverse apps and the ERP (customer and account, product, vendor, project, sales order) | Dual-write | Near real time, bidirectional, synchronous copy with table maps, initial sync, pause and catch up | High volume transactional loads; financial posting entities (Microsoft's reference architecture excludes them from dual-write) | [Dual-write overview](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/dual-write/dual-write-overview), [reference architecture](https://learn.microsoft.com/power-platform/architecture/reference-architectures/finance-and-operations-dataverse) |
| Power Platform or Dataverse apps need to read or act on ERP data without copying it | Virtual tables | Full CRUD through the entity endpoint, no data copy; cloud only | Bulk analytics; on-premises (use the Data Management REST API instead) | [Virtual entities](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/power-platform/virtual-entities-overview), [implementation guide](https://learn.microsoft.com/dynamics365/guidance/implementation-guide/integrate-other-solutions-guidance-product) |
| React to a business process step (invoice posted, order confirmed) | Business events | Decoupled notifications to Event Grid, Event Hub, Service Bus, Power Automate, Logic Apps, HTTPS | Shipping full documents in the payload; keep it small and call back for detail | [Integration patterns TechTalk](https://learn.microsoft.com/dynamics365/guidance/techtalks/integrate-finance-operations-overview) |
| React to a record change | Data events | Create, update, delete notifications | Bulk updated entities; update events are heavier | Same |
| Low volume synchronous read or write from another app | OData on data entities | Simple CRUD, immediate consistency | Large reads and bulk loads (slow, throttled) | Same; community: Tayfun Sertan Yaman |
| Synchronous call that runs business logic | Custom X++ service | Flexible contracts, fast | Large transfers without paging; anywhere asynchronous would do | Same; community: Denis Trunin |
| Bulk or scheduled import and export | Data management framework: package API, recurring integrations | High volume, staging, error tracking, scheduled exchange | Real time needs | Same |
| Analytics and reporting copies | Link to Microsoft Fabric (recommended) or Azure Synapse Link | No-copy, near real time Delta tables in OneLake; or export to your own storage | Operational write-back | [Transition from legacy services](https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-transition-from-fno) |
| Agents acting on ERP data | Dynamics 365 ERP MCP server | Security trimmed data, form and action tools | Bulk integration | `copilot-and-agents` |
| On-premises systems | Middleware (Service Bus, Logic Apps, BizTalk) with the patterns above | Buffering, retries, secure connectivity | Point to point calls from on-premises into OData at volume | [Hybrid integration](https://learn.microsoft.com/dynamics365/guidance/reference-architectures/finance-operations-hybrid-integration) |

Virtual tables, dual-write, business events and data events are complementary; most solutions combine them and should minimize copied data ([Power Platform integration](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/power-platform/overview)).

## Step 2: Retire deprecated paths

- **Export to Azure Data Lake** retired November 1, 2024 and stops permanently on November 30, 2026, with no extensions. Move to Link to Microsoft Fabric or Azure Synapse Link; the shapes are the same, so downstream pipelines can stay ([removed features](https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/removed-deprecated-features-platform-updates)).
- **BYOD** has no retirement date, but Microsoft recommends Synapse Link or Fabric link ([transition FAQ](https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-transition-faq)).
- **Delta Lake (Parquet) in Azure Synapse Link** closes to new customers October 15, 2026 and ends December 2027; choose Link to Microsoft Fabric for Delta output ([Delta Lake export](https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-delta-lake)).
- **Field Service Data Integrator templates** end February 28, 2027.

Hand analytics design to the `fabric-powerbi-architect` plugin (`link-to-fabric`).

## Step 3: Practitioner rules (paraphrased, credited)

From Tayfun Sertan Yaman's comparison of integration options and Denis Trunin's service integration design (see community credits). Where they differ from Learn, Learn wins.

- OData is fine for simple CRUD but slow for large reads; use DMF for volume.
- Synchronous services raise coupling; use them only when asynchronous is not an option.
- One input contract per integration with a shared output contract (success flag, message, data) keeps services consistent; throw exceptions in X++ and let the framework return a failure.
- Choose a logging level for production that you can afford to store; full payload logging is for diagnosis.
- An API gateway such as Azure API Management in front of services helps with throttling, keys and monitoring.
- Dual-write is mature but adds validation on both sides and is hard to debug; keep it for shared masters, not for volume.

## Step 4: Non-functional design

- **Volume and compute:** heavy OData, custom service or virtual table traffic triggers elastic AOS scale up; PPRs also set Power Platform request limits ([elastic compute](https://learn.microsoft.com/power-platform/admin/unified-experience/elastic-compute)). Put the peak volumes in the design.
- **Identity:** Microsoft Entra application registrations with least privilege roles; no shared user accounts. Multiplexing does not reduce licensing.
- **Errors:** for each flow, define retry, dead letter, replay and who is alerted.
- **Monitoring:** Application Insights for finance and operations, DMF job history, dual-write activity and error logs.
- **Service downtime:** integrations must tolerate servicing windows.

## Output

1. Flow table: flow, pattern, direction, volume, latency, owner, error handling.
2. Deprecated paths found and their replacement.
3. Middleware and identity design.
4. Open items and an ADR for the integration architecture (load-bearing).
