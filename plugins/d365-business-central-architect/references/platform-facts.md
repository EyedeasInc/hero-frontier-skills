# Business Central online platform facts

Checked against Microsoft Learn on 2026-11-27. Cite the URL when you use a line, and re-check limits before a design depends on them: Microsoft states that limits can change.

## Topology

- One Microsoft Entra tenant holds environments; each environment is tied to one country or region (its localization and Azure region) and holds one or more companies. Source: [Infrastructure of Business Central online](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-environment-topology).
- The environment, not the company, is the unit for updates, copies, restores, throttling and notifications. Many companies in one environment make updates and copies slower and access harder to manage. Source: [Operational challenges with many companies per environment](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/environment-company-limit).
- Business Central online has no fixed limit on users or database size. The average customer has 20 to 30 full users; thousands of customers have more than 100 and some well over 1,000. Most databases are under 100 GB and some exceed 1 TB. Larger organizations commonly scale by adding environments. Source: [Service scalability](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/service-scalability).
- Sandboxes are for development and testing; you can publish from Visual Studio Code and attach a debugger. **Match production configuration** gives a sandbox a production-like database for 72 hours, up to three times per tenant per calendar month. Source: [Production and sandbox environments](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/environment-types).
- Partner Sandbox licenses are for partner tenants only, never for customer tenants or production use. Source: same.

## Update cadence

