---
name: integration-patterns
description: "Design how Dynamics 365 Sales connects to the rest of the estate: Exchange server-side synchronization and Dynamics 365 App for Outlook, Teams collaboration, the Teams dialer and conversation intelligence, Business Central or Supply Chain Management (dual-write prospect to cash) for products, prices, quotes and orders, Customer Insights Journeys for lead hand-off and consent, Customer Insights Data profiles in Sales, LinkedIn Sales Navigator, and custom integrations. Names the system of record for each data domain, the direction and latency of each flow, prerequisites, licensing, and deprecated paths to avoid. WHEN: integrate Dynamics 365 Sales with Outlook, server-side sync, track emails, Teams integration, Teams dialer, call recording, conversation intelligence setup, Business Central integration, dual-write quotes and orders, ERP integration for Sales, marketing to sales handoff, Customer Insights Journeys leads, consent sync, Customer Insights Data in Sales, LinkedIn Sales Navigator integration."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Integration patterns for Dynamics 365 Sales

Start every integration from the system of record decided in the assessment (C1, D1 to D4). For each flow, write down: source, target, direction, trigger, latency, who owns failures, and the license it needs. Prefer Microsoft's standard integrations over custom code; check `../../references/deprecations-and-dates.md` before reusing an older pattern.

## Microsoft 365

### Exchange and Outlook

