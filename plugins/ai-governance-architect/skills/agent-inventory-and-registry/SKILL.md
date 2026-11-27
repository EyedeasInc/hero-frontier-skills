---
name: agent-inventory-and-registry
description: "Design the agent inventory and lifecycle on Microsoft Agent 365: the agent registry in the Microsoft 365 admin center (Microsoft, partner, org-published and shared agents), registry sync for third-party platforms, Foundry and Copilot Studio agents, the tools registry for plugins, skills, connectors and MCP servers, agent settings (agent and plugin access, sharing, user access), the request and approval flow, owners and sponsors, agent management rules for ownerless and unused agents, and retirement. Includes a script that finds governance gaps in an inventory export. WHEN: agent inventory, agent registry, how many agents do we have, ownerless agents, agent sprawl, shadow agents, approve agent requests, block an agent, third-party agents in the registry, registry sync, agent lifecycle, retire agents, tools registry, MCP server governance."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Agent inventory and registry

You cannot govern what you cannot see. This AI skill designs one inventory of every agent, who owns it, what it can reach, and how it moves from request to retirement. Ground every claim in `../../references/control-map.md` (section 1) and the Microsoft Learn pages it links; re-check status before you commit a design.

## Inputs

The assessment (B1 to B3), and if the customer can provide them: an **Export to Excel** of the agent registry (**Agents** > **All agents** > **Registry**), the Power Platform inventory, a list of Foundry projects, and any list of third-party agents. Never ask for real exports to be pasted into a shared file; summarize counts.

## Find the gaps first

Run the gap script over the export (saved as CSV). It reads the file only and changes nothing:

```bash
python3 scripts/inventory_gaps.py --example > sample.csv          # see the columns
python3 scripts/inventory_gaps.py registry.csv --stale-days 90 \
  --map owner="Owner" --map platform="Platform" --map last_activity="Last activity"
```

It flags ownerless agents still available, high risk agents not blocked, agent identities without sponsors, unapproved external publishers, external connections without approval, third-party or autonomous agents without an Entra agent identity, and stale agents. Column names vary by export; map them and say which mapping you used. If an export lacks a field, report the check as "not possible with this export", never as passed.

## Design

### 1. One registry, every platform

- The registry under **Agents** > **All agents** > **Registry** is Microsoft's unified inventory (core capability). Microsoft is converging Entra and admin center registry views into Agent 365, with Entra providing identity ([convergence](https://learn.microsoft.com/entra/agent-id/agent-registry-convergence)).
- Agents built with Foundry, Copilot Studio and Agent Builder integrate automatically. Foundry prompt and hosted agents sync to the registry; activity data needs an Agent 365 license and, for hosted agents, the Agent 365 SDK and observability permissions ([Foundry integration](https://learn.microsoft.com/azure/foundry/agents/concepts/agent-365-integration)).
- Third-party agents (Amazon Bedrock, Google Vertex AI and others) come in through registry sync (connected platforms) or the Agent 365 SDK ([connect existing agents](https://learn.microsoft.com/microsoft-agent-365/connect-existing-agents)). Third-party cloud agents formerly discovered through Defender for Cloud connectors now need registry sync.
- Explain the four publisher types (**Microsoft agents**, **External partner-built agents**, **Published by your org**, **Shared by creator**) and that one Copilot Studio agent can appear twice by design.

### 2. Who may install and share what

Set **Agents** > **Settings** deliberately and record each choice as a decision:

| Setting | Options | Recommendation pattern |
|---|---|---|
| **Agent and plugin access** | Microsoft, your organization, external publishers | Allow Microsoft and your organization; allow external publishers only after a review path exists |
| **Sharing** | All users, No users, Specific users | Specific users (a maker group) while governance matures; applies only to Agent Builder agents |
| **User access** | Users or groups who can use agents and plugins | Align with rollout waves |
| **Security templates** | Preset policies applied at activation | Use Microsoft's default template as the baseline (needs Agent 365) |
| **Tags** | Labels for agents | A small controlled set: data classification, business unit, zone |

### 3. Request to retirement

1. **Request**: creators submit agents for organization-wide publishing; requests appear under **All agents** > **Requests**. Only **AI Administrator** or **Global Administrator** can approve or reject.
2. **Review**: owner, sponsor, purpose, data sources, tools and permissions, responsible AI review (`responsible-ai-review`), identity (`agent-identity-and-access`), data controls (`data-security-for-ai`).
3. **Activate or publish**: activation can apply a policy template and auto-assign licenses for agent instances; scope to users or groups.
4. **Operate**: usage insights, Agents at risk, Agents with exceptions views.
5. **Ownership changes**: assign a new owner; management rules can reassign ownerless Agent Builder agents to the previous owner's manager.
6. **Retire**: block first, confirm with the owner, then delete (30 day recovery window). A management rule can block ownerless agents without usage.

Remind the customer that blocking or approving an agent does not revoke the connected services' permissions or credentials. Govern tools under **Agents** > **Tools** and identities in Entra.

### 4. Tools and MCP servers

The tools registry shows Microsoft, third-party and custom plugins, skills and MCP servers, and controls which tools Copilot and Microsoft platform agents may use tenant-wide (core capability). Design an allowlist: who requests a new MCP server, who reviews its permissions and data flows, and how it is removed.

### 5. Zones for makers

Tie the registry to the Power Platform zoned model: personal or team zone (sharing limited), departmental zone (owner and sponsor required, data policy restricted), enterprise zone (full review, ALM, observability). The environment and data policy depth lives in the `power-platform-architect` plugin (`environment-strategy`, `governance-dlp`); Microsoft's guidance is the [zoned governance strategy](https://learn.microsoft.com/microsoft-copilot-studio/guidance/sec-gov-phase2).

## Output

Add an **Inventory and lifecycle** section to the governance design:

1. Inventory baseline: counts by platform and publisher type, source and date.
2. Gap findings from the script, by severity, with owners.
3. Agent settings table with the decision and decider for each.
4. Request to retirement flow, with roles and service levels.
5. Tools allowlist process.
6. Open items for anything the export could not show.

Do not change settings or block agents yourself. This AI skill designs; an AI Administrator acts in the Microsoft 365 admin center.
