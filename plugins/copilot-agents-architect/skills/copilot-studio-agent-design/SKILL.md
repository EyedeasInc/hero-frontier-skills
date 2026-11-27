---
name: copilot-studio-agent-design
description: "Design a Copilot Studio agent before anyone builds it: harness (standard, Microsoft Copilot, Customer Conversation), generative versus classic orchestration (NLU, NLU+, CLU), topics including system topics and Fallback, instructions and descriptions, knowledge, tools (connectors, REST, MCP, prompts, computer use), agent flows and workflows, autonomous and event triggered behavior, child, connected and A2A agents, channels, authentication, voice and reasoning models, and the Copilot Credit impact of each choice. Produces a design document and an evaluation set for Microsoft's Copilot Studio plugins. WHEN: design a Copilot Studio agent, topics or generative orchestration, fallback topic design, autonomous agent design, event triggers, agent flows versus Power Automate, prompt actions, computer use, multi-agent Copilot Studio, connected agents, A2A, MCP in Copilot Studio, which channels, Copilot Studio harness choice."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot Studio agent design

Copilot Studio gives makers many ways to do the same thing: a topic or a tool, an agent flow or a reasoning step, a child agent or a connected agent. Each choice changes behavior, testing effort and the credit bill. This skill makes those choices on paper, with reasons, before the build.

Use it after `extend-or-build` chose rung 5. Facts and statuses are in `../../references/platform-facts.md`; rates in `../../references/licensing-facts.md`. Copy `assets/agent-design-template.md` to `design/<agent>.md` and fill it as you go.

## 1. Confirm the harness

Re-check the harness choice against the work:

- **Standard** when the conversation is structured, some answers must be exact, traffic is high and latency matters, or the agent depends on established channels and features.
- **Microsoft Copilot** when the work is long-running, spans several systems, reasons over large files or produces documents, and the business case covers higher credit use and less predictable paths. Work IQ is added by default here.
- **Customer Conversation** for customer-facing voice and chat with defined escalation to people.

Record the harness as a load-bearing decision. Migrating later creates a new agent.

## 2. Orchestration and topics (standard harness)

- **Generative orchestration** (default): the agent chooses topics, tools, knowledge and other agents by their **names and descriptions**. Write a distinct, specific description for each; generic ones ("helps with questions") cause misrouting. Put the orchestration rules in the agent's instructions.
- **Classic orchestration** when answers must follow authored paths exactly or the environment has generative orchestration turned off. Choose NLU (5 to 20 phrases per topic), NLU+ (large topic sets, voice, needs Dynamics 365 Contact Center licensing) or Azure CLU (existing Azure models).
- **Topics** to design explicitly:
  - business topics for the steps that must be deterministic (collect fields, approvals, legal wording);
  - **Conversation Start** (say that responses may be AI generated);
  - **Fallback**: what happens when nothing matches. Decide between a clarifying question, knowledge search, escalation, or a generative call, and log unmatched phrases to improve topics;
  - **Conversational boosting** and generative answers nodes: avoid duplicating the orchestrator's own knowledge search (Learn warns this produces duplicate replies; use **A plan completes** and response formatting to control the final answer);
  - escalation or handoff to a person, and the error topic.
- Respect limits: five messages per topic or action chain and 128 topics or actions per orchestration with generative orchestration; 1,000 topics per agent.

## 3. Knowledge

Run `knowledge-and-grounding` for each source. In the design, list source, scope, authentication, freshness and owner, and decide whether tenant graph grounding with semantic search is turned on (10 credits per message for users without Microsoft 365 Copilot; requires **Authenticate with Microsoft**).

## 4. Tools and actions

| Need | Prefer | Credit effect |
|---|---|---|
| Call a system with a Power Platform connector | Connector tool | Agent action, 5 credits |
| Call a REST API without a connector | Custom connector or REST tool | Agent action |
| Use an MCP server's tools or resources | MCP server tool | Agent action |
| A fixed multistep process, approvals, audit | Agent flow (standard harness) or workflow (Microsoft Copilot harness) | 13 credits per 100 flow actions; cloud flows bill to Power Automate instead |
| Summarize, classify, extract with a reusable prompt | Prompt tool (prompt action) | Basic, standard or premium text tool rate |
| Operate a system with no API through its screens | Computer use | 5 credits per step (15 premium), plus Cloud PC hours; hosted browser is preview and not for production |
| Delegate to another agent | Child, connected or A2A agent | Depends on the called agent |

