---
name: agent-identity-and-access
description: "Design identity and access for AI agents with Microsoft Entra Agent ID: agent identities, agent identity blueprints, agent user accounts (Frontier preview), sponsors and owners, permissions and consent, Conditional Access for agents (block all except approved agents with custom security attributes, agent risk, report-only first), ID Protection for agents, access packages, lifecycle workflows and access reviews, network controls, and least privilege. Uses the Microsoft MCP Server for IT Admins for read-only posture checks when available. WHEN: agent identity, Entra Agent ID, conditional access for agents, block unapproved agents, agent sponsor, agent permissions, least privilege agents, access reviews for agents, autonomous agent security, agent user account, blueprint, risky agents."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Agent identity and access

Agents are a new kind of identity. Treat them like workforce identities with less judgment: every agent has an accountable human, the minimum access it needs, and policies that can switch off a whole class of agents at once. Facts and status: `../../references/control-map.md` section 2. Re-check preview flags before you commit a design.

## Inputs

Assessment C1 (identity model), B1 (autonomous agents), B4 (Entra ID P1 or P2, Agent 365), and the list of resources agents must reach. If the Microsoft MCP Server for IT Admins is connected and the user allows it, read the current Conditional Access policies, privileged role assignments and ownerless applications instead of asking. Read only; record what you found with the date, no identifiers.

## The identity model (explain it before designing)

| Object | What it is | Design consequence |
|---|---|---|
| Agent identity blueprint | Template for a kind of agent. Holds credentials, inheritable permissions, publisher. One blueprint, many agent identities. | Apply Conditional Access, revoke a permission or disable every agent of a kind in one operation. |
| Agent identity | The account an agent instance runs as. Own object ID, display name, sponsor, permissions. Single tenant. | Assign agent-specific permissions here; Azure RBAC roles only here (blueprints cannot hold them). |
| Agent's user account | Optional second account with a mailbox or licenses. Frontier preview only. | Do not plan production on it without a recorded acceptance of preview terms. |

Sources: [Agent 365 identity](https://learn.microsoft.com/microsoft-agent-365/developer/identity), [agent identities](https://learn.microsoft.com/entra/agent-id/agent-identities).

Access patterns decide who the token is for:

- **Delegated (on behalf of a user)**: the user is the token subject and the agent is the actor. Conditional Access targets users and groups; the agent can never see more than the user.
- **App-only (autonomous)**: the agent identity is the subject. Target agent identities and blueprints.
- **Agent user**: the agent's user account is the subject; device and platform conditions can apply when it runs on an endpoint.

## Design steps

1. **Sponsors and owners.** Every agent identity and blueprint needs at least one sponsor (business accountability). Owners handle technical operations. Sponsors can be users, dynamic membership groups or Microsoft 365 groups; security groups and role-assignable groups are not supported. Use lifecycle workflows so sponsorship moves to a manager when a sponsor leaves ([sponsor tasks](https://learn.microsoft.com/entra/id-governance/agent-sponsor-tasks)).
2. **Permissions.** Declare shared baseline permissions on the blueprint, agent-specific ones on the agent identity. Declaring does not grant: an admin consents. Prefer the narrowest Graph scopes; the Conditional Access Optimization Agent can suggest least privilege for agent identities (preview, Security Copilot billing).
3. **Allow only approved agents.** Microsoft's pattern: a Conditional Access policy that includes **All agent identities**, excludes agents whose custom security attribute (for example `AgentApprovalStatus`) contains an approved value, targets **All resources**, and grants **Block**. Tag resources with a second attribute set so only agents approved for a department reach that department's resources ([autonomous agents](https://learn.microsoft.com/entra/identity/conditional-access/policy-autonomous-agents)). Tie the attribute to the approval step in `agent-inventory-and-registry`.
4. **Risk.** Block agent user accounts and agent identities at medium or high **Agent risk (Preview)** ([agent users](https://learn.microsoft.com/entra/identity/conditional-access/policy-agent-user)). Needs ID Protection (Entra ID P2). Say it is preview.
5. **Delegated agents.** Extend user policies (MFA, authentication strength, risky sign-in) to the users who authorize agents; for example require MFA before a user lets an agent read their mail.
6. **Devices.** Only agents on endpoints (for example Windows 365 for Agents) can satisfy device compliance. Never require device compliance for cloud-hosted agents such as Copilot Studio agents: it blocks them with no remediation path ([targeting agents](https://learn.microsoft.com/entra/identity/conditional-access/howto-target-agent-identities)).
7. **Access governance.** Time-bound access packages for agents with sponsor approval and expiry; access reviews on agent identities; detection of overprivileged agent identities (preview) ([Agent ID governance](https://learn.microsoft.com/entra/id-governance/agent-id-governance-overview)).
8. **Network.** Secure Web and AI Gateway network controls for Copilot Studio agents through Agent 365 for egress visibility and blocking.
9. **Rollout.** Every new agent policy starts in **Report-only**, then moves to **On** after you review the impact. Write the review date into the plan.

## Licensing to state

Agent ID itself is available to all Entra customers. Conditional Access and ID Protection for agents, access packages and lifecycle workflows for agents need Agent 365 (per user) plus Entra ID P1 (P2 for risk based policies). Use `estimate-licensing` for figures; never quote from memory.

## Output

An **Identity and access** section with:

1. Identity model per agent class (delegated, autonomous, agent user) with the reason.
2. Sponsor and owner rules, and the leaver process.
3. Conditional Access policy table: name, assignments (UI labels verbatim), target resources, conditions, grant, state (Report-only first), owner.
4. Custom security attribute sets and who may assign them.
5. Access package and access review cadence.
6. Preview features relied on, each with an accepted-by name or an open item.

This AI skill designs. A Conditional Access Administrator creates the policies in the Microsoft Entra admin center; the AI Administrator role cannot.
