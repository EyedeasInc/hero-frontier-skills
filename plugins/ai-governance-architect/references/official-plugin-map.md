# Handing governance work to admins and Microsoft's official tools

This plugin decides what to control and why. Administrators configure the controls in Microsoft's admin centers, and Microsoft's official plugins build changes into custom agents. Versions are in `upstream.json` with the date they were tested.

## Install

```text
/plugin marketplace add microsoft/agent365-skills
/plugin install agent365@agent365-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin marketplace add microsoft/power-cat-skills
```

Microsoft MCP Server for IT Admins (Claude Code example from Microsoft Learn; register your own app first, see [get started](https://learn.microsoft.com/graph/mcp-server/get-started)):

```bash
claude mcp add --transport http --client-id <REGISTERED_APP_CLIENT_ID> mcp-admin https://mcp.svc.cloud.microsoft/admin
```

It runs with the signed-in user's own Entra roles, needs admin consent for `MCP.Server.Access`, and asks the user to confirm every write. The older `/enterprise` endpoint is deprecated.

## Decision to implementer

| Decision this plugin made | Who or what implements it | Start with |
|---|---|---|
| Register a custom agent (any framework) with Agent 365 | `agent365` plugin | `a365-setup`, which delegates to `make-a365-agent` or `make-ai-teammate` |
| Agent 365 observability for a custom agent | `agent365` plugin | `instrument-observability`, then `a365-code-validator` |
| Block sensitive prompts before the model in custom agent code | `agent365` plugin | `purview-dlp-integration` |
| Test a custom agent locally before release | `agent365` plugin | `test-local` |
| Change a Copilot Studio agent (authentication, knowledge, actions) or run evaluations | `copilot-studio` plugin | its author and test sub-agents |
| Redesign a Copilot Studio or Microsoft 365 Copilot agent a review flagged (rung, harness, grounding, credentials) | `copilot-agents-architect` (this marketplace), then the `copilot-studio` plugin | `extend-or-build`, `copilot-studio-agent-design`, `knowledge-and-grounding` |
| Guardrails, evaluation gates, network isolation and identity for a Microsoft Foundry app or agent | `foundry-agents-architect` (this marketplace), then Microsoft's `azure` plugin | `responsible-ai-controls`, `evaluation-plan`, `foundry-infrastructure` |
| Delivery workflow for code changes in a custom agent (Agent 365 instrumentation, Purview DLP calls, fixes from a review) | `hypervelocity-engineer` (this marketplace), alongside the `agent365` plugin that builds it | `research-plan-implement`, `quality-gates` |
| Power Platform environment groups, data policies, managed environments | `power-platform-architect` (this marketplace), then a Power Platform admin | `environment-strategy`, `governance-dlp` |
| Power Platform governance reports | `powercat-governance` | its report skills |
| Agent settings, approvals, management rules, templates, tools allowlist | AI Administrator | Microsoft 365 admin center > **Agents** |
| Agent identities, sponsors, Conditional Access for agents, access packages | Conditional Access Administrator, Identity Governance Administrator | Microsoft Entra admin center |
| Labels, DLP for Copilot, retention, audit, eDiscovery, insider risk | Compliance Administrator (and role groups such as DLP Compliance Management) | Microsoft Purview portal |
| Restricted Content Discovery, access control, site access reviews | SharePoint Administrator | SharePoint admin center |
| Security for AI, real-time protection, advanced hunting | Security Administrator | Microsoft Defender portal |
| Defender for AI Services on Foundry Models | Subscription Owner or Contributor | Azure portal > **Defender for Cloud** |
| Read-only verification of Entra posture | Admin using Microsoft MCP Server for IT Admins | natural language read questions |
| Executive brief for the governance program | `frontier-engineer` (this marketplace) | `executive-brief` |

## How to hand off

1. The decision is recorded with an owner (decision log or ADR) and its policy ID.
2. Write a brief (see `build-handoff`): goal, who acts, where, settings, mode, acceptance check, rollback.
3. Name the admin role or official plugin skill. If the plugin is missing, give the install commands above.
4. Do not reimplement what an official plugin does; if nothing covers a need, record an open item.
