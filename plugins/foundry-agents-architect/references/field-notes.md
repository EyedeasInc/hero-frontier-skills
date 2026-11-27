# Field notes

Practical lessons that shape the designs in this plugin. Each note says where it comes from. Community material is paraphrased and credited in `community-credits.md`; Microsoft Learn links are the authority, and where a note and Learn disagree, follow Learn.

## Platform choice

- **Do not start in Foundry when a maker-led agent would do.** If Copilot Studio can meet the need with its connectors, it is usually cheaper to build and run; reach for Foundry when professional developers own the agent and need control of models, grounding, evaluation and deployment. (Elliot Margot, PnP community blog.) Route such cases to a Copilot Studio specialist by role; in this marketplace `power-platform-architect` covers Copilot Studio design.
- **Start with a prompt agent; move to a hosted agent only for a reason.** Learn lists the reasons: your own framework or orchestration code, custom protocols, compute control, stateful files, long-running resilient work. https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agents

## Agents and orchestration

- **Agent or workflow?** An agent chooses its own steps; a workflow follows an explicit graph. Use a workflow when several agents must run in a fixed order, when deterministic code mixes with model steps, or when you need checkpoints, human approval or typed messages. Where a plain function does the job, do not spend a model call on it. (Bart Wullems, MVP.) Microsoft's orchestration patterns: https://learn.microsoft.com/agent-framework/workflows/orchestrations/
- **Approval is enforced by the runtime, not the prompt.** For toolbox tools marked `require_approval: always`, the agent runtime must pause and ask; the endpoint will still execute a call that arrives. https://learn.microsoft.com/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent
- **Connected Agents are gone in the new Agent Service.** Classic designs that relied on them move to the A2A tool or workflows before classic agents retire on March 31, 2027. https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent
- **The workflow designer ends December 1, 2026.** New multi-agent designs go to Agent Framework workflows deployed as hosted agents, or to Logic Apps when a visual canvas is the requirement. https://learn.microsoft.com/azure/foundry/agents/concepts/workflow

## Retrieval

- **Vector search alone misses exact terms.** Combine keyword and vector queries, rerank, drop weak matches by reranker score, and send only a few chunks to the model. Evaluate with a bulk question set that you refresh from real user questions. (Pamela Fox, Microsoft.) Microsoft now says to start new RAG builds with agentic retrieval, which includes semantic ranking: https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview
- **Agentic retrieval has two bills.** Foundry IQ capacity, plus model tokens for query planning and answer synthesis. Match retrieval reasoning effort to question complexity. https://learn.microsoft.com/azure/search/agentic-retrieval-overview

## Networking

- **A private endpoint secures inbound only.** Agent egress needs virtual network injection (set when the resource is created) or a managed virtual network. Test from inside and outside the network, confirm every private DNS zone is linked, and budget for the Cosmos DB, Storage and Foundry IQ resources that standard setup requires. (rgarofalo, Microsoft, Azure Architecture blog.) https://learn.microsoft.com/azure/foundry/agents/concepts/networking-options

## Cost

- **Tool output is paid for again on every turn.** Large JSON tool results are replayed with the conversation; trim fields, page results, or use a compact format for list-shaped results. (Bart Wullems, MVP.) Every attached tool also adds definition tokens to each turn; Learn makes the same point for voice agents and toolboxes use tool search for this reason. https://learn.microsoft.com/azure/foundry/agents/concepts/toolbox-overview
- **Reasoning tokens bill as output tokens.** Cap them and choose reasoning effort deliberately. https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning
- **The portal's agent cost is not the whole bill.** During preview it covers model calls only. Reconcile in Azure Cost Management. https://learn.microsoft.com/azure/foundry/concepts/billing-concepts

## CI/CD

- **azd in GitHub Actions.** Sign in with OIDC and let azd reuse the Azure CLI session, keep client, tenant and subscription IDs in secrets, create one azd environment per pull request, validate templates and tests before provisioning, pass azd outputs between jobs, and tear down with purge when done. (Ronald Bosma, MVP.) Microsoft's hosted agent pipeline: https://learn.microsoft.com/azure/foundry/agents/quickstarts/set-up-cicd-hosted-agent
- **Gate releases on evaluations.** The ai-agent-evals GitHub Action (preview) runs Foundry evaluators against an agent and reports statistical significance. https://learn.microsoft.com/azure/foundry/how-to/evaluation-github-action
