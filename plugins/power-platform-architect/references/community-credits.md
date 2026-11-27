# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Tim Hanewich | Person |  | The idea of a component cheat sheet keyed to user needs (external access, data, internal process, legacy data, orchestration, conversation, reporting) and a phased flow from requirements to architecture narrative. We extended it to code apps, native mobile, licensing, ALM and governance. | [`power-platform-architect` skill](https://github.com/github/awesome-copilot/tree/main/skills/power-platform-architect), github/awesome-copilot, April 17, 2026 | MIT | 2026-11-27 |
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, propose options, record, draft; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions. Borrowed for Power Platform and credited in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot, August 14, 2026 | MIT | 2026-11-27 |
| Benedikt Bergmann | Person | MVP | Moving downstream environments to managed solutions; working with connection references; environment-centric versus source-centric ALM. | [benediktbergmann.eu](https://benediktbergmann.eu/): posts of February 4, 2025, October 7, 2024 and March 26, 2024 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Matthew Devaney | Person |  | Agreeing canvas app coding standards up front: naming, comments, error handling, theming, form and gallery patterns, performance. | ["Power Apps Coding Standards for Canvas Apps"](https://www.matthewdevaney.com/power-apps-coding-standards-for-canvas-apps/), 2024 edition | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Shane Young | Person | Microsoft MVP; PowerApps911 | Choosing the Power Platform tool by the job; canvas delegation habits (StartsWith over Search on SharePoint, collections are not delegable, data row limit of 1 while testing); canvas performance patterns (lean OnStart with Concurrent, the N+1 gallery problem, large SharePoint lists, bulk work in Power Automate); error handling with IfError, App.OnError and logging through a user-defined function; responsive layouts with containers. Videos verified from their descriptions and chapter lists, not transcripts. Used in `references/field-notes.md` and `select-components`. | ["9 Power Platform Tools: Use the right tool for the right problem!"](https://www.powerapps911.com/post/9-power-platform-tools-use-the-right-tool-for-the-right-problem), PowerApps911 blog, December 5, 2023; YouTube: ["Mastering Delegation in Power Apps"](https://www.youtube.com/watch?v=2FQoTp6RXwc), ["Power Apps StartsWith Filter to avoid Delegation"](https://www.youtube.com/watch?v=ldhy2MhqGiQ), ["5 Power Apps Performance Tips"](https://www.youtube.com/watch?v=T6Kl8MGCL5E), ["Patch Failed? How to Handle Errors in Power Apps with IfError"](https://www.youtube.com/watch?v=SqrdTE3aMcw), ["Catch the Unknown: Using OnError in Power Apps"](https://www.youtube.com/watch?v=hfOaMsc92ZE), ["Stop Losing Power Apps Errors: Log them with User Defined Functions"](https://www.youtube.com/watch?v=52MaOxURrqQ), ["Power Apps Responsive Design"](https://www.youtube.com/watch?v=ht-hJs5AmE8); status from his [Sessionize profile](https://sessionize.com/shane-young/) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Reza Dorrani | Person | Microsoft; Principal Program Manager, Power CAT | Choosing the app type from the job (canvas, model-driven, code apps, Copilot apps); delegation and canvas performance tips; Try, Catch and Finally error handling in Power Automate with run after, result() and a link to the failed run. Verified from his video descriptions, not transcripts. Used in `references/field-notes.md` and `select-components`. | YouTube: ["Which Power App Should You Build? Canvas vs Model-Driven vs Code Apps vs Copilot"](https://www.youtube.com/watch?v=DHqj4BskVgU), November 2, 2026; ["DELEGATION in Power Apps"](https://www.youtube.com/watch?v=2cKcylsGlPg), January 29, 2024; ["Power Apps Performance Optimization Tips"](https://www.youtube.com/watch?v=_2jDGqtqqi8), February 23, 2021; ["Error Handling in Power Automate flows: Try Catch Scope Action"](https://www.youtube.com/watch?v=qLADf8ne5qQ), October 31, 2022; status from his [Sessionize profile](https://sessionize.com/reza) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Tomas Prokop | Person | Microsoft MVP, Business Applications; co-founder of NETWORG | How Dataverse import options decide deployment speed (single-step upgrade as the default, overwrite of unmanaged customizations off so change detection stays on, skipping unchanged versions, two-step stage and apply only for data migrations), removing components across two releases, solution layers versus solution containers and preferred solutions, choosing one publisher and prefix early, including only changed table assets, when to move to Package Deployer and what its hooks, version skips and logs do, and the catalog for servicing window conflicts. From his governance strategy session: scale governance to solution risk (bi-modal IT) with executive buy-in. From his developer ALM workshops: source control as the single source of truth with disposable development and test environments. Used in `alm-strategy`, `governance-dlp` and `references/field-notes.md`. | ["Dataverse solution component types"](https://blog.networg.com/dataverse-solution-component-types/), ["Making Dataverse solution imports fast"](https://blog.networg.com/making-solution-imports-fast/) and ["Package Deployer for solutions, data and migrations"](https://blog.networg.com/package-deployer-solutions-data-migrations/), NETWORG blog, updated April 20, 2026; session abstracts ["Lessons learned from governance strategy projects"](https://sessionize.com/s/prokopus/lessons-learned-from-governance-strategy-projects/123042) and ["Developer ALM lab: source control, build system and CI/CD"](https://sessionize.com/s/prokopus/developer-alm-lab-source-control-build-system-and-/133179); status from his [Sessionize profile](https://sessionize.com/prokopus) | No license stated (paraphrased, linked) | 2026-11-27 |
| Elliot Margot | Person |  | Choosing between Agent Builder, Copilot Studio and Microsoft Foundry by owner, channel, logic, support model and growth path. | ["Agent Builder, Copilot Studio, or Azure AI Foundry: How We Decide for Every Client"](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/), Microsoft 365 and Power Platform Community blog, May 21, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Field notes on canvas coauthoring, code app and native app gotchas, Copilot Studio harness choice, AI environment switches, ALM gates. Only facts that Microsoft documents publicly are included, and each is linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `power-platform-skills` (canvas-apps, code-apps-preview, mobile-app, power-apps-mobile-extension, model-apps, pcf, mcp-apps, power-automate, power-pages, process-intelligence), `Dataverse-skills` (dataverse), `skills-for-copilot-studio`, `copilot-studio-plugin` (mcs-assistant), `power-cat-skills` (powercat-architecture-advisor, powercat-governance), the Copilot Studio MCP server and the Microsoft Learn MCP server. All are MIT licensed.

## Microsoft Learn (authoritative)

Licensing and capacity
- Power Platform licensing FAQs: https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq
- Licensing overview (pricing and SKUs): https://learn.microsoft.com/power-platform/admin/pricing-billing-skus
- Types of Power Automate licenses: https://learn.microsoft.com/power-platform/admin/power-automate-licensing/types
- Power Automate licensing FAQ: https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs
- Pay-as-you-go meters: https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters
- Dataverse capacity storage: https://learn.microsoft.com/power-platform/admin/capacity-storage
- Copilot Studio licensing: https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing
- Copilot Studio billing rates: https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management
- Manage Copilot Credits and capacity: https://learn.microsoft.com/power-platform/admin/manage-copilot-studio-copilot-credits-capacity
- Managed environments licensing: https://learn.microsoft.com/power-platform/admin/managed-environment-licensing
- Request limits and allocations: https://learn.microsoft.com/power-platform/admin/api-request-limits-allocations

Environments and governance
- Tenant environment strategy: https://learn.microsoft.com/power-platform/guidance/adoption/environment-strategy
- Environment routing: https://learn.microsoft.com/power-platform/admin/default-environment-routing
- Environment groups: https://learn.microsoft.com/power-platform/admin/environment-groups
- Managed environments overview: https://learn.microsoft.com/power-platform/admin/managed-environment-overview
- Secure the default environment: https://learn.microsoft.com/power-platform/guidance/adoption/secure-default-environment
- Data policy strategy: https://learn.microsoft.com/power-platform/guidance/adoption/dlp-strategy
- Connector classification: https://learn.microsoft.com/power-platform/admin/dlp-connector-classification
- Advanced connector policies: https://learn.microsoft.com/power-platform/admin/advanced-connector-policies
- CoE Starter Kit transition to the admin center: https://learn.microsoft.com/power-platform/guidance/coe/starter-kit
- Inventory: https://learn.microsoft.com/power-platform/admin/power-platform-inventory
- Actions (advisor): https://learn.microsoft.com/power-platform/admin/power-platform-advisor

ALM
- ALM basics: https://learn.microsoft.com/power-platform/alm/basics-alm
- Environment strategy for ALM: https://learn.microsoft.com/power-platform/alm/environment-strategy-alm
- Organize solutions: https://learn.microsoft.com/power-platform/alm/organize-solutions
- Git integration: https://learn.microsoft.com/power-platform/alm/git-integration/overview
- Pipelines in Power Platform: https://learn.microsoft.com/power-platform/alm/pipelines
- Extend pipelines: https://learn.microsoft.com/power-platform/alm/extend-pipelines
- Solution checker enforcement: https://learn.microsoft.com/power-platform/admin/managed-environment-solution-checker

Architecture
- Power Platform Well-Architected: https://learn.microsoft.com/power-platform/well-architected/
- Dataverse overview: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro
- Code apps overview: https://learn.microsoft.com/power-apps/developer/code-apps/overview
- Power Automate limits: https://learn.microsoft.com/power-automate/limits-and-config
- Cloud Adoption Framework, AI agent adoption strategy: https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/technology-solutions-plan-strategy

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
