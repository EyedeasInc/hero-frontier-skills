---
name: declarative-agent-design
description: "Design a declarative agent for Microsoft 365 Copilot, built in Agent Builder or as pro-code with Work IQ Dev Tools or Microsoft 365 Agents Toolkit: purpose and audience, instructions, conversation starters, knowledge (SharePoint, OneDrive, Copilot connectors, Dataverse, embedded files, email, people, Teams messages and meetings, web), capabilities (code interpreter, image generator, skills), API and MCP actions, licensing fit per user group, sharing, org catalog and admin approval, and an evaluation set. Produces an agent design card for the builder. WHEN: design a declarative agent, Agent Builder agent design, agent instructions, conversation starters, add an API plugin, MCP plugin for Copilot, Copilot connector for an agent, can Copilot Chat users use this agent, publish agent to org catalog, SharePoint agent."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Declarative agent design

A declarative agent runs on Microsoft 365 Copilot's orchestrator and models. You decide its purpose, instructions, knowledge, capabilities and actions; Microsoft runs it. That makes the design the whole job: there is no code path to fix a vague instruction or an overshared library later.

Use this after `extend-or-build` chose rung 3 (Agent Builder) or rung 4 (pro-code declarative agent). Learn's references: [Declarative agents](https://learn.microsoft.com/plugins/overview-declarative-agent), [capabilities and licensing](https://learn.microsoft.com/plugins/prerequisites#agent-capabilities-and-licensing-models).

## Steps

1. **Confirm an agent is needed.** Learn's test: a named experience for a defined audience and outcome, consistent instructions, curated knowledge, selected actions. If an existing approved agent or plain Copilot can do it, stop and say so.
2. **Pick the tool.**
   - **Agent Builder** for business-owned agents with supported knowledge and no external actions. Shared directly or submitted to the org catalog for admin approval. Custom skills in Agent Builder are preview.
   - **Work IQ Dev Tools** for new pro-code declarative agents and plugins (Microsoft's recommended route; it does not target custom engine agents).
   - **Microsoft 365 Agents Toolkit** for existing Toolkit projects or when its project controls are needed. Sideloading custom apps must be allowed for developers.
   - Source control and rollback are a real reason to go pro-code; a practitioner point credited to Andrew Connell (see `../../references/community-credits.md`).
3. **Write the licensing fit table** before choosing knowledge. For each user group, mark which capabilities work:

   | Capability | Copilot Chat, no usage billing | Copilot Chat, usage billing | Microsoft 365 Copilot |
   |---|---|---|---|
   | Instructions, web search, code interpreter, image generator, custom actions, MCP Apps | yes | yes | yes |
   | SharePoint, Copilot connectors, embedded files, Dataverse | no | yes, billed in credits | yes |
   | Email, people, Teams messages, Teams meetings | no | no | yes |

   A user can open the agent only if every capability it uses is available to them. If one group lacks a requirement, either drop the capability, split the agent, or record the cost of usage-based billing.
4. **Design the content** and record it in the agent design card below.
   - **Instructions:** role, scope, the tasks it does and refuses, tone, output format, how to cite sources, what to do when knowledge has no answer. Keep them specific to the configured knowledge and actions; vague instructions are the most common cause of poor answers.
   - **Conversation starters:** three to six that show real tasks and set expectations.
   - **Knowledge:** scope each source as narrowly as possible (specific sites or folders, scoped web search with up to four sites in older schema versions). Run `knowledge-and-grounding` for permissions and quality.
   - **Actions:** API plugin (OpenAPI) for REST services, MCP plugin for remote MCP servers. Actions exist only inside the agent; they are not standalone packages. Decide authentication (none, API key, OAuth, Entra SSO) and who registers the app.
   - **Capabilities:** code interpreter, image generator, skills (manifest 1.9 or later for pro-code skills; in tenants with Information Barriers, end users cannot add skills to agents they create).
5. **Plan distribution.** Personal use, sharing with named people or groups, or org catalog with admin approval in the Microsoft 365 admin center. Note government cloud limits: GCC High and DoD support pro-code agents; Agent Builder is available in GCC High but not DoD.
6. **Write an evaluation set** of at least ten real prompts with expected answers and sources, including two that should be refused. Microsoft's `m365-agent-evaluator` skill can run them for pro-code agents.
7. **Hand off** with `build-handoff`.

## Agent design card

```markdown
# Agent: <name>
Owner: <name> | Support: <team> | Rung: Agent Builder / pro-code declarative
Audience: <groups> | Channels: Copilot Chat, Teams, Word, ...
Purpose (one sentence):
Instructions: <draft>
Conversation starters: 1. ... 2. ... 3. ...
Knowledge: <source, scope, owner, freshness>
Capabilities: <code interpreter, image generator, skills>
Actions: <API or MCP, operations, auth, app registration owner>
Licensing fit: <table from step 3>
Distribution: <share / org catalog>, approver: <name>
Evaluation set: <file>
Open items: <O-n>
```

## Rules

- Never promise a capability to a user group that the licensing table says they cannot use.
- Do not place sensitive libraries behind an agent until oversharing is checked; the agent respects permissions, so overshared content will surface.
- Mark preview features as preview with the Learn link and date.
- Security, compliance and Responsible AI sign-off go to an AI governance architect.