- **Server-side synchronization** is the email integration for Sales: it syncs email, appointments, contacts and tasks with Exchange, supports folder tracking, and needs no Outlook client open ([set up email](https://learn.microsoft.com/dynamics365/sales/configure-email)). Mailboxes must be configured, approved, tested and enabled.
- **Dynamics 365 App for Outlook** with server-side synchronization is the supported way to see and track Dynamics 365 data in Outlook on the web, desktop and mobile. Do not design with the legacy Dynamics 365 for Outlook add-in ([deploy the app](https://learn.microsoft.com/dynamics365/outlook-app/deploy-dynamics-365-app-for-outlook)).
- Server-side synchronization is also a prerequisite for: the Sales agent saving Outlook emails and meetings to Dynamics 365, the Sales Qualification Agent sending outreach, and relationship insights from Exchange (the native Exchange integration for relationship intelligence is deprecated).
- Sync is not instant: mailboxes sync roughly every 2 to 12 minutes depending on activity. Tracking or setting a regarding record syncs immediately.

### Teams

- **Teams dialer** for calls from Sales Hub (and from custom model-driven apps when configured). The preview Sales Hub Dialer was removed in July 2026.
- **Conversation intelligence** on Teams calls: needs Teams, Teams Phone, a Calling Plan or Direct Routing, and phone numbers for every seller; recording policies by security role; storage in Microsoft-provided storage or your own Azure storage; insights stored in Dataverse ([set up conversation intelligence](https://learn.microsoft.com/dynamics365/sales/fre-setup-ci-sales-app)). The customer must tell callers they are recorded and get consent where the law requires; record that obligation as a constraint with an owner.
- **Teams meetings:** the Sales agent produces meeting recaps; Dynamics 365 Sales provides real-time call insights, summaries logged to the record, manager dashboards and coaching ([conversation intelligence FAQ](https://learn.microsoft.com/dynamics365/sales/faq-conversation-intelligence)).
- Do not design around linking records to Teams channels (deprecated May 2026) or **Add to Dynamics 365** from Teams chat (deprecated January 2026).

## ERP: products, prices, quotes and orders

Decide first which system is the **price master** and which creates customers.

| ERP | Standard pattern | Notes |
|---|---|---|
| Dynamics 365 Business Central | Built-in Business Central integration with Dynamics 365 Sales: customers, contacts, items, price lists, sales orders, inventory availability ([use Sales from Business Central](https://learn.microsoft.com/dynamics365/business-central/marketing-integrate-dynamicscrm)) | Business Central integrates only with Dynamics 365 Sales; other apps that change the Sales data model (for example Project Service Automation) can break it. |
| Dynamics 365 Supply Chain Management or Finance | **Dual-write** prospect to cash: quotes and orders created in either app, prospects converted to customers, Supply Chain Management can be the price master ([prospect to cash](https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/dual-write-prospect-to-cash)) | Set **Use system pricing calculation** and line item discounts in Sales, or enable the newer pricing integration; keep separate number sequences in each app; site and warehouse are required on lines. |
| Other ERP | Custom integration: Power Automate for low volume, Azure Integration Services for high volume and IT-owned flows, or virtual tables for read-only lookups | Hand Azure designs to the `frontier-engineer` plugin if available. Count API request limits and Power Automate licensing (flows outside the Sales context need their own licenses). |

## Marketing and customer data

### Customer Insights Journeys

- Outbound marketing is being removed; design only with **real-time journeys** ([outbound removal notes](https://learn.microsoft.com/dynamics365/customer-insights/journeys/outbound-removal-notes)). Marketing lists are a Sales table and still work in real-time journey segments.
- **Lead hand-off:** real-time journeys qualification marks leads sales ready from live scoring models; then assign the lead to a seller, start a sales sequence, or trigger a journey for qualified leads ([qualify leads](https://learn.microsoft.com/dynamics365/customer-insights/journeys/real-time-marketing-qualify-leads)). Agree the threshold and the acceptance step with sales and marketing, and record who owns it.
- **Consent:** decide which system owns consent per channel. Journeys does not update Contact Point Consent by itself when people reply STOP or START to text messages, so plan a flow to keep it in sync (a gap Amey Holden documents, credited in `../../references/community-credits.md`). The Sales Qualification Agent keeps its own opt-out records for agent emails ([agent consent](https://learn.microsoft.com/dynamics365/guidance/reference-architectures/sales-qualification-agent)); make sure the two do not contradict each other.
- LinkedIn lead generation was removed in December 2024; a custom integration is the only route.

### Customer Insights Data

- Show unified profiles, measures, predictions and activity timelines in Sales with the **Customer Card Add-in** or the timeline integration ([Customer Card Add-in](https://learn.microsoft.com/dynamics365/customer-insights/data/customer-card-add-in)). Ingest Dynamics 365 contacts and accounts through the Dataverse connector so profiles map back by `contactid` or `accountid`, and add every Sales user who sees the card as a Customer Insights Data user.
- It is licensed per tenant with capacity add-ons; price from the customer's quote.

## LinkedIn Sales Navigator

- The Dynamics 365 Sales integration needs Microsoft Relationship Sales or a LinkedIn Sales Navigator Advanced Plus license. It shows LinkedIn profiles, mutual connections and decision makers in the Sales Hub and Sales Professional apps ([integrate Sales Navigator](https://learn.microsoft.com/dynamics365/sales/linkedin/integrate-sales-navigator)).
- Confirm the edition with LinkedIn; Learn pages are not consistent about which edition Relationship Sales includes.

## Data policies

Copilot in Dynamics 365 Sales and the sales agents need connectors such as Microsoft Dataverse, Microsoft Copilot Studio and Direct Line channels in Copilot Studio allowed together (see `copilot-and-agents`). Check the environment's data policies before go-live and hand policy design to `power-platform-architect` (`governance-dlp`).

## Output

1. **Integration map:** a table with source, target, data, direction, trigger, latency, owner of failures, license; a Mermaid diagram if useful.
2. **System of record per domain** (accounts, contacts, products, prices, quotes, orders, invoices, consent).
3. **Prerequisites checklist:** server-side synchronization, Teams Phone, storage for recordings, dual-write maps, Customer Insights users, data policies.
4. **Deprecated paths avoided**, with the replacement.
5. **Open items** for anything the customer has not decided.
6. **Build handoff:** `power-automate` for flows, `dataverse` for columns and keys used by integrations, configuration checklists for server-side synchronization, conversation intelligence and the LinkedIn solution.
