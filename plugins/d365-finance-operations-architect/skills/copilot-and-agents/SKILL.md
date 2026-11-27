---
name: copilot-and-agents
description: "Design Copilot and AI agents for Dynamics 365 finance and operations apps: what Copilot features exist, Microsoft's prebuilt agents (Account Reconciliation, Procurement Agent supplier communications, Expense, Time, Approvals) and the agent deployment wizard, custom agents on the Dynamics 365 ERP MCP server (data, form and action tools, version and environment prerequisites, Allowed MCP Clients, security trimmed by role), AI tools in X++ with ICustomAPI, the System agent role, and Copilot Credit billing for Copilot Studio versus other clients. Retired paths flagged (static ERP MCP server retired October 1, 2026). WHEN: build an agent for Dynamics 365 Finance, ERP MCP server, connect GitHub Copilot or Claude to finance and operations, Copilot in finance and operations, account reconciliation agent, supplier communications agent, agent security role, how much do ERP agents cost, Copilot Studio with finance and operations."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot and agents in finance and operations

Read assessment D5 and E1. Start from the task the business wants to hand over, who supervises it, and what the agent must never do alone. Then choose the lightest option.

## Step 1: Prebuilt before custom

- **Copilot features** in all finance and operations apps include generative help and guidance, workflow history summary, chat with finance and operations data, and Immersive Home (production ready preview); Finance adds collections coordinator and customer page summaries and agent management (production ready preview) ([Copilot capabilities](https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/copilot/copilot-for-finance-operations)).
- **Prebuilt agents** deployed with the agent deployment wizard from Copilot Hub in the Power Platform admin center: Procurement Agent (supplier communications), Account Reconciliation agent (production ready preview), and Project Operations Expense, Time and Approvals agents ([agent deployment](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/agent-deployment)).
- Mark preview status in every recommendation; production ready previews still change.

## Step 2: Custom agents on the Dynamics 365 ERP MCP server

Facts from [Use Model Context Protocol](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp) and [MCP security](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/mcp/mcp-security):

- **Prerequisites:** version 10.0.47, 10.0.46 PQU-2 or 10.0.45 PQU-7 or later; the **Dynamics 365 ERP Model Context Protocol server** feature (on by default); the agent platform added on **Allowed MCP Clients**; a Tier 2 or higher environment or a UDE (not cloud-hosted environments).
- **Tools:** data tools (find entity types, metadata, create, read, update, delete; `data_find_entities_sql` replaces the OData read from 10.0.48), form tools (open forms, set fields, press buttons through server APIs, for logic that isn't plain CRUD), action tools (`api_find_actions`, `api_invoke_action` over X++ AI tools). Prefer data tools for CRUD; steer the agent in its instructions.
- **Security:** every request runs as an authenticated identity; finance and operations security enforces authorization, business logic and validations still run, and the server stores no customer data. Delegated agents run as the chatting user; autonomous agents have their own identity. Results are trimmed to the role (for example a Purchasing Agent role sees only its menu items, entities and actions).
- **Limits to design around:** US English metadata, ISO dates, some controls unsupported (calendar, org chart, HTML editor, image, radio button, time edit, custom controls), tabs closed by default, no document viewer or file upload controls (use the attachments guidance), admin and security forms excluded, only the "matches" grid filter, unavailable during servicing, and adding it to the in-app Copilot sidecar agent is not yet supported.
- **Retired:** the static Dynamics 365 ERP MCP server with 13 fixed tools retired October 1, 2026. Replace any design that uses it.

## Step 3: Identity and roles

- Give each autonomous agent its own identity with a purpose-built security role holding only the duties it needs; that role is the agent's blast radius.
- Assign the **System agent** role as well so the agent identity is exempt from finance and operations user licensing (agent built in Copilot Studio or using an ERP MCP server). The role grants no permissions; never add privileges to it ([MCP licensing](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp#licensing)).
- Decide which actions need human approval (posting, payments, vendor bank changes) and enforce it with workflow or role design, not only agent instructions.

## Step 4: Cost

| Client | Orchestration | MCP tool execution |
|---|---|---|
| Copilot Studio | Agent Action on the Copilot Studio rate card (5 Copilot Credits per call), includes the MCP execution | Included |
| Other clients (Foundry, GitHub Copilot, Claude Code and others) | The client's own token charges | 0.1 Copilot Credits per tool call; Finance Premium and Supply Chain Management Premium users are exempt |

Business to employee Copilot Studio use is included for Microsoft 365 Copilot licensed users running under their own identity. Run the `licensing-estimate` calculator with tool calls per month per agent; agent turns often make several tool calls, so estimate calls, not conversations.

## Step 5: Business logic the tools don't reach

Write an X++ AI tool implementing `ICustomAPI` with security on its action menu item, deployed through `erp-xpp` on a UDE ([Create AI tools](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-ai-plugins)). See `extensibility-strategy` Step 5.

## Step 6: Build

- Copilot Studio: add the **Dynamics 365 ERP MCP** server on the agent's **Tools** tab, create the connection, add it to the agent ([build an agent](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/build-agent-mcp)); author with Microsoft's `copilot-studio` plugin, and design wider Power Platform pieces with `power-platform-architect`.
- Other clients connect to `<erp-url>/mcp` (for example `https://contoso.operations.dynamics.com/mcp`) after the client ID is allowed. Microsoft's `dataverse` plugin checks that the MCP endpoint matches the confirmed environment before use.

## Output

1. Task inventory: task, prebuilt or custom, supervising role, actions requiring approval.
2. Agent design per agent: client, tools, identity and roles, instructions that steer tool choice.
3. Prerequisites checklist with version and feature status.
4. Cost estimate from `licensing-estimate`.
5. Risks (preview features, unsupported controls, servicing downtime) and an ADR for the agent platform and identity model.
