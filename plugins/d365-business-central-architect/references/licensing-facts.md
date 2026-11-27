# Business Central licensing facts

Checked against Microsoft Learn and Microsoft's Business Central pricing page on 2026-11-27. Re-check before you rely on any line, and cite the URL next to every statement you give a customer. Contract terms live in the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544); Learn summarizes it and does not replace it.

## How Business Central online is sold

- Licenses are bought only through the Cloud Solution Provider (CSP) program, and a CSP reseller can sell only within its CSP region. Source: [Licensing in Business Central](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/deployment/licensing), [Get started as a reseller](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/get-started-online).
- Online customers sign the Microsoft Customer Agreement; there are no separate online license terms. Online customers do not pay for objects, and partners usually support them through delegated admin rather than extra licenses. Online adds two cost lines that on-premises does not have: extra production environments (Additional Environment Add-on) and database capacity. Source: [Get started as a reseller](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/get-started-online#preparing-for-business-central-online).
- Permissions come from entitlements tied to the user's Microsoft Entra service plan, not from a license file. Source: [Licensing in Business Central](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/deployment/licensing).

## License types

| License | What Learn says it is for | Notes |
|---|---|---|
| Essentials | Full user, all common business functionality | Cannot sign in to a company whose **Experience** is **Premium**. |
| Premium | Full user, everything in Essentials plus Manufacturing and Service Management | Only Premium (or Evaluation) users can switch a company's **Experience** to **Premium**. Selecting Premium does not assign licenses. Source: [Enable premium features](https://learn.microsoft.com/dynamics365/business-central/ui-experiences). |
| Team Member | Limited write access: read data, approve workflows, update select information | Adds no database capacity. |
| Device | Shared device such as point of sale, shop floor or warehouse; concurrent users up to the number of device licenses | Users are members of the Entra security group named exactly **Dynamics 365 Business Central Device Users**; they need no individual license. A device user cannot be the first user to sign in. Device users can run job queue tasks, and each running task occupies a device license. Source: [Device licenses](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/deployment/licensing#device-licenses). |
| External Accountant | A third-party accountant | Essentials or Premium lets a customer procure up to three External Accountant licenses per tenant at no charge. Source: [Accountant experiences](https://learn.microsoft.com/dynamics365/business-central/finance-accounting#inviting-a-third-party-accountant-to-your-business-central). |
| Microsoft 365 | Read-only access to Business Central data shared in Microsoft Teams, as an addition to an organization that already has Essentials or Premium | Not a Business Central license and gives no web client access. Source: [Access with Microsoft 365 licenses FAQ](https://learn.microsoft.com/dynamics365/business-central/admin-access-with-m365-license-faq). |

When a user holds more than one license, the greater use rights win. Source: [Access with Microsoft 365 licenses FAQ](https://learn.microsoft.com/dynamics365/business-central/admin-access-with-m365-license-faq).

## Prices

| Item | Published price | Where | Status |
|---|---|---|---|
| Business Central Essentials | $80.00 per user/month, paid yearly | [Business Central pricing](https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing) | US list price used by the calculator. Microsoft states the page is informational and may not reflect the actual list price; actual price at checkout or from the CSP partner, whose quote overrides it. Learn publishes no price. |
| Business Central Premium | $110.00 per user/month, paid yearly | same | same |
| Business Central Team Members | $8.00 per user/month, paid yearly | same | same |
| Device | Not published | | Customer quote |
| Additional Environment Add-on | Not published | | Customer quote |
| Database Capacity (1 GB), (100 GB), Overage (1 GB) | Not published | | Customer quote |
| Copilot Credits, pay-as-you-go | $0.01 per Copilot Credit | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) | Learn |
| Copilot Studio capacity pack (25,000 Copilot Credits) | $200 per pack per month | | [Copilot Studio pricing](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio), US list price checked 2026-11-27; a quote overrides it |

The calculator holds the Business Central user prices in `items` as US list prices (identical to the other plugins in this repository that share the keys), keeps a copy in `published_list_prices`, and labels them as informational list prices. A CSP quote always replaces them.

## Environments and storage

- Essentials and Premium subscriptions include one production and three sandbox environments per customer. Each Additional Environment Add-on adds one production environment, three sandbox environments and 4 GB of tenant-wide database capacity. The quota applies when you create, copy or restore an environment. Source: [Managing capacity](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-capacity).
- Default database capacity is 80 GB per tenant, shared by all environments, plus 3 GB per Premium license, 2 GB per Essentials license and 1 GB per Device license. Team Members add nothing. Exceeding the limit blocks creating environments but does not stop transactions. Source: same.
- Capacity add-ons: Database Capacity (1 GB), Database Capacity (100 GB), Database Capacity Overage (1 GB, only for customers with at least one 100 GB add-on), Additional Environment Add-on. Source: same.
- All licensed users can reach all companies in all environments of the tenant by default; restrict with permissions. Source: [Plan the number of environments](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-capacity#plan-the-number-of-environments).

## Power Platform and Power BI around Business Central

- The **Dynamics 365 Business Central** connector is a Premium connector. Users of apps and flows that use it need premium coverage. Source: [Power Platform licensing FAQs](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq).
- Dynamics 365 Business Central is listed among the Dynamics 365 licenses that give premium Power Apps and Power Automate usage rights for managed environment purposes. The scope of those rights (for example, whether an app must stay in the Business Central context) is defined in the Power Platform Licensing Guide; record an open item for the licensing partner rather than assume. Source: [Managed environment licensing](https://learn.microsoft.com/power-platform/admin/managed-environment-licensing).
- Users who read Power BI reports with Business Central data need a paid Business Central license (Essentials, Premium or Team Member). Installing and distributing the Business Central Power BI apps needs Power BI Pro or Premium Per User; free viewers work only when content sits in Premium capacity or Fabric F64 or larger. Source: [Power BI apps FAQ](https://learn.microsoft.com/dynamics365/business-central/across-powerbi-apps-faq).

## Copilot and agents

- Copilot in Business Central is included with the license at no extra cost; Microsoft notes that fair use policies, quotas or pricing might come later. Source: [Copilot FAQ](https://learn.microsoft.com/dynamics365/business-central/copilot-overview).
- Billable agent capabilities: Expense Agent (preview), Payables Agent, Sales Order Agent, and designing and coding agents (preview; billing events to be announced). They bill Copilot Credits through prepaid Copilot Credit packs or pay-as-you-go; prepaid capacity is consumed first, and the tenant's credits are shared with other Microsoft services. Source: [Manage consumption-based billing](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-manage-consumption-billing).

| Agent | Event | Copilot Credits |
|---|---|---|
| Sales Order Agent | Analyze incoming email | 2 |
| | Attachment with no sales data (per attachment) | 2 |
| | Attachment with sales data (per attachment) | 5 |
| | Check item availability | 5 |
| | Create or update sales quote | 5 |
| | Create or update sales order | 5 |
| | Generate response email | 2 |
| Payables Agent | Process invoice (10 agent actions) | 50 |
| | Process invoice line | 5 |
| Expense Agent (preview, from November 2026) | Process expense with receipt | 25 |
| | Approval policy per category, if enabled | 15 |

- Expense users who work only in the Expense Agent web app, email or Microsoft Copilot chat need no Business Central license and are charged in Copilot Credits; anyone who signs in to Business Central for expense work needs at least Team Member; posting and paying needs Essentials or Premium. Source: [Manage employee expenses](https://learn.microsoft.com/dynamics365/business-central/expense-management/expense-management-overview#licensing-requirements).
- Payables Agent trial mode processes the first 50 invoices free. When credits run out, agents stop processing but stay scheduled, and they work through the backlog when credits return. Source: [Set up Payables Agent](https://learn.microsoft.com/dynamics365/business-central/payables-agent-setup).
