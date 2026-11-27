# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Ronald Bosma | Person | Microsoft MVP | Running `azd` in GitHub Actions: OIDC sign-in shared between azd and the Azure CLI, keeping IDs in secrets, one environment per pull request, validation before any resource is created, passing azd outputs between jobs, and reliable teardown with purge. Used in the CI/CD section of `observability-and-operations` and in `build-handoff`. | ["GitHub Actions workflow for Azure Developer CLI (azd) templates"](https://ronaldbosma.github.io/blog/2026/03/02/github-actions-workflow-for-azure-developer-cli-azd-templates/), March 2, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Bart Wullems | Person | Microsoft MVP | Choosing an agent versus a deterministic workflow, and preferring plain functions where no reasoning is needed (used in `agent-design`); shrinking list-shaped tool output before it enters the prompt because tool results are replayed on later turns (used in `cost-estimate` and `agent-design`). | ["Microsoft Agent Framework: Building a multi-agent workflow with DevUI in .NET"](https://bartwullems.blogspot.com/2026/04/microsoft-agent-frameworkbuilding-multi.html), April 17, 2026; ["Cutting tool output tokens in Microsoft Agent Framework with TOON"](https://bartwullems.blogspot.com/2026/09/cutting-tool-output-tokens-in-microsoft.html), September 7, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Elliot Margot | Person | Witivio | When Microsoft Foundry is the right platform versus Copilot Studio or Agent Builder: developer ownership, need for control of models, grounding and evaluation, and the warning that adopting Foundry too early is costly. Used in `assessment-interview` to route maker-led work to Copilot Studio. | ["Agent Builder, Copilot Studio, or Azure AI Foundry: How We Decide for Every Client"](https://pnp.github.io/blog/post/copilot-studio-vs-agent-builder-vs-foundry/), Microsoft 365 and Power Platform Community blog, May 21, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Pamela Fox | Person | Microsoft; Tech Community author Pamela_Fox | Why vector search alone is not enough for RAG: combine keyword and vector search, rerank, filter weak matches by reranker score, keep the context small, and evaluate retrieval with bulk question sets refreshed from real queries. Used in `retrieval-design` and `evaluation-plan`. | ["Doing RAG? Vector search is not enough"](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/doing-rag-vector-search-is-not-enough/4161073), Microsoft Developer Community blog, June 6, 2024 | No license stated (paraphrased, linked) | 2026-11-27 |
| rgarofalo | Person | Microsoft; Tech Community author | Field lessons on locking down Foundry: a private endpoint does not cover agent egress, test isolation from inside and outside the network, check that every private DNS zone is linked, and budget for the required Cosmos DB and search resources. Used in `foundry-infrastructure`. | ["Your Private Endpoint Does Not Cover Agent Egress: Locking Down Azure AI Foundry in Both Directions"](https://techcommunity.microsoft.com/blog/azurearchitectureblog/your-private-endpoint-does-not-cover-agent-egress-locking-down-azure-ai-foundry-/4547864), Azure Architecture blog, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, propose options, record, never invent answers, flag load-bearing decisions. Adapted in `assessment-interview` through this marketplace's `power-platform-architect`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |

## Microsoft official plugins (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `azure-skills` (azure with the microsoft-foundry skill, foundry-iq-skills, azure-cost, azure-observability), the Foundry MCP Server, the Azure MCP Server and the Microsoft Learn MCP server, plus the ai-agent-evals GitHub Action, PyRIT and the foundry-samples templates. All are MIT licensed or hosted Microsoft services.

## Microsoft Learn (authoritative)

Coverage checklist
- Study guide for Exam AI-103: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103

Agents
- Agents in Microsoft Foundry: https://learn.microsoft.com/azure/foundry/agents/overview
- Prompt agents: https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents
- Hosted agents: https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agents
- Toolbox: https://learn.microsoft.com/azure/foundry/agents/concepts/toolbox-overview
- MCP tools: https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol
- A2A tool: https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent
- Workflows: https://learn.microsoft.com/azure/foundry/agents/concepts/workflow
- Memory: https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-memory
- Migrate from classic agents: https://learn.microsoft.com/azure/foundry/agents/how-to/migrate
- Microsoft Agent Framework: https://learn.microsoft.com/agent-framework/overview/
- Agent Framework orchestrations: https://learn.microsoft.com/agent-framework/workflows/orchestrations/

Models
- Deployment types: https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types
- Provisioned throughput: https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput
- Model router: https://learn.microsoft.com/azure/foundry/openai/concepts/model-router
- Reasoning models: https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning
- Model lifecycle and retirements: https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements

Retrieval
- What is Foundry IQ: https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-foundry-iq
- Agentic retrieval: https://learn.microsoft.com/azure/search/agentic-retrieval-overview
- RAG overview: https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview
- Content Understanding: https://learn.microsoft.com/azure/ai-services/content-understanding/overview

Security and networking
- RBAC for Foundry: https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry
- Networking options for Agent Service: https://learn.microsoft.com/azure/foundry/agents/concepts/networking-options
- Managed virtual network: https://learn.microsoft.com/azure/foundry/how-to/managed-virtual-network
- Private networking for Agent Service: https://learn.microsoft.com/azure/foundry/agents/how-to/virtual-networks

Safety, evaluation and observability
- Guardrails overview: https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview
- Intervention points: https://learn.microsoft.com/azure/foundry/guardrails/intervention-points
- Prompt Shields: https://learn.microsoft.com/azure/foundry/openai/concepts/content-filter-prompt-shields
- Built-in evaluators: https://learn.microsoft.com/azure/foundry/concepts/built-in-evaluators
- Agent evaluators: https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/agent-evaluators
- AI Red Teaming Agent: https://learn.microsoft.com/azure/foundry/concepts/ai-red-teaming-agent
- Evaluation in GitHub Actions: https://learn.microsoft.com/azure/foundry/how-to/evaluation-github-action
- Tracing setup: https://learn.microsoft.com/azure/foundry/observability/how-to/trace-agent-setup
- Agent Monitoring Dashboard: https://learn.microsoft.com/azure/foundry/observability/how-to/how-to-monitor-agents-dashboard
- Microsoft cloud security benchmark, AI security: https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-artificial-intelligence-security

CI/CD
- Hosted agent CI/CD templates: https://learn.microsoft.com/azure/foundry/agents/quickstarts/set-up-cicd-hosted-agent
- CI/CD with azd: https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli
- Promote hosted agents to production: https://learn.microsoft.com/azure/foundry/agents/how-to/deploy-hosted-agent-production

Cost
- Billing concepts: https://learn.microsoft.com/azure/foundry/concepts/billing-concepts
- Cost optimization: https://learn.microsoft.com/azure/foundry/concepts/optimize-costs
- Foundry IQ costs: https://learn.microsoft.com/azure/search/search-sku-manage-costs
- Foundry Agent Service pricing: https://azure.microsoft.com/pricing/details/foundry-agent-service/
- Azure pricing calculator: https://azure.microsoft.com/pricing/calculator/

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
