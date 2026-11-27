# Handing build work to Microsoft's official plugins

This plugin decides what to build on Microsoft Foundry and why. Microsoft's `azure-skills` plugins build it. Versions below are the ones in `../upstream.json`; check that file for the date they were tested.

Install the Microsoft marketplace once, then the plugins you need:

```text
/plugin marketplace add microsoft/azure-skills
/plugin install azure@azure-skills
/plugin install foundry-iq-skills@azure-skills
/plugin install azure-cost@azure-skills
/plugin install azure-observability@azure-skills
```

The `azure` plugin starts the Azure MCP Server itself. To give an assistant read access to a Foundry project, add the Foundry MCP Server (preview) at `https://mcp.ai.azure.com` in the client's MCP settings; it signs in with the user's Entra ID and needs Contributor or higher on the project.

| Decision this plugin made | Official plugin and skill | Sub-skill or workflow to start with |
|---|---|---|
| Foundry resource and project, public access | `azure` / `microsoft-foundry` | `project/create` |
| Foundry with network isolation (BYO VNet or managed VNet) | `azure` / `microsoft-foundry` | `private-network` |
| Role assignments, managed identities, CI/CD service principals | `azure` / `microsoft-foundry` | `rbac` |
| Model deployments, deployment type, capacity and region | `azure` / `microsoft-foundry` | `models/deploy-model` (routes to `preset`, `customize`, `capacity`) |
| Quota checks and increases | `azure` / `microsoft-foundry` and `azure-quotas` | `quota` |
| Prompt agent, or prompt agent on the Copilot harness | `azure` / `microsoft-foundry` | `create` or `create managed harness`, then `deploy`, `invoke` |
| Hosted agent (Agent Framework, LangGraph or custom code) | `azure` / `microsoft-foundry` | `create (quick start)` for new code, `create` for existing code or A2A, then `deploy`, `invoke` |
| Voice-based agent | `azure` / `microsoft-foundry` | `create voice` |
| Scheduled or event-triggered agent runs | `azure` / `microsoft-foundry` | `routine` |
| Batch and continuous evaluation, prompt optimization | `azure` / `microsoft-foundry` | `observe` |
| Evaluation datasets from production traces | `azure` / `microsoft-foundry` | `eval-datasets` |
| Trace queries and latency or failure analysis | `azure` / `microsoft-foundry` | `trace`, `troubleshoot`, `insights` |
| Agent CI/CD pipeline | `azure` / `microsoft-foundry` | `cicd` |
| Fine-tuning (SFT, DPO, RFT) | `azure` / `microsoft-foundry` | `finetuning` |
| Foundry IQ knowledge sources, knowledge bases, indexes | `foundry-iq-skills` / `foundry-iq` | the skill's guided configuration and diagnostics |
| Content Understanding, Speech, Translator, Content Safety, classic AI Search apps | `azure` / `azure-ai` | the matching service section |
| API Management as an AI gateway (token limits, semantic caching, load balancing) | `azure` / `azure-aigateway` | the skill's gateway setup |
| Entra Agent ID blueprints and OBO token exchange for custom agents | `azure` / `entra-agent-id` | the skill's provisioning steps |
| Application Insights instrumentation for a custom app | `azure` / `appinsights-instrumentation`; `azure-observability` | `connect-observability`, `assess-observability-health` |
| Retail prices and forecasts for quote-needed lines | `azure-cost` / `cost-estimation` | the skill's retail price lookup |
| Low-code agent in Copilot Studio or Microsoft 365 Copilot | `copilot-agents-architect` (this marketplace) and Microsoft's Copilot Studio plugins | `extend-or-build`, `copilot-studio-agent-design` |
| AI governance policy, Agent 365 registry, Entra Agent ID policy, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | `governance-assessment`, `responsible-ai-review` |
| Delivery workflow for code the team writes (hosted agents, apps, Functions, infrastructure as code) | `hypervelocity-engineer` (this marketplace), alongside the azure-skills above | `research-plan-implement`, `quality-gates` |
| Fabric data, Fabric IQ, Power BI semantic models | `fabric-powerbi-architect` (this marketplace) | its capacity and model skills |

## How to hand off

1. Finish the decision first. Record it in the decision log or an ADR (`architecture-decision-record`) with the requirement it serves.
2. Write a short build brief (see `build-handoff`): the decision, the Foundry resource and project placeholders, region, networking mode, identities and roles, model deployments, tools and connections, guardrail, evaluation gate and acceptance checks.
3. Name the official skill and sub-skill and tell the user to run it with that brief. The `microsoft-foundry` skill runs a dependency check first and asks for its own confirmations; let it.
4. Do not reimplement what the official plugin does. If it cannot do something the design needs, say so and record an open item instead of improvising.
