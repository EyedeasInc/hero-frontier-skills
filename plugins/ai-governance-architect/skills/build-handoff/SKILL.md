---
name: build-handoff
description: "Turn an agreed AI governance design into briefs for the people and official Microsoft tools that implement it: Microsoft's agent365 plugin (a365-setup, make-a365-agent, make-ai-teammate, instrument-observability, purview-dlp-integration, a365-code-validator, test-local) for custom agents, the copilot-studio plugin for agent changes, copilot-agents-architect for Copilot Studio agent redesign, foundry-agents-architect for Foundry guardrails and evaluation, hypervelocity-engineer for the delivery workflow when a change is in code, powercat-governance and power-platform-architect for Power Platform governance, the Microsoft MCP Server for IT Admins for read-only Entra checks, and admin center configuration briefs for AI, identity, compliance, SharePoint and security administrators. Does not configure anything itself. WHEN: hand off governance design, implement the policies, which Microsoft plugin builds this, instrument observability for our agent, add Purview DLP to agent code, register an agent with Agent 365, configuration brief for admins, implementation order, what do I run next."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand governance work to the people and tools that implement it

This plugin designs; administrators configure and Microsoft's official plugins build. The map of decisions to official plugins, admin roles and surfaces is `../../references/official-plugin-map.md`. Tested versions are in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no:

1. The policy or control is in the approved policy pack or decision log with an owner.
2. The license it needs is in place or accepted (`estimate-licensing`).
3. Preview features relied on have a named acceptance.
4. The mode to start in (report-only, simulation, audit) is decided.

## Order

Configure in this order so each step has evidence for the next:

1. **See**: Purview Audit, registry baseline, data access governance reports, DSPM assessment.
2. **Contain**: Restricted Content Discovery or access control on high risk sites; agent settings for publisher types and sharing.
3. **Protect**: labels and DLP for Copilot in simulation; Copilot Studio data policies; Conditional Access for agents in report-only.
4. **Detect**: Defender Security for AI Agents, real-time protection in audit, insider risk templates, Defender for AI Services where Foundry Models run.
5. **Enforce**: move each control from simulation or report-only to on, one at a time, after reviewing impact.
6. **Instrument custom agents**: Agent 365 registration and observability through Microsoft's `agent365` plugin.
7. **Operate**: management rules, access reviews, retention, cost alerts, runbooks.

## Brief contents

One brief per control or build item, in the design file or as `handoff/<item>.md`:

- **Goal** and the policy ID or decision it serves.
- **Who acts**: the admin role (AI Administrator, Conditional Access Administrator, Compliance Administrator, SharePoint Administrator, Security Administrator, Power Platform admin) or the official plugin skill, with install commands if the plugin is missing.
- **Where**: admin surface and UI labels verbatim.
- **Settings**: exactly as decided, including mode.
- **Acceptance check**: what must be true afterwards (for example "the report-only policy shows the three unapproved test agents as would-be blocked", "a prompt containing a test credit card number gets the policy message").
- **Rollback**: how to undo it.
- **Out of scope**.

## Official plugin handoffs

- **Custom agents into Agent 365**: `agent365` plugin, start with `a365-setup` (it delegates to `make-a365-agent` or `make-ai-teammate`), then `instrument-observability` (required scopes for store publishing), `purview-dlp-integration` to block sensitive prompts before the model, `a365-code-validator`, `test-local`.
- **Copilot Studio agents flagged by review** (authentication, knowledge, actions, evaluations): the `copilot-studio` plugin's author and test sub-agents.
- **Copilot Studio or Microsoft 365 Copilot agent redesign** (rung, harness, grounding, credentials): `copilot-agents-architect`, which then briefs the `copilot-studio` plugin.
- **Microsoft Foundry apps and agents** (guardrails, evaluation gates, network isolation, agent identity): `foundry-agents-architect` (`responsible-ai-controls`, `evaluation-plan`, `foundry-infrastructure`), which then briefs Microsoft's `azure` plugin.
- **Code changes in custom agents** (Agent 365 instrumentation, Purview DLP calls, fixes a review asked for): `hypervelocity-engineer` for the delivery workflow (Research, Plan, Implement, Review with human gates and quality gates), alongside the `agent365` plugin that builds it.
- **Power Platform environment and data policy depth**: `power-platform-architect` (`environment-strategy`, `governance-dlp`) and Microsoft's `powercat-governance` reports.
- **Entra posture checks**: the Microsoft MCP Server for IT Admins (`https://mcp.svc.cloud.microsoft/admin`) answers read questions with the admin's own permissions. Use it to verify acceptance checks. If the admin chooses to make a change through it, the server asks for confirmation on each write; this plugin never requests writes.

## Rules

- Do not configure tenants yourself, and do not paste real tenant identifiers into briefs.
- Do not reimplement what an official plugin does. If no tool covers a need, record an open item.
- After each item is done, record what was configured and any deviation; a deviation that changes a decision needs an ADR.
