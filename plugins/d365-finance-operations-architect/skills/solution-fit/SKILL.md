---
name: solution-fit
description: "Decide whether Dynamics 365 Finance and Supply Chain Management is the right ERP, or whether Business Central or Project Operations Core fits better, and which finance and operations apps, editions and touchpoints are in scope: Finance, Finance Premium, Supply Chain Management, Supply Chain Management Premium, Commerce (Store Commerce, Commerce Scale Unit, e-commerce), Project Operations integrated with ERP, and where Power Platform should carry the requirement instead of X++. Produces a fit recommendation that traces every choice to the assessment, with Microsoft Learn sources. WHEN: is Dynamics 365 Finance right for us, Finance or Business Central, which Dynamics 365 ERP, Supply Chain Management fit, do we need Commerce, Project Operations deployment type, Premium or standard edition, fit gap, scope the ERP."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Solution fit for finance and operations

Read the assessment file (`<customer>-fo-assessment.md`) first. Every recommendation must cite the assessment section or ID it rests on (for example A2, B3, D-4). If Tracks A and B are not done, say which answers are missing and run `assessment-interview` for them instead of guessing.

## Step 1: Is finance and operations the right ERP?

Microsoft positions Business Central as the business management solution for small and mid-sized organizations ([Business Central overview](https://learn.microsoft.com/dynamics365/business-central/welcome)) and Dynamics 365 Finance and Supply Chain Management for enterprise finance and operations. Learn does not publish a numeric cut-off. Weigh these signals from the assessment and present them as a table with the evidence for each:

| Signal | Leans to finance and operations | Leans to Business Central |
|---|---|---|
| Legal entities, countries, currencies (A2) | Many entities across countries, complex intercompany, consolidation, regulatory localizations at scale | One or a few entities, simpler intercompany |
| Supply chain depth (B1) | Advanced warehousing, process or mixed-mode manufacturing, planning optimization, transportation, quality and asset management at scale | Distribution, assembly and simpler manufacturing |
| Volume (B3) | High transaction volumes, many sites and warehouses, heavy batch processing | Moderate volume |
| Team and budget (E2, E3) | Partner plus X++ capability, multi-environment ALM, enterprise testing | Smaller team, faster time to value |
| Licensing (A3) | 20 or more full users (Learn's elastic compute example treats 20 as the minimum; confirm in the Licensing Guide) | Fewer users |

If the signals lean to Business Central, say so plainly, record it as a load-bearing decision for the sponsor, and hand the work to the `d365-business-central-architect` plugin in this marketplace when it is installed. Otherwise use Microsoft Learn for Business Central. Do not force finance and operations onto a small business because the conversation started there.

If the business is project-centric with no inventory or manufacturing and already runs another ERP for accounting, Project Operations Core may be enough (see Step 4).

## Step 2: Apps and editions

| Requirement | App | Edition question |
|---|---|---|
| General ledger, payables, receivables, cash and bank, fixed assets, budgeting, expense | Dynamics 365 Finance | Premium adds advanced business performance management, higher capacity and storage, and 1,000 Copilot Credits per user per month ([Finance pricing page](https://www.microsoft.com/en-us/dynamics-365/products/finance/pricing)). Learn exempts Finance Premium users from the 0.1 credit ERP MCP tool charge for non Copilot Studio agents ([MCP licensing](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp#licensing)). |
| Inventory, warehouse, procurement, sales, production, planning, transportation | Dynamics 365 Supply Chain Management | Premium adds full demand planning, capacity and storage, and 1,000 Copilot Credits per user per month ([SCM pricing page](https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management/pricing)). |
| Stores, POS, call center, e-commerce | Dynamics 365 Commerce | Store Commerce is the POS (MPOS deprecated in October 2023). Decide store topology per store: cloud Commerce Scale Unit, or self-hosted CSU for poor connectivity; offline needs Store Commerce with an offline database ([Store Commerce](https://learn.microsoft.com/dynamics365/commerce/dev-itpro/store-commerce), [CSU self-hosted](https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-system-begin)). e-commerce and headless are tenant add-ons on the Commerce pricing page. |
| Project sales, planning, resourcing, time and expense, project billing, revenue recognition | Dynamics 365 Project Operations | Choose the deployment type (Step 4). |

Present Premium versus standard as a cost comparison from `licensing-estimate`, not as a feature wish list. Premium is worth it when the included Copilot Credits, capacity or planning features would otherwise be bought separately.

## Step 3: Commerce touchpoints

Commerce changes the platform plan, so flag it early:

- Commerce projects still start in Lifecycle Services; the LCS project creation freeze for new customers does not apply to Commerce ([LCS freeze](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/lcs-project-creation-freeze)).
- Environments that use Commerce are not supported by the LCS to admin center migration preview, and the prerequisite check doesn't detect Commerce ([migration](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/migrate-lifecycle-services-environments-power-platform-admin-center)).
- Commerce Scale Unit, Store Commerce and e-commerce management in the Power Platform admin center are in preview for sandboxes; production stays in Lifecycle Services until general availability ([Commerce in the admin center](https://learn.microsoft.com/dynamics365/commerce/dev-itpro/commerce-power-platform-admin-center)).

## Step 4: Project Operations deployment type

From [Determine your deployment type](https://learn.microsoft.com/dynamics365/project-operations/environment/determine-deployment-type) and the [deployment model comparison](https://learn.microsoft.com/dynamics365/field-service/project-operations-integration-deployment-models):

| Deployment | Use when | Integration |
|---|---|---|
| Project Operations Core | Project planning, pricing, time, expense and proforma invoicing on Dataverse, with accounting elsewhere | No dual-write to Finance |
| Project Operations integrated with ERP | Customer invoicing, project accounting and revenue recognition in Finance; inventory in Supply Chain Management | Dual-write between Dataverse and Finance (setup, estimates and actuals, invoices, expense, subcontracting, vendor invoices) |
| Project Operations for manufacturing | Stocked and production order scenarios | Legal entity level configuration alongside resource based scenarios |

Integrated with ERP makes dual-write a load-bearing dependency: plan its maps, initial sync and monitoring in `integration-patterns`.

## Step 5: Where the requirement should not be X++

For each gap in B2, choose the lightest option that meets it, in this order, and record why:

1. Standard configuration or a feature in **Feature management**.
2. An ISV solution already maintained for the current service updates.
3. Power Platform on Dataverse over virtual tables or dual-write (approval apps, mobile capture, portals), designed with the `power-platform-architect` plugin.
4. An X++ extension (`extensibility-strategy`).

## Output

1. One paragraph: the recommended product and apps, and the single biggest reason.
2. The signal table from Step 1 with evidence and assessment IDs.
3. Apps and editions in scope, per legal entity if they differ.
4. Commerce and Project Operations decisions, if relevant.
5. Gap handling list (Step 5).
6. Open items that could change the fit, with owners.
7. Sources: Learn URLs checked, with the date.

Offer `architecture-decision-record` for the product fit decision; it is load-bearing.
