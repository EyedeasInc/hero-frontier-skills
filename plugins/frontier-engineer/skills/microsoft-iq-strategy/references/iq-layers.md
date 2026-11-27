# Microsoft IQ layers: facts, readiness and billing

Checked against Microsoft Learn on 2026-11-27. Status and billing change often: re-check the linked page before a board commitment, and record the date you checked.

Microsoft describes Microsoft IQ as the enterprise intelligence layer that gives agents and Microsoft 365 Copilot a shared, continuously updated understanding of the organization, made of four capabilities ([Microsoft IQ documentation](https://learn.microsoft.com/microsoft-iq/); [What is Fabric IQ?](https://learn.microsoft.com/fabric/iq/overview)): Work IQ for how employees work, Fabric IQ for business entities and data, Foundry IQ for policies and authoritative documents, and Web IQ for context from the web.

## Work IQ

**What it is.** A workplace intelligence layer that lets agents reason over organizational and business data, context and tools across Microsoft 365 and external systems, with permission-aware governance. Endpoints: A2A, a remote MCP server and a REST API. Context includes Microsoft 365 productivity data, business and workflow data from Dynamics 365 and Power Platform, and connected systems through Copilot connectors ([Work IQ overview](https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/)).

**Where it runs.** All Microsoft 365 Copilot experiences and agents; Copilot Studio, where Work IQ is generally available and added by default to new agents on the Microsoft Copilot harness, with some workloads such as **Business apps (preview)** in preview ([Work IQ in Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/add-work-iq)); Foundry agents through the Work IQ tool; third party agents through the API.

**Security model.** Microsoft Entra ID delegated authentication only: requests run as the signed-in user, on-behalf-of flows are supported, application-only authentication is not, and Microsoft 365 permissions, sensitivity labels and compliance policies are enforced automatically. Every tool invocation is logged and evaluated ([Work IQ API overview](https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/api-overview); [Work IQ overview](https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/)).

**Readiness.**
- Microsoft 365 permissions reviewed and oversharing reduced: Work IQ surfaces whatever the user can already reach.
- Sensitivity labels and Purview policies in place for the content agents will read.
- An administrator enables usage-based billing and sets spending policies in the Microsoft 365 admin center before custom or third party agents can use the Work IQ API ([Partner Center, June 2026](https://learn.microsoft.com/partner-center/announcements/2026-june)).
- Admin controls for Copilot connectors also apply when connectors are reached through Work IQ.
- Multitenant organizations: tokens must be issued by the user's home tenant.

**Billing.** The Work IQ API reached general availability on June 16, 2026 with consumption billing in Copilot Credits. There is no separate Work IQ subscription, SKU or per user license. Use inside Microsoft 365 Copilot prebuilt experiences is covered by the user's Microsoft 365 Copilot license; custom agents in Copilot Studio, Foundry or third party platforms that call Work IQ incur charges, including for Microsoft 365 Copilot licensed users ([Partner Center, June 2026](https://learn.microsoft.com/partner-center/announcements/2026-june); [Work IQ access and pricing](https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/)). Copilot Credits for Work IQ, Copilot Studio and Copilot Cowork come from a shared tenant pool; spending policies limit spend but do not reserve credits ([Plan licensing and cost](https://learn.microsoft.com/plugins/cost-considerations)). A single request can make several tool calls, so cost per task varies ([Understand costs for Business Applications in Work IQ](https://learn.microsoft.com/power-platform/admin/business-applications-work-iq/understand-costs)). Price the credits with `estimate-licensing` (Copilot Credit pay-as-you-go is in `pricing.json`); the number of credits per Work IQ task is not published as a fixed rate, so treat volumes as an assumption to validate in a pilot.

## Fabric IQ

**What it is.** Business context over all analytical, real-time and operational data, in three layers: unified data in OneLake, business intelligence in Power BI semantic models, and operational intelligence in ontology (preview). The IQ (preview) workload in Fabric groups ontology, semantic model, planning, graph, data agent and operations agent ([What is Fabric IQ?](https://learn.microsoft.com/fabric/iq/overview)). Data agents can be published across Microsoft 365, Foundry, Copilot Studio and custom apps. Ontology can also be consumed as an MCP server (preview) ([Consume ontology as an MCP server](https://learn.microsoft.com/fabric/iq/ontology/how-to-use-ontology-mcp-server)).

**Readiness.**
- A unified data foundation first: Microsoft states that organizations cannot start at the IQ layer without it ([What is Fabric IQ?](https://learn.microsoft.com/fabric/iq/overview)).
- A workspace on a Microsoft Fabric-enabled capacity; ontology MCP needs a paid F2 or higher capacity or Power BI Premium P1 or higher with Fabric enabled.
- Tenant settings **Users can create ontology (preview) items** and **Users can create Fabric items** enabled by a Fabric administrator.
- Curated semantic models with Read and Build permissions for the people generating ontologies ([Generate an ontology from semantic models](https://learn.microsoft.com/fabric/iq/ontology/how-to-generate-from-semantic-models)).
- For the Copilot Chat, Cowork and Agent Builder integrations: Microsoft 365 Copilot licensing and the related tenant settings, including cross-geography processing for customers outside the US and EU; every user still needs access to the Power BI content they ask about. The Fabric IQ MCP server is not available in sovereign clouds ([Fabric IQ integrations overview](https://learn.microsoft.com/fabric/iq/connectors/overview)).

**Billing.** Fabric capacity (F SKU) or Power BI Premium capacity, plus Power BI licenses for creators and, below F64, for viewers ([Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses)). Learn does not publish Fabric capacity prices: quote needed. Microsoft 365 Copilot integrations add Copilot licensing or usage-based billing as stated per integration. Depth: `fabric-powerbi-architect`.

## Foundry IQ

**What it is.** Azure AI Search is now Foundry IQ. Agents query a **knowledge base** that groups one or more **knowledge sources** (indexed: Azure Blob Storage, OneLake, SharePoint, existing indexes; remote: SharePoint through the Copilot Retrieval API, the web through Grounding with Bing) and returns permission-aware, cited answers through **agentic retrieval**. Multiple agents can share one knowledge base. Some features are generally available and others preview, depending on the REST API version ([What is Foundry IQ?](https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-foundry-iq); [Foundry IQ FAQ](https://learn.microsoft.com/azure/foundry/agents/concepts/foundry-iq-faq)). Foundry Agent Service is not required: Agent Framework or any app can call the knowledge base, including through its MCP endpoint.

**Readiness.**
- A clean, owned set of authoritative documents with a named domain expert per source.
- Document-level permissions: honored only when the knowledge source supports them and synchronization is configured; otherwise all users of the agent can retrieve the content ([Foundry IQ FAQ](https://learn.microsoft.com/azure/foundry/agents/concepts/foundry-iq-faq)).
- A search service in a region that supports agentic retrieval; confidential computing services do not support it ([Enable or disable agentic retrieval billing](https://learn.microsoft.com/azure/search/agentic-retrieval-how-to-enable-disable)).
- A decision on retrieval reasoning effort (minimal, low, medium), which sets limits on sources and subqueries and drives cost.

**Billing.** Azure consumption with several components: the search service itself (Dedicated tier billed by search units, or Serverless billed by compute units and storage, with Serverless billing from September 13, 2026); agentic retrieval tokens (free monthly allowance on the free plan, pay-as-you-go on the standard plan); and Azure OpenAI tokens for query planning and answer synthesis, billed separately ([Plan and manage costs](https://learn.microsoft.com/azure/search/search-sku-manage-costs); [Agentic retrieval billing](https://learn.microsoft.com/azure/search/agentic-retrieval-overview)). Rates are on Azure pricing pages, not Learn: use the Azure pricing calculator with the customer, and treat lines as quote needed in `estimate-licensing` (`azure_consumption`). Foundry Agent Service doesn't charge for agent instances.

## Web IQ

**What it is.** AI-native APIs that return ranked, citation-ready context from web pages, news, images, video and places, through REST, MCP or SDK. Requires a paid Azure subscription (Azure credits don't apply); usage is metered through a Web IQ resource in the customer's subscription ([Microsoft Web IQ overview](https://learn.microsoft.com/web-iq/overview)).

**Readiness.** A paid Azure subscription, an Entra app registration bound to a Web IQ AppID, scopes that include or exclude sites, and a policy on when agents may use public web content and how they disclose it.

**Billing.** Published per 1,000 calls on Learn as of 2026-11-27 ([Web IQ pricing](https://learn.microsoft.com/web-iq/resources/pricing)): `/web`, `/news`, `/images`, `/video` and `/places` $7.00; `/browse` $1.00; `/auto` $8.00 and `/auto` advanced $9.00 (charged from November 17, 2026). Commerce endpoints are private preview. Recheck the page before quoting; commercial terms are in the Web IQ Terms of Use.

## Governance across layers

- Register every agent and give it an identity; use Agent 365 as the control plane, Entra Agent ID for identity and Purview for audit of agent actions ([Secure agents](https://learn.microsoft.com/agents/center-of-excellence/secure-agents)).
- An agent that combines layers is only as safe as its weakest permission model. Prefer layers that trim results to the calling user.
- Record residency and cross-region processing per layer (Copilot Studio **Move data across regions**, Fabric cross-geography settings, Azure region choice) ([Move data across regions](https://learn.microsoft.com/power-platform/admin/geographical-availability-copilot)).
