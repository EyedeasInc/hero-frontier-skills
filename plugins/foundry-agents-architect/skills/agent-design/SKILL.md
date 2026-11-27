---
name: agent-design
description: "Design agents on Microsoft Foundry Agent Service: prompt agent, Copilot harness, voice-based prompt agent, hosted agent (Microsoft Agent Framework, LangGraph or custom code) or the Responses API from your own app; single agent versus multi-agent with workflows, A2A and Agent Framework orchestrations (sequential, concurrent, handoff, group chat, Magentic); tools and toolboxes (MCP, OpenAPI, functions, Foundry IQ, code interpreter, web search, Logic Apps), tool search and skills; long-term memory; conversation tracking; approval controls and human in the loop; autonomy, routines and kill switches; migration from classic agents and Connected Agents. WHEN: design an agent, single or multi-agent, which agent type, hosted agent or prompt agent, Agent Framework, connected agents replacement, A2A, MCP server tools, toolbox, tool approval, human in the loop, agent memory, orchestration pattern, agent instructions, migrate classic agents."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Agent design

Design the agent or agents: runtime, roles, tools, memory, orchestration and oversight. Read A3, B3, B4 and E1 of the assessment first. Check every preview flag on Learn before you write it into a design; `../../references/foundry-facts.md` lists the status on its checked date.

## 1. Do you need an agent at all?

An agent chooses its own steps. If the task is a fixed sequence, a deterministic workflow or plain code is cheaper and easier to test; spend model calls only where reasoning is needed (Bart Wullems, credited). A single model call with retrieval may be enough for question answering.

## 2. Choose the runtime

| Runtime | Choose when | Watch |
|---|---|---|
| Prompt agent | Instructions, a model and supported tools are enough; you want Foundry to run, version, trace and scale it | Default for most agents. Author in the portal, SDK, REST or `azd` |
| Prompt agent on the Microsoft Copilot harness (preview) | Multi-step tool, skill, file or command workflows without operating harness code | Chosen at creation during the initial preview; cannot be added later; every response call must pass a `conversation` |
| Voice-based prompt agent | Real-time spoken conversations through Voice Live, phone channels | Some voice features need a preview opt-in |
| Hosted agent | Your own framework or orchestration code, custom protocols or webhooks, compute control, stateful files, long-running resilient work | Billed per session for allocated CPU and memory, including idle time until suspension; stop sessions when done |
| Responses API from your own app | The app owns the agent definition and changes model, instructions and tools per request | No saved agent, no Copilot harness, no prompt-agent optimization |

Source: https://learn.microsoft.com/azure/foundry/agents/overview

For hosted agents, Microsoft documents Agent Framework (the successor to Semantic Kernel and AutoGen), LangGraph, the OpenAI Agents SDK and others. Teams on Semantic Kernel or AutoGen should follow Microsoft's migration guides (https://learn.microsoft.com/agent-framework/migration-guide/).

## 3. Define each agent

For every agent write: role, goal, boundaries (what it must never do), inputs, outputs (schema when another system consumes them), conversation tracking approach (Foundry conversations, or your own state in a hosted agent), model deployment (from `model-selection`), tools, knowledge (from `retrieval-design`), memory, guardrail (from `responsible-ai-controls`) and identity.

Keep instructions short and specific; they are resent on every turn and multiply token cost.

## 4. Tools

| Tool | Use for | Notes |
|---|---|---|
| Foundry IQ (knowledge base, MCP) | Grounding on enterprise content | See `retrieval-design` |
| MCP servers | Actions and data exposed by MCP | Set `allowed_tools` to a non-empty list (empty allows all); treat tool descriptions and results as untrusted; require approval for writes |
| OpenAPI | REST APIs with a spec | No OAuth identity passthrough |
| Function calling | Logic your app runs client side | Not available through a toolbox |
| Azure Functions, Logic Apps workflows | Durable, long-running or connector-heavy actions | Logic Apps handles retries and human approvals in the workflow |
| Code interpreter, file search | Analysis and file Q&A | Bill on their own meters |
| Web search, Grounding with Bing | Public web facts | Separate charges and terms |
| A2A | Calling another agent's A2A endpoint | Use the GA `a2a` tool type for new work |
| SharePoint, Fabric data agent, Work IQ, Fabric IQ | Microsoft 365 and Fabric data | Fabric design goes to `fabric-powerbi-architect` |

