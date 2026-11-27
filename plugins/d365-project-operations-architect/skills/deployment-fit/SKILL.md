---
name: deployment-fit
description: "Choose how to deploy Dynamics 365 Project Operations and explain the trade-offs: Project Operations Core (Dataverse only, third-party ERP downstream), integrated with ERP (Dynamics 365 Finance and Supply Chain Management through dual-write), Project Operations for manufacturing scenarios and the move to the modern architecture for Project management and accounting users, Business Central as the ERP (its own Projects module, or Core plus a custom integration), and Planner premium or Project Online successors when Project Operations is more than the customer needs. Covers the Project for the web scheduling engine and its limits, Field Service project work, Lifecycle Services freeze, environments and agents. WHEN: Project Operations Core vs integrated, which Project Operations deployment, Project Operations with Finance, Project Operations with Business Central, do we need Project Operations or Planner premium, leaving Project Online, move to modern architecture, Project Operations Lite, dual-write for Project Operations."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Project Operations deployment fit

The deployment type decides where the ledger, tax, final invoice, expenses and inventory live, and whether dual-write is part of your life. Decide it first and record it as an ADR; switching later means reinstalling solutions, reworking pricing dimensions and migrating data.

## Inputs

Read `<customer>-po-assessment.md` (A1 to A4, C1, C3, D2, D3). If there is no assessment, ask at most five questions: who issues the final invoice and posts revenue, which ERP exists, whether projects consume stocked inventory, how many legal entities and currencies, and the largest project size. Read `../../references/platform-facts.md` before you recommend.

## Step 1: is Project Operations the right product?

| Need | Lean towards | Why |
|---|---|---|
| Plan and track work, simple task management, no project billing, costing or resourcing across a firm | **Planner premium** (Planner and Project plans) | Project for the web capabilities now live in Planner; Project Operations is more than needed |
| On premises or hybrid PPM with Project Web App | **Project Server Subscription Edition** | Keeps the classic PWA experience |
| Sell, staff, deliver, cost and bill projects, with resource and financial management | **Project Operations** | Quote to cash on Dataverse, pricing dimensions, Universal Resource Scheduling, proforma invoicing |
| Small or midsize company already on Business Central, projects billed from Business Central | **Business Central Projects** | Business Central's own project management may be enough; Project Operations adds pricing dimensions, resourcing and quote to cash on Dataverse |

Customers leaving Project Online (retired September 30, 2026) choose between these; there is no automatic migration. Record what happened to Project Online data.

## Step 2: choose the deployment type

| Situation | Deployment | Consequences | Source |
|---|---|---|---|
| A third-party ERP or accounting system issues final invoices, handles tax, rates and reimbursements; you want project sales, planning, pricing, time, expenses and proforma invoicing on Dataverse | **Project Operations Core** | No dual-write; proforma invoices go to the financial system through an integration you design; basic expense tracking only; Field Service can stay the inventory system of record | [Core overview](https://learn.microsoft.com/dynamics365/project-operations/pro/project-operations-overview-lite) |
| Dynamics 365 Finance (with or without Supply Chain Management) posts revenue, tax and final invoices; you need project accounting, revenue recognition, expense management with policies, subcontract purchasing | **Integrated with ERP** | Dual-write between one Dataverse and one finance and operations environment; project accountant work mostly in Finance; Finance licenses for those users | [Dual-write integration overview](https://learn.microsoft.com/dynamics365/project-operations/environment/resource-dual-write-overview) |
| Projects consume stocked inventory or production orders and the business runs on Finance and Supply Chain Management | **Manufacturing (production or stocked) scenarios** in Project management and accounting | Planning with work breakdown structures in Finance; consider whether the modern architecture covers your scenarios | [Manufacturing deployment overview](https://learn.microsoft.com/dynamics365/project-operations/prod-pma/project-operations-prod-order-deployment-overview) |
| Already on Project management and accounting and want Dataverse planning, resourcing and quote to cash | **Move to the modern architecture** (10.0.43 and later; richer from 10.0.45) | Close or complete legacy transactions as Microsoft lists, opt in the legal entity, enable dual-write; you cannot opt out after creating a project in Dataverse; test in a sandbox | [Move to the modern architecture](https://learn.microsoft.com/dynamics365/project-operations/prod-pma/move-to-modern-architecture) |
| Business Central is the ERP but you want Project Operations quote to cash and resourcing | **Core plus a custom integration to Business Central** | Learn documents no prebuilt Project Operations to Business Central integration; design it on Business Central's Dataverse integration (synchronization, virtual tables, webhooks, business events) and record it as an open item with the partner | [Business Central and Dataverse](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/dataverse-integration-overview) |

Practitioner walkthroughs of the integrated lead to invoice flow (credited to Sandeep Chaudhury) match the split above: sales, planning, time and approvals on Dataverse, with sales tax, revenue recognition and project accounting in Finance.

## Step 3: check the details that bite

1. **Scheduling engine.** Project for the web is the only task scheduling engine inside Project Operations. Check the largest project against the limits (3,000 tasks, 1,000 resources, 2,000 links, 15 years). Larger projects need external scheduling, which loses Copilot task generation and parts of generic resource fulfillment.
2. **Schedule APIs.** Integrations that edit the WBS must run as a user with a Microsoft Project license; application users cannot call the Project schedule APIs.
3. **Dual-write pairing** (integrated): one to one environments, matching sandbox pairs, Dual-write orchestration 2.3.1.15 or higher, initial sync order. Confirm the linked endpoint with `dataverse` `/dv-connect`.
4. **Core in an environment with dual-write solutions:** uninstall the Project Operations dual-write solutions and set **Solution Upgrade Behavior** to **Project Operations Core Only**.
5. **Administration:** new Lifecycle Services projects are frozen for new customers since February 16, 2026; plan finance and operations environments in the Power Platform admin center.
6. **Field Service:** project-linked work orders use the Field Service and Project Operations integration in either deployment; the legacy Field Service integration with finance and operations ends February 28, 2027. Hand field work to `d365-field-service-architect`.
7. **Analytics:** Export to Azure Data Lake stops November 30, 2026; use Link to Fabric (`fabric-powerbi-architect`).
8. **Region:** confirm Project Operations availability in the target region.

## Output

Write a deployment section or `<customer>-po-deployment.md` with: the recommendation in three to five plain sentences; a system of record table (opportunity, quote, contract, project plan, resources, time, expenses, materials, actuals, proforma invoice, final invoice, tax, revenue recognition, ledger, inventory); environment pairs with placeholders; the checks above with results; rejected options; open items. Offer an ADR for the deployment type and the system of record.
