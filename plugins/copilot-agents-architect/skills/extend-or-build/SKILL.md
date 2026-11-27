---
name: extend-or-build
description: "Decide, per use case, the lowest rung that meets the need: Microsoft 365 Copilot as is, a prebuilt Microsoft or partner agent, Agent Builder, a declarative agent with Copilot connectors, API or MCP actions, a Copilot Studio agent (standard, Microsoft Copilot or Customer Conversation harness), or a custom engine agent handed to `foundry-agents-architect`. Walks a decision tree grounded in Microsoft Learn's published criteria, states for every option why it was chosen or rejected, and records the result for ADRs, cost estimates and build briefs. WHEN: should we build an agent, declarative agent or Copilot Studio, Agent Builder or Copilot Studio, extend Microsoft 365 Copilot, custom engine agent, which agent platform, buy build or extend, prebuilt agents, multi-agent design, which Copilot Studio harness, do we need Foundry."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Extend or build

The most expensive mistake in this space is building on a higher rung than the work needs: a Copilot Studio agent where Copilot Chat with a good prompt would do, or a custom engine agent where a declarative agent would do. The second most expensive is starting so low that the team has to rebuild in three months. This skill finds the right rung per use case and writes down why.

Read the assessment file (`<customer>-agents-assessment.md`) first. If Track A or B is incomplete, say which answers are missing and run with labelled assumptions only if the user agrees. Facts used here are in `../../references/platform-facts.md`; check status on Learn before relying on a preview.

## Four questions first

Adapted, with credit, from Elliot Margot's decision method (see `../../references/community-credits.md`). Answer these per use case before walking the tree:

1. **Who builds and maintains it?** A business owner, a maker team, or professional developers. This often rules a rung out at once.
2. **Where do people use it?** Copilot Chat and Microsoft 365 apps, Teams group chats and meetings, a public website, telephony, another agent.
3. **How complex is the logic?** Answers only, branching and approvals, external actions, scheduled or event-driven runs, long multistep work over files.
4. **Who owns it after go-live?** The team that will fix it when it is wrong must be able to work on the chosen rung.

## Decision tree

Walk in order. Stop at the first rung that meets every requirement, then check the next rung up only for named gaps.

1. **Copilot as is.** Can licensed users get this from Copilot Chat, Copilot in the apps, Researcher or Analyst with a prompt from a prompt library? If yes, the deliverable is a prompt and an adoption step, not an agent.
2. **Prebuilt agent.** Is there a Microsoft or partner agent in the Agent Store (admin center **Agents** > **All agents**) that does this, possibly with configuration? If yes, recommend it, with its owner, data access and licensing checked.
3. **Agent Builder.** Is it instructions plus supported Microsoft 365 knowledge and built-in capabilities, used inside Microsoft 365, owned by the business, with no external actions and no dev, test and production stages? If yes, Agent Builder. Note it can be copied to Copilot Studio later as a snapshot, not a sync.
4. **Declarative agent, pro-code.** Same orchestrator and model as Copilot, but needs API or MCP actions, skills, source control, or knowledge that Agent Builder does not cover? Declarative agent built with Work IQ Dev Tools (or Agents Toolkit for existing projects). Add Copilot connectors (synced or federated) when the knowledge lives outside Microsoft 365. Use `declarative-agent-design`.
5. **Copilot Studio.** Needs an external channel, workflow logic and approvals, Power Platform connectors, event triggers, computer use, connected agents, environments and pipelines, or analytics? Copilot Studio. Then pick the harness:
   - **Standard harness** for structured conversations, deterministic routing, agent flows, high traffic and established channels. Microsoft 365 Copilot inclusion applies to licensed users acting as themselves.
   - **Microsoft Copilot harness** for long-running, reasoning-heavy work across tools and large files, with skills and memory. Usage billed from the first build, no license inclusion. Justify it with a business case; do not pick it because it is newer.
   - **Customer Conversation harness** for customer-facing voice and chat with escalation to people.
   Use `copilot-studio-agent-design`.
6. **Custom engine agent.** Needs your own models or orchestration, group productivity in a Teams channel or meeting, an existing assistant outside Copilot, reach outside Microsoft 365, or proactive messaging that low-code cannot meet? Hand to `foundry-agents-architect`, with the reasons recorded. Low-code first means this rung needs a named gap, not a preference.
7. **Copilot in your own app.** If people work in an application you host, the path is Work IQ APIs (MCP, A2A, REST), Microsoft 365 Copilot APIs or Microsoft Graph from that app, which is a developer decision. Record it and hand to the developer team.

Combine rungs when it helps: a declarative agent for employees and a Copilot Studio agent for the same knowledge on the website; a standard harness agent as the responsive front door and a Microsoft Copilot harness agent that curates content behind it (a pattern Microsoft documents).

## Multi-agent check

When a use case spans several domains, decide between one agent with good descriptions, child agents inside one Copilot Studio agent, connected agents (other Copilot Studio agents, A2A agents, and preview options for Foundry, Fabric data and Agents SDK agents), or separate agents in the Agent Store. Prefer the simplest: every extra agent adds an owner, an evaluation set and a cost line. Note that multi-agent orchestration is not built into declarative agents.

## Cost and licensing sanity check

Before recommending, check `../../references/licensing-facts.md`:

- Will the target users meet every capability's requirement? A declarative agent grounded on SharePoint fails for Copilot Chat users without usage-based billing; email, people and Teams knowledge need the license.
- Is the work autonomous? Then it is billed regardless of licenses.
- Does it use computer use or the Microsoft Copilot harness? Neither is covered by the Microsoft 365 Copilot inclusion.
- Hand a sized scenario to `copilot-credits-estimate` for any rung above Agent Builder.

## Output

For each use case:

1. **Recommendation** in one sentence: the rung, the harness if any, and the channel.
2. **Option table** covering every option in `../../references/coverage-checklist.md` (Extensibility options checklist): chosen or rejected, and the reason in business terms.
3. **Requirements that drove it**, quoting assessment IDs.
4. **Licensing implications** for the target users.
5. **Risks and preview dependencies**, each with the Learn link and date checked.
6. **Next skill**: `declarative-agent-design`, `copilot-studio-agent-design`, `knowledge-and-grounding`, `copilot-credits-estimate`, or a hand off to another plugin (`foundry-agents-architect`, `ai-governance-architect`, `power-platform-architect`).

Write the decision into the assessment decision log as **Proposed** unless a named person accepted it, and offer `architecture-decision-record` for the rung and harness choice.

## Rules

- Never recommend a rung because it is the one you know best or the newest. Name the requirement that rules out the rung below.
- Governance, security and Responsible AI depth go to `ai-governance-architect`; Power Platform environment and data policy decisions go to `power-platform-architect`.
- When community advice and Learn differ, follow Learn and say so.