Inside a workflow, keep the deterministic steps (connectors, conditions, loops, variables) separate from the AI steps (agent, prompt, classify, Microsoft 365 Copilot, human review), and use a human review step before anything costly or customer facing. Reza Dorrani's workflow tutorials show the pattern on email triage (classify, then a different AI block per branch) and on document approvals (an agent node with structured JSON output feeding a deterministic approval and an audit log). Daniel Christian notes that an inline agent built inside a workflow is not registered in Agent 365, so record inline agents in the agent inventory yourself if governance depends on that registry (both credited in `../../references/community-credits.md`; check [the agent node in workflows](https://learn.microsoft.com/microsoft-copilot-studio/workflows-experience/agent-node-workflow) for current behavior).

For each tool, write its description, inputs and outputs, authentication (user or maker credentials) and what happens on failure.

## 5. Autonomy and triggers

- Event triggers (record created, email received, schedule) make the agent autonomous. Autonomous runs are billed even for Microsoft 365 Copilot licensed users, and each trigger execution counts as a flow action.
- Decide whose credentials the agent uses. Maker credentials on an autonomous agent act for everyone; record this as a risk for `ai-governance-architect`. On the Microsoft Copilot harness, shared autonomous agents (preview) run with each user's own credentials.
- Add human approval before any action that is costly or irreversible.
- Set a monthly consumption limit for the agent and a pay-as-you-go overflow decision.

## 6. Multi-agent design

- **Child agents**: lightweight specialists inside one agent; same owner and lifecycle.
- **Connected Copilot Studio agents**: separate owners and release cadence in the same environment.
- **A2A agents** (GA on the standard harness): agents hosted elsewhere that implement A2A; you are responsible for data flows, quality, permissions and oversight of external agents.
- **Foundry, Fabric data, Agents SDK agents**: preview as connected agents.
- **Agents or workflows as the orchestrator.** Daniel Christian's comparison: orchestrating sub-agents from an agent relies on instructions alone, needs the sub-agents published, and is the route when you must call external agents; orchestrating from a workflow gives explicit steps (classify, conditions, human review) with inline or existing agents, suits autonomous scenarios, but cannot call external agents. Pick per scenario and record it.
- Keep the parent's instructions explicit about the orchestration pattern and keep each sub-agent description distinct.

## 7. Channels and authentication

List each channel (Teams and Microsoft 365 Copilot, SharePoint, website, telephony, Direct Line, MCP or A2A channels in preview) with its authentication: **Authenticate with Microsoft** for internal grounded agents, manual authentication for custom identity providers, none only for public content. Channel deployment, sharing and web channel security are not solution aware: note them for `agent-alm`.

## 8. Behavior and models

- Model choice per agent (default model, external models need the admin setting). Reasoning models add 10 credits per 1,000 tokens on top of the feature rate: use them only where a test shows they change the outcome.
- Voice tier, if any, and its per-minute rate.
- Plan for model upgrades: Copilot Studio lets you hold the current model for up to 30 days after a new default; run the evaluation set in that window.

## 9. Evaluation set

Write at least fifteen test cases: happy paths per topic or tool, fallback cases, refusal cases, permission cases (two users with different access), and failure of each external system. Choose test methods (general quality, compare meaning, capability use, custom classification). These feed `agent-alm` quality gates.

## Output

The filled design template, a credit driver list for `copilot-credits-estimate` (answers, actions, flow actions, tenant graph grounding, prompt calls, computer use steps, reasoning tokens per conversation or run), and open items. Hand to `build-handoff` when the harness and load-bearing choices are Accepted.

## Rules

- Mark every preview feature, with Learn link and date. Do not design production on a preview without an ADR.
- Every tool and agent has a named owner.
- Security, Responsible AI and governance depth go to `ai-governance-architect`; environment and data policy design goes to `power-platform-architect`; pro-code agents with custom models go to `foundry-agents-architect`.
