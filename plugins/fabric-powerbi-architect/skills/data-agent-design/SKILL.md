---
name: data-agent-design
description: "Design, govern and evaluate Microsoft Fabric data agents: when a data agent fits versus Copilot or the Fabric IQ integrations, prerequisites and tenant settings, data sources (up to five: lakehouse, warehouse, semantic model, KQL database, mirrored database, ontology, Microsoft Graph) and table selection, agent instructions, data source instructions and example queries, runtimes, publishing and versioning, sharing permissions and least privilege on sources, consuming from Copilot Studio, Microsoft Foundry, Microsoft 365 Copilot and MCP clients, quality evaluation with the Python SDK, ALM, limits, and capacity impact. WHEN: Fabric data agent, data agent in Copilot Studio, publish data agent to Microsoft 365 Copilot, data agent MCP server, data agent permissions, data agent instructions, example queries, evaluate data agent, data agent accuracy, data agent capacity cost, natural language Q&A over Fabric data."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Fabric data agent design

A Fabric data agent is a configurable, read-only virtual analyst over a bounded data domain. It turns a question into SQL, DAX or KQL, runs it with the asking user's identity, and answers in plain language. It is generally available; several features around it are preview, and this skill labels each one.

Microsoft's baseline: [Fabric data agent concepts](https://learn.microsoft.com/fabric/data-science/concept-data-agent), [Create a Fabric data agent](https://learn.microsoft.com/fabric/data-science/how-to-create-data-agent).

## Is a data agent the right tool?

| Need | Better fit | Why |
|---|---|---|
| Answers from an existing Power BI report or model in Microsoft 365 Copilot Chat, Agent Builder or an MCP client, with no configuration | Fabric IQ integrations (Fabric IQ MCP server, Copilot Chat) | No item to build; the host's AI does the reasoning; query cost lands on the model's capacity |
| Tailored Q&A across several sources with your own routing rules, terminology and examples | **Fabric data agent** | Instructions, example queries, up to five sources, publish and share |
| Help writing notebook code or warehouse queries inside Fabric | Copilot in Fabric | Preconfigured, not a shareable item |
| Watch live data and act when a rule fires | Operations agent (`operations-agent-design`) | Data agents are read-only and never trigger jobs or flows |
| Answers from PDFs, Word files or other documents | Foundry IQ or Copilot Studio knowledge | Data agents do not read unstructured files |

Out of scope by design: "why" questions that need causal or statistical analysis. Say so to stakeholders up front.

## Prerequisites and tenant settings

- A paid **F2 or higher** capacity, or Power BI Premium P1 or higher with Fabric enabled.
- Tenant settings (**OneLake catalog** > **Govern** > **Configurations** > **Tenant settings**; allow up to an hour): **Users can use Copilot and other features powered by Azure OpenAI**, **Capacities can be designated as Fabric Copilot capacities**, and, for capacities outside the US and EU data boundary, the two cross-geo settings for data **processed** and **stored** outside the capacity's geographic region. Ontology sources also need the ontology tenant settings.
- Conversation history is stored up to 28 days unless the user clears it.
- **Compliance boundary:** when the agent is consumed from Microsoft Foundry, Copilot Studio, Microsoft 365 Copilot or an MCP client, responses can leave Fabric's compliance boundary and geography under that service's terms. Record the customer's acceptance in the decision log.
- The agent cannot query a source whose workspace capacity is in a different region from the agent's capacity.

## Data sources and context

- Up to **five** sources in any mix: lakehouse (tables only, not files), warehouse, Power BI semantic model, KQL database, mirrored database, ontology, Microsoft Graph. Shortcut tables and cross-tenant OneLake shares work.
- Select only the tables that answer the target questions; a focused set of well named tables works better than selecting everything. Microsoft notes that descriptive table and column names help the agent generate accurate queries.
- **Agent instructions:** routing (which source answers which kind of question), business terms, default filters and time grain, how to present results. Keep them in English; non-English questions and instructions are not supported.
- **Data source instructions and descriptions:** joins, column meaning, enumerations, gotchas for that one source.
- **Example queries:** up to 100 question and query pairs per source. Not supported for semantic model sources; for those, invest in the model itself (descriptions, synonyms, hidden technical columns, `semantic-model-standards`). Validate pairs with the SDK `evaluate_few_shots` function.
- **Build agent with AI** (preview, SQL and Eventhouse sources only) drafts instructions, descriptions and example queries for review.
- **Runtime:** use the **Standard runtime** (generally available) for production; the **Preview runtime** brings newer query generation and features such as topics and schema object descriptions. Model upgrades apply to both.
- Answers are capped for conversation, not extraction: Learn documents 25 rows and 25 columns, with a preview raising the cap to 1,000 rows. Point bulk needs at reports or exports.
- With ontology sources, keep relationship names unique, and note the known issue that a data agent does not work with an ontology bound to semantic models.

## Security and sharing

