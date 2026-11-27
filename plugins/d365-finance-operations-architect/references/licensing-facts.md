# Finance and operations licensing facts

Checked on 2026-11-27. The machine-readable copy is `skills/licensing-estimate/scripts/pricing.json`; if this page and that file disagree, the file wins and this page needs fixing. If more than three months have passed, re-check every source before quoting a figure.

The authoritative long-form sources are the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544) and the [Dynamics 365 Licensing Deck](https://go.microsoft.com/fwlink/?linkid=2279233). Microsoft Learn summarizes them and links to them. Contract terms (minimums, qualifying base offers, discounts, government and education terms) live in those documents and in the customer's agreement, not here.

## Prices: what is published and what needs a quote

Microsoft Learn publishes no list prices for Dynamics 365 finance and operations licenses. Microsoft's product pricing pages on microsoft.com show some per user figures, and each of those pages says the prices are for informational purposes only, may vary by country, region and currency, and that the actual price is shown at checkout. `pricing.json` holds them as US list prices and the calculator uses them by default, marked "pricing page reference". Label them as such, and replace them with the customer's quote before anyone budgets.

| License | Reference figure | Where it is shown | Status in the calculator |
|---|---|---|---|
| Dynamics 365 Finance | $210 per user per month, paid yearly | [Finance pricing page](https://www.microsoft.com/en-us/dynamics-365/products/finance/pricing) | US list price, used by default and labelled; a quote overrides it |
| Dynamics 365 Finance Premium | $300 per user per month, paid yearly, includes 1,000 Copilot Credits per user per month | Same page | Same |
| Dynamics 365 Supply Chain Management | $210 per user per month, paid yearly | [Supply Chain Management pricing page](https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management/pricing) | Same |
| Dynamics 365 Supply Chain Management Premium | $300 per user per month, paid yearly, includes 1,000 Copilot Credits per user per month | Same page | Same |
| Dynamics 365 Commerce | $210 per user per month, paid yearly | [Commerce pricing page](https://www.microsoft.com/en-us/dynamics-365/products/commerce/pricing) | Same |
| Commerce e-Commerce add-on | $4,000 per tenant per month, paid yearly | Same page | Same |
| Commerce headless add-on | $4,200 per tenant per month, paid yearly | Same page | Same |
| Dynamics 365 Project Operations | $135 per user per month, paid yearly | [Project Operations pricing page](https://www.microsoft.com/en-us/dynamics-365/products/project-operations/pricing) | Same |
| Attach licenses (Finance, Supply Chain Management, Commerce, Project Operations "Attach to Qualifying Dynamics 365 Base Offer") | Not shown | None | Quote needed |
| Dynamics 365 Team Members | Not shown | None | Quote needed |
| Dynamics 365 Operations - Activity | Not shown | None | Quote needed |
| Operations database and file capacity add-ons, Power Platform Request add-on packs | Not shown | None | Quote needed |
| Copilot Credits, pay-as-you-go | $0.01 per credit | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) (Learn) | Published; used directly |

Never fill a "quote needed" line from memory or from a blog. If the customer has no quote yet, the estimate says "incomplete" and lists the missing prices.

## How users are licensed

- **Named user, driven by security roles.** The license a user needs follows from the roles, duties and privileges assigned to them, not from what they actually click. A single write privilege can lift a user from Team Members or Operations - Activity to a full license. Source: [Prepare for user license validation](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/prepare-for-user-validation).
- **One base, then attach.** Each user gets one base license (the highest value app they need) and an attach license for each further app, for example Dynamics 365 Finance as base plus Dynamics 365 Supply Chain Management Attach. Assign base first, then attach. Sources: [Stay compliant with user licensing requirements](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement), [License usage summary](https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/sysadmin/security-gov-license-usage-summary).
- **Licenses that report in the admin center:** Commerce, Finance, Human Resources, Project Operations, Team Members, Operations - Activity, Operations (legacy) and Supply Chain Management. Source: [View license consumption](https://learn.microsoft.com/power-platform/admin/view-license-consumption-finops-apps).
- **Validation applies to production.** Users without the required assigned licenses can't sign in to production environments once per-user validation applies to the tenant; sandboxes are not validated. Assigning a license does not grant permissions; security roles still do. Source: [Prepare for user license validation](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/prepare-for-user-validation). Check the timing for the customer's own contract with their licensing partner.
- **Custom roles are where cost leaks.** Custom roles that combine privileges across Finance, Supply Chain Management and Commerce create attach requirements. Use **System administration** > **Security** > **Security governance** > **License usage summary**, **Security analysis** and the **Role license matrix** in the Power Platform admin center to find the privileges marked **Not Entitled**. Source: same page.
- **Minimum purchase.** Microsoft's elastic compute example on Learn labels 20 user licenses as the minimum. Confirm the current minimum and which licenses count toward it in the Licensing Guide. Source: [Elastic compute](https://learn.microsoft.com/power-platform/admin/unified-experience/elastic-compute).

## Capacity that comes with licenses

| What | Rule | Source |
|---|---|---|
| Power Platform Requests (PPR) | 500,000 per tenant with any Dynamics 365 purchase, plus 5,000 per assigned user license, plus 50,000 per add-on pack. One shared pool for Dataverse and finance and operations apps. | [Elastic compute](https://learn.microsoft.com/power-platform/admin/unified-experience/elastic-compute) |
| AOS compute (unified environments) | Each AOS instance needs 650,000 PPRs. Every sandbox and production environment gets at least 2 AOS (one interactive, one batch) and at most 80 (40 interactive, 40 batch). Unified developer environments have exactly one AOS. | Same |
| Operations database capacity | Accrued per base user subscription license; the accrual rose from 1.5 GB to 4 GB in December 2023. Default tenant capacity and the activity license accrual are in the Licensing Guide; read the tenant's actual figures in the Power Platform admin center. | [Finance and operations storage capacity](https://learn.microsoft.com/power-platform/admin/finance-operations-storage-capacity) |
| Pooling | Dataverse and Operations database capacity form one pool for enforcement; so do file capacities. Log capacity is Dataverse only. | [Capacity storage](https://learn.microsoft.com/power-platform/admin/capacity-storage) |
| New environments in the admin center | Need at least 1 GB of both operations and Dataverse database capacity available; there is no slot count. | [Unified admin overview](https://learn.microsoft.com/power-platform/admin/unified-experience/finance-operations-apps-overview) |
| Over entitlement | Exceeding storage entitlements does not stop the service today, but the license terms still require enough capacity, and Microsoft may suspend after notice. | [Finance and operations storage capacity](https://learn.microsoft.com/power-platform/admin/finance-operations-storage-capacity) |

## Agents and the Dynamics 365 ERP MCP server

Source for this section: [Use Model Context Protocol for finance and operations apps, Licensing](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp#licensing).

- **Copilot Studio agents:** each MCP tool call is billed as an *Agent Action* on the Copilot Studio rate card (5 Copilot Credits, [billing rates](https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management)); the MCP execution is included in that rate.
- **Other agent clients** (Microsoft Foundry, GitHub Copilot, Claude Code and others): 0.1 Copilot Credits per tool call for the MCP execution, plus the client's own token charges.
- **Premium exemption:** users licensed with Dynamics 365 Finance Premium or Supply Chain Management Premium are exempt from the 0.1 credit tool execution charge for agents built on clients other than Copilot Studio. Copilot Studio agents still bill per tool call for them.
- **Microsoft 365 Copilot users:** business to employee use of Copilot Studio agents is included when the user holds a Microsoft 365 Copilot license and the agent runs under that user's identity.
- **Agent identities:** an agent identity doesn't need a finance and operations user license when it is assigned the **System agent** security role and the agent is built in Copilot Studio or uses a Dynamics 365 ERP MCP server. Give it other roles for the permissions it needs. People who chat with an agent still need their own user license.

## Rules that catch people out

1. **Roles decide the license, not usage.** What a user could do counts, not what they did; review custom roles with User Security Governance before counting Team Members or Activity users.
2. **Attach requires a base.** An attach license sits on a qualifying base license. Confirm which licenses qualify as a base in the Licensing Guide.
3. **Multiplexing does not reduce licenses.** Pooling connections, rerouting or indirect access (for example, a Power App or portal exposing finance and operations data to people without a license) does not change who needs a license. Confirm edge cases with the Licensing Guide.
4. **Premium versus standard.** Premium editions include 1,000 Copilot Credits per user per month (pricing pages) and the MCP tool execution exemption (Learn). Compare total cost with the agent volume before choosing.
5. **Capacity is a tenant pool.** Sandboxes, copies and a second production all draw from the same database pool. Transaction-less copies reduce sandbox storage.
6. **LCS slots are not returned.** Migrating an environment to the Power Platform admin center doesn't free its Lifecycle Services slot; future provisioning is capacity based. Source: [Migrate from Lifecycle Services](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/migrate-lifecycle-services-environments-power-platform-admin-center).
7. **Copilot Credits for agents.** Prebuilt and custom agents need Copilot Credits (pricing pages), and an Azure subscription for pay-as-you-go billing.

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Reference figures from Microsoft's pricing pages are informational. Confirm with your Microsoft licensing partner before you budget."
