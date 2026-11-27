# Project Operations licensing facts

Checked on 2026-11-27. Prices are US list prices in USD from Microsoft's official pricing pages and Learn, before any enterprise agreement, nonprofit, government or negotiated discount. Say so whenever you share a figure. The machine-readable copy is `skills/licensing-estimate/scripts/pricing.json`; if this page and that file disagree, the file wins.

Contract terms live in the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544). Learn summarizes it; the guide decides.

## What Microsoft publishes, and what needs a quote

| License | Published list price | Notes | Source |
|---|---|---|---|
| Dynamics 365 Project Operations | $135 per user per month, paid yearly (sold through **Contact us**) | Full user: project managers, resource managers, project accountants in Dataverse, salespeople doing project quotes | [Project Operations pricing](https://www.microsoft.com/dynamics-365/products/project-operations/pricing) |
| Dynamics 365 Team Members | Not published (quote needed) | Project Operations Team Member app: time entry, expense entry (Core), material usage, approvals, extensibility up to 15 entities | [Team Member app](https://learn.microsoft.com/dynamics365/project-operations/team-member/project-operations-team-member), [Team Members license](https://learn.microsoft.com/dynamics365/get-started/team-members-license) |
| Dynamics 365 Finance, Supply Chain Management (integrated with ERP) | $210 per user per month each, paid yearly; US list price, a quote overrides it | Finance users such as project accountants who work in finance and operations | [Finance pricing](https://www.microsoft.com/en-us/dynamics-365/products/finance/pricing), [Supply Chain Management pricing](https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management/pricing), Licensing Guide |
| Attach licenses (a second qualifying Dynamics 365 app for the same user) | Not published | Base then attach sequencing is documented; attach prices are not | [Base then attach](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement) |
| Business Central Essentials or Premium | $80 (Essentials) and $110 (Premium) per user per month, paid yearly, from Microsoft's [Business Central pricing page](https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing), which calls them informational; not on Learn; sold through Cloud Solution Providers, whose quote overrides them | When Business Central is the ERP | [Business Central licensing](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/deployment/licensing) |
| Planner Plan 1, Planner and Project Plan 3 and Plan 5 | Not captured here | For Planner premium outside Project Operations; Project for the web customizations need at least Planner Plan 1 for project managers | [Licenses for Project for the web customizations](https://learn.microsoft.com/project-for-the-web/licensing-custom-solutions-layered-on-project-for-the-web) |
| Copilot Credits, pay-as-you-go | $0.01 per credit | Prebuilt agents need credits; the Project Operations license does not include them | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters), pricing page |
| Copilot Studio capacity pack (25,000 credits) | $200 per pack per month, US list price; a quote overrides it | | [Copilot Studio pricing](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio) |
| Power Apps Premium (custom build comparison) | $20 per user per month | Only when comparing with a custom build | [Power Platform licensing FAQ](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#power-apps) |

`d365_project_operations` in `pricing.json` carries the published list price ($135 per user per month, paid yearly) and matches the same key in the frontier-engineer plugin, as the repository validator requires. A customer quote passed with `--price` replaces it and the line is labelled as a quote.

## Rules that catch people out

- **Team Members cover designated scenarios only.** The Team Member app (formerly Project Resource Hub) covers time, expenses (Core), material usage and approvals. Team Members do not give access to custom applications or to the full Project Operations app; users who try other apps see a license error. Source: [Team Members license](https://learn.microsoft.com/dynamics365/get-started/team-members-license).
- **The Time Entry Mobile App (preview)** works for users with a Team Member or full Project Operations license. Source: [Time Entry Mobile App](https://learn.microsoft.com/dynamics365/project-operations/time/time-entry-mobile-app).
- **Approvers.** Approving project entries requires being a project team member flagged as approver with the **Project Approver** role; non-project entries go to the submitter's manager. Check which license each approver persona needs in the Licensing Guide. Source: [Security and approvals](https://learn.microsoft.com/dynamics365/project-operations/approvals/approvals-security).
- **Project schedule APIs need a Microsoft Project license** on the calling user; application and integration users cannot call them. Budget a licensed user for integrations that edit the WBS.
- **No Project desktop client.** The Project Operations license does not include the Project desktop client.
- **Copilot Credits are extra** for prebuilt and custom agents. Dataverse MCP tool calls from agents built outside Copilot Studio are charged unless the user holds qualifying Dynamics 365 Premium or Microsoft 365 Copilot licenses. Source: [Dataverse MCP FAQ](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp-faq).
- **Field Service integration.** When Field Service uses Project Operations only as the integration layer with Finance and Supply Chain Management, only the installing user needs a Project Operations license; managing project tasks needs one. Source: [Field Service integration with Project Operations](https://learn.microsoft.com/dynamics365/field-service/project-operations-integration).
- **Managed environments.** Project Operations qualifies as a premium license. Source: [managed environments licensing](https://learn.microsoft.com/power-platform/admin/managed-environment-licensing).
- **Multiplexing does not reduce licensing.** Collecting time in another tool and loading it through an integration user does not remove the need to license the people who benefit. Read the multiplexing section of the Licensing Guide first.