- The agent always uses the asking user's credentials; row and column level security and Purview DLP and access restriction policies apply. Sharing or publishing the agent never grants access to its sources.
- Minimum source permission to query through the agent: semantic model **Read** (no Build, no workspace role), lakehouse Read, warehouse Read (SELECT), KQL database **Reader**, ontology Read plus Read on the bound sources. Grant Build or Write only to people who change the model or use **Prep for AI**.
- Sharing levels: no extra permission (query the **published** version only), **View details**, **Edit and view details**. Sharing before publishing leaves default users with nothing to query.
- Precedence when instructions conflict: organizational intent, then role based intent, then developer instructions, then user prompts.
- Workspace outbound access protection (preview for data agents) governs which external sources the agent may reach; the Microsoft managed Azure OpenAI endpoint is not subject to it.
- Purview risk discovery, audit, eDiscovery and Insider Risk Management for agent prompts and responses are preview; plan for interactions being discoverable.
- Service principal authentication for custom apps and Foundry agents calling the agent is preview.

## Publish, then consume

Publishing creates a read-only published version; the draft keeps evolving without affecting users. Write the publish **description** carefully: Copilot Studio, Microsoft 365 Copilot (as `description_for_model`) and MCP clients use it to decide when to call the agent. Republish after every draft change you want consumers to see.

| Channel | How | Status and notes |
|---|---|---|
| Microsoft 365 Copilot and Teams | **Publish** > publish to Microsoft Copilot (Agent Store); users chat directly or `@` mention it | Needs a Microsoft 365 Copilot license or Office 365 commercial subscription and user licenses, same tenant and same sign in. The first publisher becomes sole owner in Microsoft Copilot; add co-owners so others can republish or delete. The Copilot orchestrator may rephrase answers; ask in the description for output as-is. User feedback to creators (preview) needs the admin **Agent feedback sharing** setting and a republish. |
| Copilot Studio | Add as a **tool** to an agent on the GitHub Copilot harness, or the earlier **connected agent** option (preview) | Choose **User authentication** (each user needs agent and source access) or **Agent author authentication** deliberately and record it. Copilot Studio usage consumes Copilot Credits. |
| Microsoft Foundry | Add through Fabric IQ in a Foundry agent | Preview. Same tenant and account, published agent, Foundry project with a deployed model; `DataAgent.Execute.All` needs admin consent for bring-your-own Entra apps. Foundry costs are separate. |
| MCP clients | Each published agent is an MCP server with one tool; endpoint `https://api.fabric.microsoft.com/v1/mcp/workspaces/<workspaceId>/dataagents/<dataAgentId>/agent`, token scope `https://api.fabric.microsoft.com/.default` | Streamable HTTP; no dynamic client registration, so the client must bring its own Fabric token (user or service principal). |

The separate Fabric IQ MCP server (Power BI reports and models) does not serve data agents or ontologies.

## Quality and evaluation

1. Write a set of real questions with expected answers from the business owner before building (a CSV with `question` and `expected_answer` columns feeds the SDK); include edge cases and questions the agent should decline.
2. Test in the agent, read the generated query for every answer, and fix the cause (table selection, instructions, example queries, model descriptions), not the symptom.
3. Automate with the Fabric data agent Python SDK (`fabric-data-agent-sdk`, preview): `evaluate_data_agent` against a published stage, `get_evaluation_summary`, `get_evaluation_details`, and a custom `critic_prompt` when format varies. Compare draft and published versions on the same set.
4. Use **Diagnostics** for support cases. Re-run the set after every change, every source schema change and every runtime switch.
5. Operate: audit logs, a human escalation path for sensitive questions, and a periodic review of instructions.

## ALM

Data agents support Git integration and deployment pipelines; promote dev, test and production like any Fabric item, and keep the evaluation set in the repository.

## Capacity impact

Each question bills **AI Query** under the **LlmPlugin** item kind (background, smoothed over 24 hours): 100 CU seconds per 1,000 input tokens, 10 per 1,000 cached input tokens, 400 per 1,000 output tokens. Instructions, example queries and conversation history all add input tokens. The generated SQL, DAX or KQL is billed separately to the engine that runs it. When the capacity is exhausted everything throttles, so pilot, measure in the Capacity Metrics app, then scale. Estimate with `capacity-licensing` (`scripts/estimate_iq_consumption.py`).

## Output

1. Fit decision (data agent, Fabric IQ integration, Copilot, operations agent) with reasons.
2. Scope: target questions, sources, tables, and out of scope questions.
3. Instructions, data source instructions and example query plan.
4. Security: source permissions per audience, sharing level, authentication mode per channel, compliance boundary acceptance.
5. Channels and their status (preview or generally available).
6. Evaluation set, pass threshold and owner.
7. Capacity estimate and measurement plan.
8. Open items, decision log and sources with dates.

Hands-on: Microsoft's `fabric-skills` plugin, the Fabric data agent MCP endpoint, and the `copilot-studio` plugin for the Copilot Studio side. Model quality first: `semantic-model-standards`.
