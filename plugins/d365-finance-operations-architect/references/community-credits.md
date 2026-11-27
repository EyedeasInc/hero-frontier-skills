# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, probe, record, save; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions. Adapted for finance and operations in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Adrià Ariste Santacreu | Person |  | Practical sequencing for moving environments from Lifecycle Services to the Power Platform admin center (pilot sandbox, pipelines first, keep an LCS sandbox while production is in LCS, environment copy now carries code, backups are not downloadable, UDE and unified sandbox types can't be converted); package and model planning (prefer one package with one or a few models over a package per development, to avoid circular references, extension sprawl and long builds). Used in `environment-and-alm` and `extensibility-strategy`. | ["LCS to PPAC migration: the time has come!"](https://ariste.info/2026/11/lcs-ppac-migration/), November 11, 2026; ["Package and Model planning"](https://ariste.info/2021/11/package-model-planning/), November 3, 2021, updated September 20, 2023 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Alex Meyer | Person | MVP | How the license requirement is derived from security objects (entry points set the tier, privileges map to app SKUs, one base plus attach, custom objects need review) and why the License Usage Summary is the reliable report; why multiplexing through integrations and automation does not reduce licensing, and why mapping data flows comes first. Used in `licensing-estimate` and the `licensing-analyst` agent. | ["Current State of D365FO User Licensing"](https://alexdmeyer.com/2021/01/25/current-state-of-d365fo-user-licensing/), continually updated (last updated November 11, 2025); ["The Impact of Multiplexing on User Licensing in Dynamics 365"](https://alexdmeyer.com/2021/05/25/the-impact-of-multiplexing-on-user-licensing-in-dynamics-365/), May 25, 2021, with Matthias Leplae | All rights reserved; site terms allow linking and brief quotation (facts paraphrased, linked) | 2026-11-27 |
| Tayfun Sertan Yaman | Person |  | A practitioner comparison of integration options: OData for simple CRUD but slow for large reads, custom services for flexible synchronous calls, DMF and recurring integrations for bulk and scheduled loads, small payloads for business events, dual-write not for high volume, virtual entities for browsing from Power Platform. Used in `integration-patterns`. | ["How to integrate with Dynamics 365 for Finance and Operations"](https://devblog.sertanyaman.com/2020/08/21/how-to-integrate-with-d365-for-finance-and-operations/), August 21, 2020, revised March 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Denis Trunin | Person |  | Service-based integration design: keep synchronous services for cases where asynchronous is not possible, one input contract per integration with a shared output contract, thin entry points, exceptions converted to failure responses, logging levels chosen for production storage, optional API gateway in front. Used in `integration-patterns`. | ["Implement Service-based integration in D365FO"](https://denistrunin.com/integration-services/), March 2, 2026 | No license stated for the post; the sample framework it links is open source in TrudAX/XppTools (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Structure of the AI skills, decision trees and review checklists. Only facts Microsoft documents publicly are included, each linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins and servers (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `Dataverse-skills` (`dataverse`, including `erp-xpp` and `erp-sql`), `skills-for-copilot-studio`, the Dynamics 365 ERP MCP server, the Dataverse MCP server and the Microsoft Learn MCP server.

## Microsoft Learn (authoritative)

Administration, environments and ALM
- Unified admin experience overview: https://learn.microsoft.com/power-platform/admin/unified-experience/finance-operations-apps-overview
- Elastic compute and PPRs: https://learn.microsoft.com/power-platform/admin/unified-experience/elastic-compute
- Migrate from Lifecycle Services to the Power Platform admin center: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/migrate-lifecycle-services-environments-power-platform-admin-center
- Lifecycle Services project creation freeze: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/lcs-project-creation-freeze
- Unified developer experience: https://learn.microsoft.com/power-platform/developer/unified-experience/finance-operations-dev-overview
- Unified developer experience FAQ: https://learn.microsoft.com/power-platform/developer/unified-experience/finance-operations-faq
- Continuous integration and deployment: https://learn.microsoft.com/power-platform/developer/unified-experience/finance-operations-pipelines
- Transaction-less copy: https://learn.microsoft.com/power-platform/admin/unified-experience/tutorial-perform-transactionless-copy
- One Version service updates FAQ: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/get-started/one-version
- Service update availability: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/get-started/public-preview-releases
- Removed or deprecated platform features: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/removed-deprecated-features-platform-updates

Licensing and capacity
- Prepare for user license validation: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/prepare-for-user-validation
- Stay compliant with user licensing requirements: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement
- License usage summary: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/sysadmin/security-gov-license-usage-summary
- View license consumption: https://learn.microsoft.com/power-platform/admin/view-license-consumption-finops-apps
- Finance and operations storage capacity: https://learn.microsoft.com/power-platform/admin/finance-operations-storage-capacity
- Dataverse capacity storage: https://learn.microsoft.com/power-platform/admin/capacity-storage
- Pay-as-you-go meters: https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters
- Copilot Studio billing rates: https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management

Extensibility
- Extensibility home page: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/extensibility-home-page
- Method wrapping and Chain of Command: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc
- Extensibility requests: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/extensibility-requests
- Migrate from overlayering to extensions: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/migrate-overlayer-extension

Integration and data
- Power Platform integration with finance and operations apps: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/power-platform/overview
- Dual-write overview: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/dual-write/dual-write-overview
- Virtual entities overview: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/power-platform/virtual-entities-overview
- Integration patterns TechTalk: https://learn.microsoft.com/dynamics365/guidance/techtalks/integrate-finance-operations-overview
- Hybrid integration patterns: https://learn.microsoft.com/dynamics365/guidance/reference-architectures/finance-operations-hybrid-integration
- Finance and operations with Dataverse reference architecture: https://learn.microsoft.com/power-platform/architecture/reference-architectures/finance-and-operations-dataverse
- Transition from legacy data integration services: https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-transition-from-fno
- Data entities and data packages: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities-data-packages
- Optimize data migration: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/optimize-data-migration
- Configuration data and data migration: https://learn.microsoft.com/dynamics365/guidance/implementation-guide/data-management-configuration-data-migration
- Cutover strategy: https://learn.microsoft.com/dynamics365/guidance/implementation-guide/prepare-go-live-cutover-strategy

Copilot, agents and MCP
- Use Model Context Protocol for finance and operations apps: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp
- Security for Dynamics 365 ERP MCP: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/mcp/mcp-security
- Build an agent with Dynamics 365 ERP MCP: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/build-agent-mcp
- Create AI tools with finance and operations business logic: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-ai-plugins
- Copilot capabilities in finance and operations apps: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/copilot/copilot-for-finance-operations
- Deploy Dynamics 365 agents: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/agent-deployment

Project Operations and Commerce
- Project Operations deployment types: https://learn.microsoft.com/dynamics365/project-operations/environment/determine-deployment-type
- Project Operations dual-write integration: https://learn.microsoft.com/dynamics365/project-operations/environment/resource-dual-write-overview
- Commerce in the Power Platform admin center: https://learn.microsoft.com/dynamics365/commerce/dev-itpro/commerce-power-platform-admin-center
- Store Commerce app: https://learn.microsoft.com/dynamics365/commerce/dev-itpro/store-commerce

Pricing pages (informational reference figures, not Learn)
- Finance: https://www.microsoft.com/en-us/dynamics-365/products/finance/pricing
- Supply Chain Management: https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management/pricing
- Commerce: https://www.microsoft.com/en-us/dynamics-365/products/commerce/pricing
- Project Operations: https://www.microsoft.com/en-us/dynamics-365/products/project-operations/pricing

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
