---
name: quote-to-cash-design
description: "Design the Dynamics 365 Project Operations quote to cash flow: project quotes and revisions, contracts and contract lines, billing methods (time and material, fixed price with milestones), not-to-exceed limits, advances and retainers, multicustomer contracts, price lists and pricing dimensions (role, organizational unit, custom dimensions, amount or markup), cost and sales price lists, transaction classes and categories, time, expense and material capture, approvals and the Approvals Agent, actuals, the billing backlog, proforma invoicing in the billing hub, and where final invoicing, tax and revenue recognition happen for Core versus integrated deployments. WHEN: Project Operations contracts, billing methods, time and material vs fixed price, not to exceed, pricing dimensions design, role prices, price lists, project invoicing, proforma invoice, billing backlog, time and expense design, approvals in Project Operations, revenue recognition, quote to cash."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Quote to cash design

Pricing and billing decisions are the hardest to change after go-live: every estimate, actual and invoice line is priced from them. Design them with finance in the room and record them as ADRs.

## Inputs

From the assessment: deployment type and system of record (A3, `deployment-fit`), contract types (B2), pricing and costing (B3), time and approvals (D1), expenses and materials (D2), invoicing, tax and revenue recognition (D3). Confirm the deployment type first; Core and integrated deployments differ after the proforma invoice.

## 1. Quotes and contracts

- Billing methods are **time and material** (sales follow cost; not-to-exceed limits can cap actual revenue but not estimated revenue) and **fixed price** (sales independent of cost; invoiced through milestones). Map each contract type from B2 to contract lines with one billing method each; a contract can mix lines. Source: [contract key concepts](https://learn.microsoft.com/dynamics365/project-operations/sales/contracts-key-concepts).
- **Transaction classes:** Time, Expense, Material carry cost and sales; Fee is revenue only.
- Work entities (projects, tasks) link to billing entities (contract lines). Decide whether billing is per project, per task or per line.
- **Multicustomer contracts** split invoices by agreed percentages (public sector, OEM and partner funding).
- Winning a quote creates a contract and copies project price lists with the contract name and date, creating custom pricing for that contract.
- Advances, retainers and task-based billing exist; check which apply in your deployment type before designing around them.

## 2. Pricing and costing

- **Pricing dimensions** define both cost and sales price. By default, role and resourcing organizational unit apply to cost and sales. Add custom dimensions (for example work location or overtime) only when rates truly vary by them, and follow Microsoft's documented order: solution, custom fields and entities, add fields to price setup and transactional entities, set them as dimensions, update plug-in attributes. Source: [pricing dimensions](https://learn.microsoft.com/dynamics365/project-operations/pricing-costing/pricing-dimensions-overview).
- Small firms (roughly 20 to 30 billable resources) sometimes price per **bookable resource**; that becomes hard to maintain as the workforce grows. Prefer roles. Source: [fields as pricing dimensions](https://learn.microsoft.com/dynamics365/project-operations/pricing-costing/use-existing-field-pricing-dimension).
- **Amount based or markup based** pricing; decide per dimension set.
- **Price lists:** cost price lists by contracting unit, sales price lists per currency, customer specific lists copied to contracts. Project price lists cannot overlap in date effectivity; overlapping lists price the transaction at zero. Design a rate change calendar.
- Subcontracted resources are costed from the purchase price list on the subcontract (role and bookable resource dimensions).

Write a pricing matrix: dimension, applies to cost, applies to sales, values, owner, change frequency.

## 3. Capture: time, expense, material

- Time is recorded against project, task or summary level; non-project time (vacation, admin) routes to the user's manager. Team members use the **Project Operations Team Member** app (time, expenses in Core, material usage, approvals) or the Time Entry Mobile App (preview). Copilot in time entry and the Time Entry Agent (production-ready preview) can draft entries from assignments and bookings.
- Expenses: Core offers basic project expense tracking; integrated deployments use Finance expense management with policies and receipt capture, and the Expense Agent (production-ready preview, integrated and manufacturing deployments only).
- Materials: material usage logs on projects and tasks; in integrated deployments stocked items and procurement come from Supply Chain Management.

## 4. Approvals

- Project entries are approved by project team members flagged as **Project Approver**; non-project entries by the submitter's manager; **Project Approver Admin** bypasses the rules and should be rare. Source: [security and approvals](https://learn.microsoft.com/dynamics365/project-operations/approvals/approvals-security).
- The **Approvals Agent** (production-ready preview) checks entries against uploaded policy documents (one per entry type) and marks them **Ready for approval** or **Needs review**. Write the policies as numbered rules; a person still approves.
- Approved entries create cost and unbilled sales actuals.

## 5. Invoice

- **Proforma invoicing** on Dataverse: build invoices from the billing backlog, using the billing hub or the modern invoice form, where not-to-exceed status can be reevaluated per transaction. Sources: [billing hub](https://learn.microsoft.com/dynamics365/project-operations/proforma-invoicing/billing-hub), [modern invoice form](https://learn.microsoft.com/dynamics365/project-operations/proforma-invoicing/modern-invoicing).
- A practical checklist before each invoice run (credited to dynamicscrmgirl): review contract performance, mark lines ready to invoice, remember that only lines dated on or before the invoice date are included, and treat confirmed invoices as read only, correcting with credits.
- **After the proforma:**

| Deployment | Final invoice, tax, revenue recognition | Design work |
|---|---|---|
| Core | External ERP or accounting system | Integration that sends confirmed proforma invoices (and actuals if needed) to the ERP; tax and exchange rates there |
| Integrated with ERP | Finance through dual-write: invoice proposals, sales tax, posting, revenue recognition, intercompany | Project cost and revenue profiles, categories per legal entity, posting setup, revenue recognition method per contract type |

## Checks before you finish

1. Every contract type in B2 maps to billing methods and invoice frequency.
2. One pricing model, owned by finance, with no overlapping price list dates.
3. Approval rules cover project and non-project entries, and an exception path exists.
4. The step after proforma is designed for the chosen deployment.
5. Licensing: who needs full Project Operations, Team Members or Finance (`licensing-estimate`).
6. Previews (Time Entry, Approvals, Expense agents) are labelled with a risk owner and Copilot Credits budgeted.

## Output

A quote to cash section or `<customer>-po-quote-to-cash.md`: contract mapping table, pricing matrix, capture and approval design, invoicing flow per deployment, integration points, open items. Offer ADRs for the pricing dimension set and the invoicing system of record.
