# Microsoft Foundry facts this plugin relies on

Checked against Microsoft Learn on 2026-11-27. Foundry changes monthly: before you state any of these to a customer, re-check the linked page with the Microsoft Learn MCP tools and record the date you checked. Where Learn marks a feature preview, say preview; previews have no SLA and Microsoft does not recommend them for production.

## Dates and deprecations that change designs

| Fact | Status or date | Source |
|---|---|---|
| Foundry Agent Service (new agents, Responses API) is generally available. Agents (classic) are deprecated and retire on **March 31, 2027**; classic tools retire with them. | Retirement March 31, 2027 | https://learn.microsoft.com/azure/foundry/agents/how-to/migrate |
| The classic Connected Agents tool is not available in the new Agent Service. Replace it with the A2A tool or with workflows. | Removed in new API | https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent |
| The Foundry workflow visual designer and in-portal workflow execution are not supported **after December 1, 2026**. YAML workflow definitions keep running when deployed as a hosted agent; Azure Logic Apps is Microsoft's suggested visual alternative. Export designer workflows before that date. | Designer ends December 1, 2026 | https://learn.microsoft.com/azure/foundry/agents/concepts/workflow |
| Azure AI Search is now Foundry IQ. Some Foundry IQ features are GA (query planning and answer synthesis in REST API `2026-10-01`), others remain preview; the portal agentic retrieval experience is preview. | Mixed GA and preview | https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-foundry-iq |
| Groundedness detection (preview) in Azure OpenAI retires on **April 30, 2027**. Other guardrail controls are not part of that retirement. | Retirement April 30, 2027 | https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview |
| Foundry RBAC roles were renamed: Foundry User, Foundry Owner, Foundry Account Owner, Foundry Project Manager (previously Azure AI User, Azure AI Owner, Azure AI Account Owner, Azure AI Project Manager). Role IDs did not change; use the role definition GUID in scripts. Foundry Agent Consumer is the least-privilege role for callers. | Renamed, IDs unchanged | https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry |
| The Quality Grader evaluator is deprecated and can no longer be run; Output Quality and Tool Use Quality (preview) are the composite evaluators. | Deprecated | https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/agent-evaluators |
| Microsoft Agent Framework is the successor to Semantic Kernel and AutoGen, built by the same teams; Microsoft publishes migration guides from both. | Current | https://learn.microsoft.com/agent-framework/overview/ |
| Model lifecycle: Foundry Models move from release to retirement with published overlap and notification commitments; emergency retirements can shorten notice for security or compliance issues. | Policy | https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements |

## Agent types and runtime

- **Prompt agents**: configuration only (model, instructions, tools, skills, toolboxes); Foundry runs them. Optional **Microsoft Copilot harness** (preview) for multi-step tool, skill, file and command workflows; during the initial preview the harness is chosen at creation and cannot be added to an existing agent. https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents
- **Voice-based prompt agents**: real-time voice through Voice Live; generally available with some preview features. https://learn.microsoft.com/azure/foundry/agents/overview
- **Hosted agents**: your code and framework (Agent Framework, LangGraph, OpenAI Agents SDK, others) as a container or a .zip that Foundry builds; dedicated Entra agent identity, managed endpoint, per-session sandbox, session state. Billing is per session for allocated CPU and memory while compute runs, including idle time before suspension. https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agents
- **Responses API directly**: when the application owns the agent definition and needs no saved agent resource; no Copilot harness or prompt-agent optimization. https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api
- **Toolbox**: one MCP-compatible endpoint for a curated, versioned set of tools with central authentication, guardrails and tool search. Function calling, Grounding with Bing, computer use, image generation, SharePoint, Fabric data agent and Azure Functions attach directly, not through a toolbox. https://learn.microsoft.com/azure/foundry/agents/concepts/toolbox-overview
- **Tool approval**: for a toolbox, `require_approval: always` is metadata; the toolbox endpoint does not block the call, so the agent runtime must pause, show the tool name and arguments, and resume or reject. A system prompt instruction alone does not enforce approval. https://learn.microsoft.com/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent
- **MCP**: set `allowed_tools` to a non-empty list (an empty list allows every tool); treat tool descriptions and results from remote servers as untrusted input; require approval for tools that write or change resources; log approvals. https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol
- **A2A**: use the generally available `a2a` tool type (A2A protocol version 1) for new integrations; `a2a_preview` remains for existing ones. https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent
- **Workflows** (preview): sequential, group chat and human in the loop templates. Agent Framework adds sequential, concurrent, handoff, group chat and Magentic orchestrations with tool approval and request info for human review. https://learn.microsoft.com/agent-framework/workflows/orchestrations/
- **Memory** (preview): managed long-term memory stores with user profile, chat summary and procedural memory, `scope` per user or team, item-level CRUD and a default TTL; one store per agent is recommended. https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-memory

