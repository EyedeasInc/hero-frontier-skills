# Power Platform licensing facts

Checked against Microsoft Learn on 2026-11-27. Prices are US list prices in USD, before any enterprise agreement, education, nonprofit or negotiated discount. Say so whenever you share a figure. The machine-readable copy is `skills/estimate-licensing/scripts/pricing.json`; if this page and that file ever disagree, the file wins and this page needs fixing.

If more than three months have passed since the date above, re-check the sources before quoting a figure. The authoritative long-form source is the [Power Platform Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2085130); Learn summarizes it.

## User and capacity licenses

| License | List price | What it covers | Source |
|---|---|---|---|
| Power Apps Premium | $20 per user per month ($12 with 2,000+ new user licenses) | Unlimited custom apps and Power Pages sites for that user, premium and custom connectors, Dataverse | [Licensing FAQ, Power Apps](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#power-apps) |
| Power Apps per app | $5 per user per app per month | One app (canvas and/or model-driven) or one Power Pages site in one environment; stackable | Same page. **End of sale to new customers from January 2, 2026 through some channels** ([pricing and SKUs](https://learn.microsoft.com/power-platform/admin/pricing-billing-skus)). Do not design a new solution around it without confirming the customer can still buy it. |
| Power Apps pay-as-you-go | $10 per active user per app per month | Users who open an app in a pay-as-you-go environment; users with Power Apps Premium, and Microsoft 365 users on apps with only standard connectors, are not counted | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) |
| Power Automate Premium | $15 per user per month | Cloud flows with premium connectors, attended RPA, process mining desktop, 40k actions per day | [Licensing FAQ, Power Automate](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#power-automate), [license types](https://learn.microsoft.com/power-platform/admin/power-automate-licensing/types) |
| Power Automate Process | $150 per bot or flow per month | One unattended bot, or a business-critical cloud flow (or flow group of up to 25 flows) usable by unlimited users, 250k actions per day | Same pages |
| Power Automate Hosted Process | $215 per bot per month | Process plus a Microsoft hosted machine for RPA | Same pages |
| Copilot Studio | Tenant capacity pack of 25,000 Copilot Credits per month; pay-as-you-go $0.01 per credit | Agents built in Copilot Studio; the user license for makers is $0 | [Copilot Studio licensing](https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing), [billing rates](https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management), [meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) |
| Power Pages | Capacity packs per site per month, or pay-as-you-go $4 per authenticated and $0.30 per anonymous active user per site per month | External and internal websites | Use the `pp-licensing` skill in the `power-pages-architect` plugin for the full calculation |

The capacity pack US list price is $200 per pack per month on Microsoft's [Copilot Studio pricing page](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio) (checked 2026-11-27); Learn does not state it. The page does not state the billing term, so confirm the commitment on the customer's quote, which always overrides the list price.

## Copilot Credits: how agents are metered

Rates per feature, from [Billing rates and management](https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management):

| Agent feature | Copilot Credits |
|---|---|
| Classic answer | 1 |
| Generative answer | 2 |
| Agent action (triggers, deep reasoning, topic transitions, computer use) | 5 |
| Tenant graph grounding | 10 |
| Agent flow actions | 13 per 100 actions |
| Text and generative AI tools: basic, standard, premium | 1 and 15 per 10 responses; premium 10 per 1,000 tokens |
| Content processing tools | 8 per page |

Points that change designs:

- Employee-facing agents used by people with a Microsoft 365 Copilot license, running under that user's identity, are not charged for these features. Autonomous runs (event triggers, flows starting the agent) are charged even when the organization has Microsoft 365 Copilot.
- A reasoning model adds the premium token meter on top of the feature rate, billed on every model call in the turn. Long instructions and big knowledge payloads multiply cost.
- Prepaid capacity is enforced at 125 percent of the tenant's prepaid credits: agents in environments without their own allocation or a pay-as-you-go plan stop responding. Agent flows are enforced separately.
- Power Automate cloud flows use Power Automate licensing, not Copilot Credits. Agent flows created in Copilot Studio use Copilot Credits.
- Microsoft publishes an [agent usage estimator](https://microsoft.github.io/copilot-studio-estimator/). Use it, or the calculator in this plugin, for a first estimate, and say it is an estimate.

## Dataverse capacity

| Source of capacity | Database | File | Log |
|---|---|---|---|
| Each Power Apps Premium license | +250 MB | +2 GB | 0 |
| Each Power Apps per app license | +50 MB | +400 MB | 0 |
| Each Power Automate Premium license | +250 MB | +2 GB | 0 |
| Each Power Automate Process license | +50 MB | +200 MB | 0 |
| Pay-as-you-go environment | first 1 GB free, then $48 per GB per month | first 1 GB free, then $2.40 per GB per month | $12 per GB per month from the first byte |

Every tenant with a Power Apps license also gets a default capacity; check the tenant's figure in the Power Platform admin center (**Licensing** > **Dataverse**) instead of assuming it. Dataverse and finance and operations database capacity form one pool for enforcement, and so does file capacity. Sources: [licensing FAQ, Dataverse](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#dataverse), [capacity storage](https://learn.microsoft.com/power-platform/admin/capacity-storage), [meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters).

## Rules that catch people out

- **Microsoft 365 seeded rights stop at standard connectors.** A Microsoft 365 license lets people use apps and flows that only use standard connectors. Dataverse, premium connectors and custom connectors need a premium license, a capacity license or pay-as-you-go for every user who runs the app or flow. Sharing an app does not license the person you share it with. Source: [pricing and SKUs](https://learn.microsoft.com/power-platform/admin/pricing-billing-skus).
- **Power Apps licenses include only in-context Power Automate.** A flow that serves the app (same data sources, triggered from the app) is covered. A flow that runs on its own, such as nightly data quality jobs, needs Power Automate Premium for its owner or a Process license. Source: [Power Automate licensing FAQ](https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs#power-apps-license-questions).
- **Automated and scheduled flows run under the owner's license; instant flows run under the person who triggers them.** A premium instant flow needs every runner licensed, or a Process license on the flow.
- **Multiplexing does not reduce licensing.** Pooling access through a service account, a single connection or an intermediate app does not remove the need to license the people who benefit. Read the multiplexing section of the [Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2085130) before proposing any such pattern.
- **Turning on managed environments makes every active user need a premium license, even for standard apps.** Qualifying licenses include Power Apps Premium, Power Automate Premium, Copilot Studio, Power Pages, qualifying Dynamics 365 Enterprise licenses, and the Power Apps, Power Pages and Copilot Studio pay-as-you-go meters. Microsoft has been notifying unlicensed users since June 2026 and, **from February 2027, unlicensed users cannot open apps in a managed environment.** Developer environments created by environment routing are managed, so the same rule applies there. Count this before you recommend managing the default environment or a broad shared environment. Sources: [managed environments licensing](https://learn.microsoft.com/power-platform/admin/managed-environment-licensing), [environment routing](https://learn.microsoft.com/power-platform/admin/default-environment-routing).
- **Dataverse for Teams is deprecated.** Do not propose it for new work. Upgrade existing ones before they are decommissioned. Source: [licensing FAQ, Dataverse for Teams](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#dataverse-for-teams).
- **Unmanaged developer environments and the Power Apps Developer Plan are deprecated, with suspension starting December 15, 2026.** Routed, managed developer environments are not affected. Source: [environment routing](https://learn.microsoft.com/power-platform/admin/default-environment-routing).
- **The pay-as-you-go Power Platform requests meter is not billed yet.** Linking an environment to Azure does not raise request entitlements; assign a Process license to a heavy flow instead. Source: [meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters).
