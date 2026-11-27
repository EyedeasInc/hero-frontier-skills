# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first; community and open source material is paraphrased, never copied, and credited here. Where they differ, the plugin follows Learn and says so.

## Community and open source

| Author | What we drew on | Source | License | Checked |
|---|---|---|---|---|
| Michael Kovalsky and contributors (Microsoft Analysis Services repository) | The categories and intent of the Best Practice Analyzer rules (performance, DAX expressions, error prevention, maintenance, naming, formatting), paraphrased into `semantic-model-standards` and its review checklist. Rule text is not copied. | [microsoft/Analysis-Services BestPracticeRules](https://github.com/microsoft/Analysis-Services/tree/master/BestPracticeRules), last updated January 21, 2026 | MIT | 2026-11-27 |
| Tabular Editor | The Best Practice Analyzer tool and its official rule collection, linked as further reading only; no license is declared on the repository, so nothing from it is reproduced. | [TabularEditor/BestPracticeRules](https://github.com/TabularEditor/BestPracticeRules) | Not stated (linked only) | 2026-11-27 |
| Microsoft Dynamics 365 FastTrack team | The EntityUtil solution for shaping finance and operations entities from tables when change tracking cannot be enabled, referenced in `link-to-fabric`. | [Dynamics-365-FastTrack-Implementation-Assets](https://github.com/microsoft/Dynamics-365-FastTrack-Implementation-Assets/tree/master/Administration/Analytics/DataverseLink/DataIntegration/EntityUtil) | MIT | 2026-11-27 |

## Microsoft official plugins and MCP servers (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `skills-for-fabric` (fabric-skills, powerbi-authoring), `Dataverse-skills` (dataverse), and the Microsoft Learn, Fabric Core, Power BI Authoring and Fabric IQ MCP servers.

## Microsoft Learn (authoritative)

Capacity and licensing
- Fabric licenses and capacity: https://learn.microsoft.com/fabric/enterprise/licenses
- Plan your capacity size: https://learn.microsoft.com/fabric/enterprise/plan-capacity
- Fabric SKU Estimator: https://learn.microsoft.com/fabric/enterprise/fabric-sku-estimator
- Evaluate and optimize capacity: https://learn.microsoft.com/fabric/enterprise/optimize-capacity
- Throttling: https://learn.microsoft.com/fabric/enterprise/throttling
- Capacity Metrics app: https://learn.microsoft.com/fabric/enterprise/metrics-app
- Surge protection: https://learn.microsoft.com/fabric/enterprise/surge-protection
- SKU considerations: https://learn.microsoft.com/fabric/enterprise/sku-considerations
- Power BI Premium to Fabric migration: https://learn.microsoft.com/power-bi/support/premium-migration-overview
- Business Central Power BI apps FAQ: https://learn.microsoft.com/dynamics365/business-central/across-powerbi-apps-faq

Dataverse and Dynamics 365 data
- Link to Microsoft Fabric: https://learn.microsoft.com/power-apps/maker/data-platform/fabric-link-to-data-platform
- Fabric link FAQ: https://learn.microsoft.com/power-apps/maker/data-platform/fabric-link-faq
- Finance and operations data in Synapse Link and Fabric: https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-select-fno-data
- Synapse Link versus Fabric link: https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-transition-faq
- Power BI modeling guidance for Power Platform: https://learn.microsoft.com/power-bi/guidance/powerbi-modeling-guidance-for-power-platform
- Power BI report from Dataverse: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-powerbi-connector
- OneLake security: https://learn.microsoft.com/fabric/onelake/security/get-started-security

Modeling and reports
- Star schema: https://learn.microsoft.com/power-bi/guidance/star-schema
- Table storage modes: https://learn.microsoft.com/power-bi/transform-model/desktop-storage-mode
- DirectQuery decision guide: https://learn.microsoft.com/power-bi/connect-data/desktop-directquery-about
- Direct Lake overview: https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview
- Data reduction for import models: https://learn.microsoft.com/power-bi/guidance/import-modeling-data-reduction
- Row-level security guidance: https://learn.microsoft.com/power-bi/guidance/rls-guidance
- Optimization guide: https://learn.microsoft.com/power-bi/guidance/power-bi-optimization
- Performance Analyzer: https://learn.microsoft.com/power-bi/create-reports/performance-analyzer
- Design reports for accessibility: https://learn.microsoft.com/power-bi/create-reports/desktop-accessibility-creating-reports
- Power BI Projects: https://learn.microsoft.com/power-bi/developer/projects/projects-overview
- Fabric Git integration: https://learn.microsoft.com/fabric/cicd/git-integration/intro-to-git-integration
- Deployment pipelines: https://learn.microsoft.com/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines
- Power BI MCP servers: https://learn.microsoft.com/power-bi/developer/mcp/mcp-servers-overview

*Not a Microsoft product. If you are one of the authors above and want your credit changed or removed, open an issue.*
