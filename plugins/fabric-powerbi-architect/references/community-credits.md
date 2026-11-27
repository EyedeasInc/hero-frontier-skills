# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first; community and open source material is paraphrased, never copied, and credited here. Where they differ, the plugin follows Learn and says so.

## Community and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Analysis Services Best Practice Rules (Michael Kovalsky and contributors) | Project | Microsoft | The categories and intent of the Best Practice Analyzer rules (performance, DAX expressions, error prevention, maintenance, naming, formatting), paraphrased into `semantic-model-standards` and its review checklist. Rule text is not copied. | [microsoft/Analysis-Services BestPracticeRules](https://github.com/microsoft/Analysis-Services/tree/master/BestPracticeRules), last updated January 21, 2026 | MIT | 2026-11-27 |
| Tabular Editor | Project |  | The Best Practice Analyzer tool and its official rule collection, linked as further reading only; no license is declared on the repository, so nothing from it is reproduced. | [TabularEditor/BestPracticeRules](https://github.com/TabularEditor/BestPracticeRules) | Not stated (linked only) | 2026-11-27 |
| Dynamics 365 FastTrack Implementation Assets | Project | Microsoft Dynamics 365 FastTrack team | The EntityUtil solution for shaping finance and operations entities from tables when change tracking cannot be enabled, referenced in `link-to-fabric`. | [Dynamics-365-FastTrack-Implementation-Assets](https://github.com/microsoft/Dynamics-365-FastTrack-Implementation-Assets/tree/master/Administration/Analytics/DataverseLink/DataIntegration/EntityUtil) | MIT | 2026-11-27 |

## Microsoft official plugins and MCP servers (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `skills-for-fabric` (fabric-skills, powerbi-authoring), `Dataverse-skills` (dataverse), the Microsoft Learn, Fabric Core, Power BI Authoring, Fabric IQ, Fabric data agent and ontology MCP servers, and the Fabric data agent Python SDK.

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

Fabric IQ, data agents and operations agents
- What is Fabric IQ?: https://learn.microsoft.com/fabric/iq/overview
- Get started with Fabric IQ: https://learn.microsoft.com/fabric/iq/get-started-with-fabric-iq
- Fabric IQ integrations overview: https://learn.microsoft.com/fabric/iq/connectors/overview
- What is ontology (preview)?: https://learn.microsoft.com/fabric/iq/ontology/overview
- Generate an ontology from semantic models: https://learn.microsoft.com/fabric/iq/ontology/how-to-generate-from-semantic-models
- Troubleshoot ontology: https://learn.microsoft.com/fabric/iq/ontology/resources-troubleshooting
- Ontology billing and capacity usage: https://learn.microsoft.com/fabric/iq/ontology/resources-capacity-usage
- Ontology as an MCP server: https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-mcp-server
- Semantic views (preview): https://learn.microsoft.com/fabric/fundamentals/semantic-views-overview
- Graph in Microsoft Fabric: https://learn.microsoft.com/fabric/graph/overview
- What is planning in Fabric?: https://learn.microsoft.com/fabric/iq/plan/overview
- Planning billing and usage: https://learn.microsoft.com/fabric/iq/plan/resources/billing-fabric-plan
- Fabric data agent concepts: https://learn.microsoft.com/fabric/data-science/concept-data-agent
- Create a Fabric data agent: https://learn.microsoft.com/fabric/data-science/how-to-create-data-agent
- Data agent tenant settings: https://learn.microsoft.com/fabric/data-science/data-agent-tenant-settings
- Data agent sharing and permissions: https://learn.microsoft.com/fabric/data-science/data-agent-sharing
- Data agent runtimes: https://learn.microsoft.com/fabric/data-science/data-agent-runtime
- Build agent with AI: https://learn.microsoft.com/fabric/data-science/data-agent-creator-agent-overview
- Example queries: https://learn.microsoft.com/fabric/data-science/data-agent-example-queries
- Evaluate your data agent: https://learn.microsoft.com/fabric/data-science/evaluate-data-agent
- Data agent in Microsoft Copilot: https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-365-copilot
- Co-publishers in Microsoft Copilot: https://learn.microsoft.com/fabric/data-science/data-agent-enable-co-publishers
- Data agent as a tool in Copilot Studio: https://learn.microsoft.com/fabric/data-science/data-agent-microsoft-copilot-studio-tool
- Data agent in Foundry with Fabric IQ: https://learn.microsoft.com/fabric/data-science/data-agent-foundry-fabric-iq
- Data agent as an MCP server: https://learn.microsoft.com/fabric/data-science/data-agent-mcp-server
- Data agent consumption: https://learn.microsoft.com/fabric/fundamentals/data-agent-consumption
- Operations agents: https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent
- Operations agent actions: https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent-actions
- Operations agent capacity and billing: https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent-billing
- Operations agent transparency note: https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent-transparency-note
- Outbound access protection for operations agents: https://learn.microsoft.com/fabric/security/workspace-outbound-access-protection-operations-agent
- Fabric operations and meters: https://learn.microsoft.com/fabric/enterprise/fabric-operations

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
