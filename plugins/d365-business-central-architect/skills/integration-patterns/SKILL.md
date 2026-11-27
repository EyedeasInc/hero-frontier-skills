---
name: integration-patterns
description: "Choose and design the integration pattern for each system around Dynamics 365 Business Central online: standard APIs v2.0 and custom API pages, webhooks, OData batch, the Power Platform connector for Power Automate, Power Apps and Copilot Studio, Dataverse synchronization and virtual tables, the built-in Dynamics 365 Sales integration, business events, the Business Central MCP server for AI agents, and Fabric data mirroring for analytics. Sizes each flow against per-user API limits and webhook rules, plans authentication with Microsoft Entra applications, and flags deprecated surfaces such as OData on Microsoft UI pages. WHEN: integrate Business Central with, Business Central API, webhooks, ecommerce integration, Dynamics 365 Sales integration, Dataverse virtual tables, Power Automate with Business Central, 429 too many requests, API limits, custom API, MCP server for Business Central, connect an agent to Business Central, Power BI from Business Central, Fabric mirroring, extract data from Business Central."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Integration patterns

For each system in the assessment's integration inventory (section C2), pick one pattern, size it against the documented limits, and name who owns failures. Facts and sources are in `../../references/platform-facts.md`; check Learn for anything not listed there.

## 1. Pick the pattern

| Need | Pattern | Notes |
|---|---|---|
| Another system reads or writes Business Central records | Standard APIs v2.0 (`/api/v2.0/companies(...)/...`) | Stable contract, versioned by Microsoft. Use `$filter` (for example on `lastModifiedDateTime` for incremental reads), `$select`, `$expand` and `$batch` (up to 100 operations). |
| A record shape the standard API lacks | Custom API page or API query in an extension | Own publisher, group and version in the URL. Arend-Jan Kauffmann documents that custom APIs default to schema version 2.0 from version 24, which changed enum values and special characters in responses and broke some integrations; test consumers against it (credited in `../../references/community-credits.md`). |
| React to changes instead of polling | Webhooks on API v2.0 or custom APIs | Handshake on create and renew, expire after three days unless renewed, 200 subscriptions per environment. Use `clientState` as a shared secret. Changes by users who cannot schedule job queues are notified only when another user changes the same table. |
| Low code automation, approvals, notifications | Power Automate with the **Dynamics 365 Business Central** connector | Premium connector. The connector cannot process collection notifications, so a flow does not trigger when more than 1,000 records change within 30 seconds; use an API consumer for bulk events. |
| Apps on Dataverse that need live Business Central data | Dataverse virtual tables (Business Central Virtual Table app) | No copy in Dataverse, full create, read, update, delete through API pages. Same tenant required. Each read is an API call, so mind limits and latency. |
| CRM records that must exist in both systems | Built-in Dataverse synchronization (couplings, integration table and field mappings) or the Dynamics 365 Sales integration | Standard mappings: Salesperson/Purchaser to User, Customer and Vendor to Account, Contact to Contact, Currency to Transaction Currency. **Sync. Only Coupled Records** is on by default. Decide the system of record per table before turning on bidirectional sync. |
| Event notifications into Dataverse or Power Automate | Business events | Delivered through the Dataverse connection with the Business Central Virtual Table app. Check the feature's current status on Learn before you rely on it. |
| AI agents (Copilot Studio, Microsoft Copilot, Visual Studio Code, other MCP hosts) | Business Central MCP server | Read-only discovery by default; writes need a configuration with **Unblock Edit Tools** and per-object permissions. See `copilot-and-agents`. |
| Analytics and reporting at scale | Fabric data mirroring (production-ready preview, 29.1 or later), or Power BI apps and the connector | Mirroring avoids API load on production; Eric Wauters makes that point (credited). Mirroring copies data only, so rebuild FlowField equivalents in the model. Size Fabric capacity with the `fabric-powerbi-architect` plugin. |
| File based partners (EDI, banks) | Partner app or middleware calling APIs | Business Central online has no file system or direct database access. |

Do not design new integrations on SOAP or OData endpoints over UI pages. From version 30.0 (2027 release wave 1), Microsoft pages can no longer be exposed as OData endpoints; use APIs ([Deprecated features in the platform](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform)). To discover what exists, version 29 adds an **API Overview** page that lists standard and custom APIs; Yun Zhu describes it (credited).

## 2. Size against the limits

Limits are per user (including application users) and per environment: 6,000 requests per five minute window, 5 concurrent plus 95 queued, 20,000 entities per page, 100 operations per batch, 8 minute operation timeout, 10 minute request execution limit.

For each flow, write down peak requests per five minutes and how they map to identities. Then:
- Handle 429 with retry and backoff, and 504 by splitting long requests. Microsoft states this is expected client behavior ([Working with API limits](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/api-reference/v2.0/dynamics-rate-limits)).
- Prefer webhooks over polling, batch writes, and select only the fields you need.
- If one identity cannot carry the peak, spread the load across several Microsoft Entra applications; Microsoft gives the example of seven applications carrying 42,000 requests per five minutes. Record the licensing question for the CSP partner (see `licensing-estimate`).

## 3. Authentication and ownership

- Service to service integrations use a Microsoft Entra application registered in the **Microsoft Entra Applications** page in Business Central with least privilege permission sets, one application per integration so you can trace, throttle and revoke separately.
- Every flow names an owner, a monitoring signal (telemetry, failed job queue entries, webhook renewal failures) and a retry or replay plan.
- Keep integrations inside the same Microsoft Entra tenant where the feature requires it (virtual tables, Fabric mirroring).

## Output format

1. **Integration table:** system, direction, data, volume at peak, latency, pattern, identity, owner, failure handling.
2. **Limit check:** requests per five minutes per identity against 6,000, with the plan for any flow near the limit.
3. **System of record** per shared table (customers, contacts, items, prices) and the conflict rule.
4. **Deprecation check:** any planned use of UI page OData, SOAP or other surfaces Microsoft is removing.
5. **Open items and sources** with Learn URLs and the date checked.

Hand Power Platform build work to Microsoft's `power-automate`, `dataverse` and `copilot-studio` plugins through `build-handoff`.