## Models and deployments

- Deployment types: Global Standard (default, newest models, highest quota), Global Provisioned, Global Batch, Data Zone Standard, Data Zone Provisioned, Data Zone Batch, Standard, Regional Provisioned, Developer (fine-tuned evaluation only, no SLA). Batch types bill at a 50 percent discount with a 24 hour target. Data at rest stays in the resource's geography; Global types may process inference in any region, Data Zone types inside the US, EU or APAC zone. https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types
- New deployment types arrive Global first, then Data Zone, then geography-based, with no guaranteed date for geography-based. https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types
- Provisioned throughput: PTU quota is per subscription and region; spillover to a standard deployment is supported for Azure OpenAI models but not for some partner models. https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput
- Model router: Balanced (default), Quality and Cost routing modes; model subsets act as the compliance gate; keep at least two models in a subset; a routing fee applies on input tokens in addition to the selected model's rates. Per-request controls, session affinity and Auto are preview. https://learn.microsoft.com/azure/foundry/openai/concepts/model-router
- Reasoning tokens are billed as output tokens; cap them with `max_output_tokens` (Responses API) or `max_completion_tokens` (Chat Completions). https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning

## Security and networking

- Minimum roles: Foundry User for the developer and for the project managed identity on the Foundry resource; Cognitive Services Usages Reader at subscription scope for quota views. Do not use Cognitive Services roles (other than Usages Reader) or Azure AI Developer for Foundry projects. https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry
- Networking is two decisions: egress (public, BYO virtual network, or managed virtual network) and inbound (public or private endpoint). A private endpoint alone secures inbound only. BYO virtual network needs a subnet delegated to `Microsoft.App/environments`, /27 or larger, and is set when the resource is created; standard setup with private networking needs your own Storage, Foundry IQ and Cosmos DB. https://learn.microsoft.com/azure/foundry/agents/concepts/networking-options
- Managed virtual network supports prompt and hosted agents in listed regions; outbound modes cannot be relaxed after they are set. https://learn.microsoft.com/azure/foundry/how-to/managed-virtual-network

## Safety

- Guardrails are named collections of controls applied at user input, tool call (preview), tool response (preview) and output. Agent guardrails are preview. Each intervention point adds about 50 to 100 ms. Tool call and tool response controls take effect only for tools that support moderation (Foundry IQ, Azure Functions, OpenAPI, SharePoint grounding, Fabric data agent, Bing grounding and custom search, browser automation). https://learn.microsoft.com/azure/foundry/guardrails/intervention-points
- Prompt Shields: user prompt attack detection is on by default; document (indirect) attack detection is off by default. Spotlighting (preview) works only with Chat Completions and raises token count. https://learn.microsoft.com/azure/foundry/openai/concepts/content-filter-prompt-shields
- AI Red Teaming Agent: built on PyRIT; Attack Success Rate is the key metric; agentic risks (prohibited actions, sensitive data leakage, task adherence) run only in cloud red teaming in listed regions; workflow agents, non-Foundry agents, function tools and browser automation tools are not supported targets. https://learn.microsoft.com/azure/foundry/concepts/ai-red-teaming-agent

## Cost

- Prompt agents and workflows carry no additional platform charge; you pay for model tokens, tools with their own meters (Code Interpreter sessions, file search vector storage, web search transactions), hosted agent compute and dependent resources (Foundry IQ, Storage, Cosmos DB, Application Insights). https://learn.microsoft.com/azure/foundry/concepts/billing-concepts and https://azure.microsoft.com/pricing/details/foundry-agent-service/
- Agent cost views in the Foundry portal cover model calls only during preview; use Azure Cost Management for the full bill. Provisioned throughput reservations do not show on the Foundry cost pages. https://learn.microsoft.com/azure/foundry/how-to/view-subscription-costs
- Foundry IQ bills Dedicated (search units per hour) or Serverless (compute units per hour plus storage); agentic retrieval also bills model tokens for query planning and answer synthesis. https://learn.microsoft.com/azure/search/search-sku-manage-costs