Source: [Update cycles](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/update-rollout-timeline) and [Service overview](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/service-overview#service-updates).

| Period | When | What it means |
|---|---|---|
| Preview | March and September | Create sandboxes on the preview version to test extensions. Preview sandboxes are removed 30 days after the release. |
| Update period | Starts at general availability (typically the first workday of April and October), lasts five calendar months | Admins schedule each environment's update on any date in the window. Failed attempts are retried seven days later. |
| Grace period | One month after the update period (September or March) | Updates cannot be moved later. |
| Enforced update | After the grace period | Extensions that block the update might be uninstalled (their data is kept). You cannot restore to a version in its grace or enforced period after a later update succeeds. |
| Minor updates | Every month except April and October | Regulatory and critical improvements. Available to existing environments about a week after release. |

- Every scheduled update and critical fix respects the maintenance window set per environment in the Business Central admin center. Service updates to shared platform components happen at low traffic times outside that control.
- Major updates also run the **Apps Update Cadence** for AppSource apps; minor updates update them only when the cadence is **With minor and major updates**.
- Before a major release, Microsoft runs automated technical validation of per-tenant extensions in production and emails the **Notification recipients**. Configure at least one recipient, or no email is sent. Source: [Update lifecycle for customizations](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/devenv-customization-update-lifecycle).
- Breaking changes are announced at least one year in advance. Source: [Maintain AppSource apps and per-tenant extensions](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/app-maintain).

## Web service limits (per user)

Source: [Operational limits](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/operational-limits-online), [Working with API limits](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/api-reference/v2.0/dynamics-rate-limits), [Service scalability](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/service-scalability).

| Limit | Value |
|---|---|
| Speed | 6,000 requests per 5 minute sliding window per user (HTTP 429 when exceeded) |
| Concurrency | 5 concurrent requests, plus 95 queued, per user |
| Max page size | 20,000 entities |
| Max `$batch` size | 100 operations |
| Max body size | 350 MB |
| OData operation timeout | 8 minutes (HTTP 408); request execution over 10 minutes returns 504 |
| Webhook subscriptions | 200 per environment |
| Job queue | 5 concurrent scheduled tasks per user |

Limits apply the same way to application users (service principals). Throughput grows by spreading the load across several users or Microsoft Entra applications, subject to licensing.

## Webhooks

Source: [Working with webhooks](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/api-reference/v2.0/dynamics-subscriptions).

- Register with a POST to `subscriptions`; the subscriber must echo `validationToken` with HTTP 200. Use `clientState` as a shared secret.
- Subscriptions expire after three days unless renewed with a PATCH, which repeats the handshake.
- Custom API pages are webhook enabled; the subscription URL must include the API publisher, group and version.
- The Business Central connector for Power Automate cannot process collection notifications: if an event creates or changes more than 1,000 records within 30 seconds, the flow is not triggered.

## Dataverse and Power Platform

Source: [Integrating Business Central with Dataverse](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/dataverse-integration-overview), [Virtual table admin reference](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/powerplatform/powerplat-admin-reference), [Synchronizing with Dataverse](https://learn.microsoft.com/dynamics365/business-central/admin-synchronizing-business-central-and-sales).

Four interaction types: data synchronization (copies data through couplings and integration table mappings), data virtualization (Dataverse virtual tables over Business Central API pages, full create, read, update and delete, nothing stored in Dataverse), data change events through webhooks, and business events.

- Virtual tables need the **Business Central Virtual Table** app from Marketplace in the Dataverse environment, and both environments must be in the same tenant.
- Standard synchronization maps Salesperson/Purchaser to User, Customer and Vendor to Account, Contact to Contact, Currency to Transaction Currency, with **Sync. Only Coupled Records** on by default.
- The Business Central connector is used by Power Apps, Power Automate, Copilot Studio and Azure Logic Apps through REST APIs. It is a Premium connector.

## Business Central MCP server

Source: [Configure the Business Central MCP server](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/configure-mcp-server).

- Endpoint `https://mcp.businesscentral.dynamics.com` (HTTP). Admins create configurations on the **Model Context Protocol (MCP) Server Configurations** page and need the **MCP - Admin** permission set.
- The built-in default configuration gives read-only, dynamic discovery of API pages and API queries the signed-in user may use. Create, modify, delete and actions need a configuration with **Unblock Edit Tools** on and per-object **Allow Create**, **Allow Modify**, **Allow Delete**, **Allow Actions**.
- Dynamic tool mode helps with client tool limits such as Copilot Studio's 70-tool limit. **Data Query Tools (Preview)** lets agents query the database directly.
- Active configurations are read-only; configurations export and import as JSON. Only top-level API pages work as tools (not ListPart or CardPart).

## Fabric and reporting

Source: [Data mirroring to Microsoft Fabric](https://learn.microsoft.com/dynamics365/business-central/admin-fabric), [Set up data mirroring](https://learn.microsoft.com/dynamics365/business-central/admin-set-up-fabric-mirroring), [Extract data from Business Central](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/devenv-extract-data).

- Fabric data mirroring is a production-ready preview: version 29.1 or later, the **Business Central Mirroring to Fabric** extension, an active Fabric capacity in the same tenant, up to 1,000 tables across companies. Mirroring copies data; it does not recreate FlowFields or Business Central calculations.
- Online has no direct database access. For extraction use Fabric mirroring or standard and custom APIs.

## Deprecations and dates to plan around

| Date | Change | Source |
|---|---|---|
| 2026 release wave 1 onward | Upload and install per-tenant extensions from the Business Central admin center or the Admin Center API. The **Extension Management** upload surface and the Automation API `extensionUpload` endpoint are deprecated. | [Deprecated features in the platform](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform) |
| 2027 release wave 1 (version 30.0) | **Extension Management** upload removed. Microsoft pages (any app with publisher Microsoft) can no longer be exposed as OData endpoints; copy the page into your own extension or use APIs. | same |
| Version 25.3 | Predefined configuration packages for setup and evaluation data deprecated; demo data comes from the Contoso Coffee demo data app. | Community source (Yun Zhu), see credits; verify on Learn |
| December 31, 2029 | Dynamics GP technical support ends; security updates until April 30, 2031. | [Migrate from Dynamics on-premises products](https://learn.microsoft.com/dynamics365/guidance/migrate/overview#migrate-from-dynamics-gp) |
| January 2028 | Dynamics NAV extended support ends. | same |