Group shared tools in a **toolbox** when several agents use them: one MCP-compatible endpoint, central credentials, guardrails, versioning, and **tool search** so hundreds of tools do not flood the context. Skills in a toolbox are preview. https://learn.microsoft.com/azure/foundry/agents/concepts/toolbox-overview

Keep tool output small: tool results are replayed on later turns, so trim fields and page large lists (Bart Wullems, credited).

## 5. Memory

Short-term memory is the conversation. Long-term memory (preview) uses a memory store per agent with user profile, chat summary and procedural memory, segmented by `scope` (per user or team), with item-level create, read, update and delete and a default TTL. Specify what must not be remembered with `user_profile_details` (for example credentials, precise location, financial details) and set retention to match the privacy requirement. https://learn.microsoft.com/azure/foundry/agents/concepts/what-is-memory

## 6. Single or multi-agent

Start with one agent and good tools. Split only when roles need different models, permissions, owners or release cycles, or when one prompt becomes unmanageable.

| Pattern | Use | Build with |
|---|---|---|
| Sequential pipeline | Fixed stages (extract, check, draft) | Agent Framework sequential orchestration in a hosted agent |
| Concurrent | Independent analyses merged | Agent Framework concurrent |
| Handoff | Interactive routing between specialists with the user in the loop | Agent Framework handoff |
| Group chat or Magentic | Dynamic collaboration under a manager | Agent Framework group chat or Magentic; test heavily |
| Agent calling another team's agent | Cross-team or cross-platform | A2A tool |
| Visual low-code orchestration | Business process with connectors and approvals | Azure Logic Apps calling Foundry agents |

Rules to state:
- The classic **Connected Agents** tool does not exist in the new Agent Service; replace it with A2A or workflows before classic agents retire on March 31, 2027.
- The Foundry **workflow designer** and in-portal workflow execution are not supported after December 1, 2026. Export YAML and run it as a hosted agent, or use Agent Framework workflows or Logic Apps. Hosted agents are not supported in the designer.
- The AI Red Teaming Agent does not support workflow agents as targets; plan other adversarial tests for them.

Sources: https://learn.microsoft.com/azure/foundry/agents/concepts/workflow and https://learn.microsoft.com/agent-framework/workflows/orchestrations/

## 7. Oversight and approvals

Classify each action from B3: read, reversible write, irreversible or external (send, pay, delete, change access).

- **Irreversible or external actions require approval** every time. For MCP tools set `require_approval` to `always`. For toolbox tools the endpoint does **not** block the call: your runtime must pause, show the tool name and arguments, collect the decision and resume or reject that exact call. A system prompt instruction alone does not enforce approval.
- In Agent Framework, mark tools as approval-required; orchestrations pause and emit a request for a human decision.
- Log every approval and tool call for audit (`observability-and-operations`).
- For autonomous runs (routines on a schedule or event), name an accountable owner, limit tools to the minimum, and define the kill switch: disable the routine, revoke the agent identity's roles, or roll traffic back to a previous version.

## Output

An agent design section with: runtime decision, agent cards, tool table with identity and approval per tool, toolbox plan, memory plan, orchestration diagram in words, oversight matrix, migration notes, open items. Write ADRs for runtime and autonomy (load-bearing). Hand build work to Microsoft's `microsoft-foundry` skill (`create`, `create managed harness`, `create voice`, `deploy`, `invoke`, `routine`).
