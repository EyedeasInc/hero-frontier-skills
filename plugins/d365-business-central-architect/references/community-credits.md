# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official tooling come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so. None of the sources below uses a NonCommercial license.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, propose options, record, draft; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions. Used in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Stefano Demiliani | Person | MVP | AppSourceCop skips breaking change checks on obsolete, Internal and OnPrem objects unless you turn on the matching validation settings and set a baseline version (`extension-strategy`). Keep the maintenance window at a low impact time and watch Message Center, because cluster level platform updates can briefly interrupt outside it (`assessment-interview`, `architecture-reviewer`). Give each agent its own identity, owner and least privilege permission sets enforced in Business Central, treat incoming documents as hostile, show approvers evidence, and be able to stop, trace and restore before go-live (`copilot-and-agents`). | [Checking for breaking changes on obsoleted, internal and OnPrem objects](https://demiliani.com/2025/07/22/dynamics-365-business-central-checking-for-breaking-changes-on-obsoleted-internal-and-onprem-objects/), July 22, 2025; [Service update to .NET 10 and upgrade window](https://demiliani.com/2026/11/04/dynamics-365-business-central-service-update-to-net-10-and-upgrade-window/), November 4, 2026; [Giving an AI agent the keys to Business Central](https://demiliani.com/2026/11/04/giving-an-ai-agent-the-keys-to-business-central-practical-security-tips/), November 4, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Freddy Kristiansen | Person |  | A per-tenant extension environment chain of development, QA with continuous deployment, a customer acceptance copy of production and production, where production only receives released builds through a manual, approved deployment. Used in `extension-strategy` and `build-handoff`. | [Deployment Strategies and AL-Go for GitHub](https://freddysblog.com/2022/05/06/deployment-strategies-and-al-go-for-github/), May 6, 2022 | No license stated (paraphrased, linked) | 2026-11-27 |
| Arend-Jan Kauffmann | Person |  | Custom APIs default to schema version 2.0 from version 24, which changed how enum values and special characters come back and broke some integrations; options are to pin the schema version, decode names, read captions from entity definitions or expose a text field. Used in `integration-patterns`. The in-client agent designer is a sandbox for shaping an agent, not a deployment tool; production agents are built as AL extensions from the exported definition. Used in `copilot-and-agents`. | [Custom APIs and schemaversion 2.0](https://www.kauffmann.nl/2024/08/22/custom-apis-and-schemaversion-2-0/), August 22, 2024; [Designing Agents for Business Central](https://www.kauffmann.nl/2026/03/13/designing-agents-for-business-central/), March 13, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Yun Zhu | Person | MVP | The **API Overview** page in version 29 for discovering standard and custom APIs (`integration-patterns`). Configuration package cautions: ledger entries go through journals, changing primary keys in Excel creates new records, deleting table records before processing wipes data, keep fields to the minimum (`data-migration`). Predefined configuration packages replaced by the Contoso Coffee demo data app from version 25.3 (`data-migration`). The **User Details** page for checking each user's licenses (`licensing-estimate`). | [API Overview page (BC29)](https://yzhums.com/77607/), November 24, 2026; [Export and import data using configuration packages](https://yzhums.com/4286/), updated June 18, 2021; [Configuration packages for setup and evaluation data deprecated (BC25.3)](https://yzhums.com/60490/), January 23, 2025; [Check users and their licenses](https://yzhums.com/77046/), November 20, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Eric Wauters (waldo) | Person |  | Online has no SQL access, so telemetry is the evidence: environment level telemetry set in the admin center, app level telemetry through the connection string in `app.json`, Microsoft's Power BI telemetry apps and KQL samples first. Used in `extension-strategy` and `build-handoff`. Fabric mirroring keeps reporting load and API limits off production. Used in `integration-patterns`. | [Troubleshooting Series Ep5: Telemetry](https://waldo.be/2026/02/24/troubleshooting-series-ep5-telemetry/), February 24, 2026; [Business Central data in Fabric: the way it should be](https://waldo.be/2026/10/01/business-central-data-in-fabric-the-way-it-should-be/), October 1, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Dmitry Katson | Person | MVP | Spec first development with coding agents: keep a brief, a technical design that reuses standard modules, a roadmap and an `AGENTS.md`, and run each feature through spec, implement, test, document and merge. Used in `build-handoff`. | [Spec-Driven Development: the way to build apps with agents](https://katson.com/spec-driven-development-the-way-to-build-apps-with-agents/), May 17, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| AL-Go for GitHub | Project | Microsoft | AL-Go-PTE and AL-Go-AppSource templates, continuous deployment to sandboxes and manual deployment to production. | [microsoft/AL-Go](https://github.com/microsoft/AL-Go) | MIT | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Structure of the skills, the calculator and the review checklists. Only facts that Microsoft documents publicly are included, and each is linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official tooling (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): the AL Language extension (with the AL MCP server and AL agent tools), AL-Go for GitHub, the `dataverse`, `power-automate` and `copilot-studio` plugins, the Business Central MCP server and the Microsoft Learn MCP server.

## Microsoft Learn (authoritative)

Licensing and capacity
- Licensing in Business Central: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/deployment/licensing
- Get started as a reseller: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/get-started-online
- Managing capacity: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-capacity
- Enable premium features: https://learn.microsoft.com/dynamics365/business-central/ui-experiences
- Access with Microsoft 365 licenses: https://learn.microsoft.com/dynamics365/business-central/admin-access-with-m365-license-faq
- Manage consumption-based billing for agents: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-manage-consumption-billing
- Business Central pricing (Microsoft): https://www.microsoft.com/en-us/dynamics-365/products/business-central/pricing

Platform and operations
- Production and sandbox environments: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/environment-types
- Update cycles: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/update-rollout-timeline
- Operational limits: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/operational-limits-online
- Service scalability: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/service-scalability
- Many companies per environment: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/environment-company-limit
- Deprecated features in the platform: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform

Extensions
- Extension types and scope: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/devenv-extension-types-and-scope
- Maintain AppSource apps and per-tenant extensions: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/app-maintain
- Update lifecycle for customizations: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/devenv-customization-update-lifecycle
- AI agent tools for AL development: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/al-agent-tools/al-agent-tools-overview

Integration and data
- Integrating with Dataverse: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/dataverse-integration-overview
- Virtual table admin reference: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/powerplatform/powerplat-admin-reference
- Webhooks: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/api-reference/v2.0/dynamics-subscriptions
- Configure the Business Central MCP server: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/ai/configure-mcp-server
- Data mirroring to Microsoft Fabric: https://learn.microsoft.com/dynamics365/business-central/admin-fabric
- Migrate on-premises data: https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/migrate-data
- Change from QuickBooks: https://learn.microsoft.com/dynamics365/business-central/across-quickbooks-to-business-edition

Copilot and agents
- Copilot FAQ: https://learn.microsoft.com/dynamics365/business-central/copilot-overview
- Sales Order Agent: https://learn.microsoft.com/dynamics365/business-central/sales-order-agent
- Payables Agent setup: https://learn.microsoft.com/dynamics365/business-central/payables-agent-setup
- Expense management licensing: https://learn.microsoft.com/dynamics365/business-central/expense-management/expense-management-overview

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
