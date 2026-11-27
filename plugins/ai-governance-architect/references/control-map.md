# Control map: where each AI governance control lives

One table per objective. Each row names the Microsoft control, the admin surface and UI label where it is set, its release status and licensing as published on Microsoft Learn on 2026-11-27, and the source. Status and licensing change often: re-check the source with the Microsoft Learn MCP server before you put a row into a customer deliverable, and write the date you checked.

Microsoft positions **Microsoft Agent 365** as the control plane that observes, governs and secures agents, with **Microsoft Entra Agent ID** as the identity foundation. Agent 365 complements the controls in each product (Power Platform admin center, Purview, Defender, SharePoint); it does not replace them. Sources: [Agent registry convergence](https://learn.microsoft.com/entra/agent-id/agent-registry-convergence), [Copilot Studio security and governance](https://learn.microsoft.com/microsoft-copilot-studio/security-and-governance).

Licensing column key, from the [Agent 365 service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365):

- **Core**: included with a Microsoft cloud subscription.
- **A365**: premium capability that needs Microsoft Agent 365 (standalone, or included in Microsoft 365 E7).
- **Other**: named license in the row.

## 1. Inventory and lifecycle (observe, govern)

| Control | Surface and UI label | Status | Licensing | Source |
|---|---|---|---|---|
| Agent registry: one inventory of Microsoft, partner, org-published and user-shared agents | Microsoft 365 admin center > **Agents** > **All agents** > **Registry** | GA | Core | [Agent registry](https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview) |
| Registry sync for third-party platforms (for example Amazon Bedrock, Google Vertex AI) | Agent registry, connected platforms | Preview (registry sync page) | Core | [Connect existing agents](https://learn.microsoft.com/microsoft-agent-365/connect-existing-agents) |
| Foundry agents appear in the registry automatically | Agent registry | GA for prompt and hosted agents | Needs at least one Agent 365 license for activity data | [Agent 365 and Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/agent-365-integration) |
| Tools registry: plugins, skills, connectors and MCP servers in one place, and which tools Copilot and Microsoft agents may use tenant-wide | Microsoft 365 admin center > **Agents** > **Tools** | GA | Core | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |
| Admin actions: install, activate, block, delete (30 day recovery), assign owner, publish to store, reject submission | Agent registry, agent details pane | GA | Core | [Agent actions](https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions) |
| Agent and plugin access (Microsoft, your organization, external publishers) | **Agents** > **Settings** > **Agent and plugin access** | GA | Core | [Agent settings](https://learn.microsoft.com/microsoft-agent-365/admin/agent-settings) |
| Sharing (All users, No users, Specific users); applies only to Agent Builder agents | **Agents** > **Settings** > **Sharing** | GA | Core | [Agent settings](https://learn.microsoft.com/microsoft-agent-365/admin/agent-settings) |
| Agent management rules (reassign ownerless Agent Builder agents to manager, block ownerless agents without usage, apply a template, reject old publish requests) | **Agents** > **Settings** > **Agent management rules** | GA | A365 (conditions-based rules) | [Agent settings](https://learn.microsoft.com/microsoft-agent-365/admin/agent-settings) |
| Policy templates applied to agents at activation (Entra, SharePoint, Purview, Defender policies) | **Agents** > **Settings** > **Security templates** | GA | A365 | [Agent actions](https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions) |
| Agent Map (connections, usage, relationships) | Microsoft 365 admin center | GA | A365 | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |
| Graph API for registry and governance actions | Microsoft Graph | GA | A365 | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |
| Copilot Studio agents in Power Platform inventory, environment groups, sharing limits | Power Platform admin center | GA | Managed environments rules need premium licensing | [Copilot Studio governance](https://learn.microsoft.com/microsoft-copilot-studio/security-and-governance) |

Gotchas from Learn:

- The same Copilot Studio agent can appear twice (**Shared by creator** and **Published by your org**). That is by design; removing one entry does not remove the other.
- Blocking an Agent Builder or Copilot Studio agent affects every Microsoft 365 host; blocking a SharePoint or Foundry agent only affects Copilot Chat.
- Blocking or approving an agent does not revoke the permissions or credentials of the services it connects to. Govern tools under **Agents** > **Tools** and identities in Entra.
- Approving requests and assigning owners needs **AI Administrator** or **Global Administrator**. AI Administrators cannot configure Conditional Access or access packages.

## 2. Identity and access (secure)

| Control | Surface and UI label | Status | Licensing | Source |
|---|---|---|---|---|
| Agent identities, agent identity blueprints, sponsors and owners | Entra admin center > **Entra ID** > **Agents** | GA (Agent ID platform) | Core (Agent ID available to all Entra customers) | [What is Agent ID](https://learn.microsoft.com/entra/agent-id/what-is-microsoft-entra-agent-id), [What's new](https://learn.microsoft.com/entra/agent-id/whats-new-agent-id) |
| Agent's user account (agent with its own mailbox or licenses) | Entra | Frontier preview only | Frontier program | [Agent 365 identity](https://learn.microsoft.com/microsoft-agent-365/developer/identity) |
| Conditional Access targeting agent identities, blueprints, agent user accounts; custom security attributes to allow only approved agents | Entra > **Conditional Access** > **Policies** > **Users, agents or workload identities** > **Agents** | GA for the targeting; **Agent risk (Preview)** condition | A365 plus Entra ID P1 (P2 for risk based) | [Conditional Access for agents](https://learn.microsoft.com/entra/identity/conditional-access/agent-id), [Autonomous agents](https://learn.microsoft.com/entra/identity/conditional-access/policy-autonomous-agents) |
| ID Protection for agents (agent risk) | Entra ID Protection | Preview | A365, Entra ID P2 | [Policy for agent users](https://learn.microsoft.com/entra/identity/conditional-access/policy-agent-user) |
| Access packages, lifecycle workflows for sponsors, access reviews | Entra ID Governance | GA | A365 | [Agent ID governance](https://learn.microsoft.com/entra/id-governance/agent-id-governance-overview) |
| Overprivileged agent identity detection | Entra ID Governance | Preview | A365 | [Identity governance overview](https://learn.microsoft.com/entra/id-governance/identity-governance-overview) |
| Network controls for agents (Secure Web and AI Gateway) | Global Secure Access | GA for Copilot Studio agents via Agent 365 | A365 | [Copilot Studio governance](https://learn.microsoft.com/microsoft-copilot-studio/security-and-governance) |
| Device compliance for agents on endpoints (Windows 365 for Agents) | Intune with Conditional Access | GA per service description | A365 | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |

Gotchas from Learn:

- Credentials live on the blueprint, not the agent identity. Disable or scope a whole class of agents at the blueprint.
- Declaring permissions on a blueprint does not grant them: an admin must consent.
- Blueprints cannot hold Azure RBAC roles; assign those per agent identity.
- Sponsors can be users, dynamic membership groups or Microsoft 365 groups. Security groups and role-assignable groups are not supported as sponsors.
- Cloud-hosted agents have no device: a Conditional Access policy that requires device compliance blocks them with no remediation path.
- In on-behalf-of flows the user is the token subject, so policies target users and groups; target agent identities for app-only and agent-user flows.
- Always create agent Conditional Access policies in **Report-only** first.

## 3. Data security (secure, govern)

| Control | Surface and UI label | Status | Licensing | Source |
|---|---|---|---|---|
| DSPM (current) and DSPM for AI (classic): discover AI apps and agents, data risk assessments, one-click policies, activity explorer **AI activities** | Purview portal > **Solutions** > **DSPM for AI (classic)** or **Data Security Posture Management** | GA (classic and current versions both documented) | Microsoft 365 Copilot license for Copilot and agent insights; auditing on; A365 for agent AI observability | [DSPM for AI](https://learn.microsoft.com/purview/dspm-for-ai), [DSPM](https://learn.microsoft.com/purview/data-security-posture-management-learn-about) |
| Default weekly data risk assessment for the top 100 SharePoint sites by usage; custom assessments | DSPM for AI | Default GA; custom preview | As above | [DSPM for AI](https://learn.microsoft.com/purview/dspm-for-ai) |
| DLP location **Microsoft Copilot, Copilot Chat, and Copilot Cowork**: block labeled files and emails from processing | Purview > **Data Loss Prevention** > **Policies** | GA | Microsoft 365 E5/A5, Purview Suite, E5 Information Protection and Governance, Office 365 E5 | [DLP for Copilot](https://learn.microsoft.com/purview/dlp-microsoft365-copilot-location-learn-about), [Purview service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description) |
| Same location: block prompts with sensitive information types; block web search for those prompts | Same | Prompt blocking in preview and rolling out | Available to all Copilot and Copilot Chat users | Same |
| Same location: exclude external email from grounding | Same | Preview | Same | Same |
| Default policy **Default DLP policy - Protect sensitive M365 Copilot interactions** (starts in simulation) | Purview DLP | GA | As above | [Default policy](https://learn.microsoft.com/purview/dlp-microsoft365-copilot-location-default-policy) |
| Sensitivity labels honored by agents; label inheritance | Purview Information Protection | GA | A365 for agent label inheritance | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |
| Endpoint DLP and browser or network controls for third-party AI sites | Purview DLP, Edge policy, device onboarding | GA (network data security is pay-as-you-go) | E5 class plus Purview pay-as-you-go | [DSPM for AI considerations](https://learn.microsoft.com/purview/dspm-for-ai-considerations), [Billing models](https://learn.microsoft.com/purview/purview-billing-models) |
| Non-Microsoft 365 AI interactions (Entra-registered AI apps, ChatGPT Enterprise, Foundry) | Purview collection policies | ChatGPT Enterprise connector in preview | Purview pay-as-you-go (Azure subscription) | [Purview for AI](https://learn.microsoft.com/purview/ai-microsoft-purview) |
| Copilot Studio data policies: knowledge sources, connectors, HTTP, channels, authentication, triggers | Power Platform admin center data policies | GA, enforced for all tenants | Included | [Configure data policies for agents](https://learn.microsoft.com/microsoft-copilot-studio/admin-data-loss-prevention) |

## 4. Oversharing remediation before Copilot (govern)

| Control | Surface and UI label | Status | Licensing | Source |
|---|---|---|---|---|
| Data access governance reports (sharing links, EEEU, permission state, sensitivity labels) | SharePoint admin center | GA | SharePoint Advanced Management; SAM features included with Microsoft 365 Copilot | [SAM in Copilot licenses](https://learn.microsoft.com/sharepoint/sharepoint-advanced-management-features-copilot-license) |
| Site access review delegated to site owners | SharePoint admin center | GA | Same | Same |
| Restricted Content Discovery (site level; hides from org-wide search and Copilot; permissions unchanged) | SharePoint admin center > **Sites** > **Active sites** > site > **Settings** > **Restrict content discovery** | GA | Same | [Restricted Content Discovery](https://learn.microsoft.com/sharepoint/restricted-content-discovery) |
| Restricted Access Control (only members of a group can open a site) | SharePoint admin center > **Policies** > **Access control** | GA | SAM | [Get ready with SAM](https://learn.microsoft.com/microsoft-365/copilot/get-ready-copilot-sharepoint-advanced-management) |
| Restricted SharePoint Search (allow list of up to 100 sites) | SharePoint admin center | **Retiring: new enablement blocked from July 31, 2026** | Copilot | [Restricted SharePoint Search](https://learn.microsoft.com/sharepoint/restricted-sharepoint-search) |
| Agent access insights for SharePoint and OneDrive | SharePoint admin center | GA | SAM | [Agent actions](https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions) |

Restricted SharePoint Search is not a security boundary. Recommend Restricted Content Discovery plus permission remediation instead, and never design a new rollout on Restricted SharePoint Search.

## 5. Threat protection (secure)

| Control | Surface and UI label | Status | Licensing | Source |
|---|---|---|---|---|
| Agent discovery, posture, threat detection and real-time protection for Copilot Studio and Foundry agents | Defender portal > **Settings** > **Security for AI** | Moved to Agent 365 licensing on July 1, 2026 | A365 (no longer covered by Defender for Cloud Apps or Defender for Cloud licenses) | [Transition to Agent 365](https://learn.microsoft.com/defender-xdr/security-for-ai/transition-agent-security-to-agent-365) |
| Single **Security for AI Agents** toggle | Defender settings | GA since July 1, 2026 | A365 | Same |
| Real-time protection rules (block) | **Settings** > **Security for AI** > **Policies & rules** > **Real-time protection** | Rules set to Block before July 1, 2026 stopped enforcing and must be redefined | A365 | Same |
| Copilot Studio real-time protection through Defender for Cloud Apps | Defender for Cloud Apps | Unchanged | Existing Defender for Cloud Apps | Same |
| Advanced hunting: `AgentsInfo` replaces `AIAgentsInfo`; real-time protection events in `BehaviorInfo` | Defender advanced hunting | GA | A365 | Same |
| Defender for AI Services (Foundry Models such as Azure OpenAI): jailbreak, data leakage, credential theft alerts with Prompt Shields | Azure portal > **Defender for Cloud** > **Environment settings** > **Defender plans** > AI services | GA | Azure consumption; 30 day trial capped at 75 billion tokens | [AI threat protection](https://learn.microsoft.com/azure/defender-for-cloud/ai-threat-protection) |
| AI security posture (Defender CSPM) | Defender for Cloud | GA | Defender CSPM (paid) | [CSPM](https://learn.microsoft.com/azure/defender-for-cloud/concept-cloud-security-posture-management) |
| AI model scanning | Defender for Cloud | Preview | Included with Defender for AI Services during preview | [AI model security](https://learn.microsoft.com/azure/defender-for-cloud/ai-model-security) |

## 6. Observability, audit and records (observe, govern)

| Control | Surface and UI label | Status | Licensing | Source |
|---|---|---|---|---|
| Audit of agent activity; eDiscovery content search of agent interactions | Purview **Audit**, **eDiscovery** | GA | Core | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365), [Audit for Copilot](https://learn.microsoft.com/purview/audit-copilot) |
| Retention for AI interactions (location **Microsoft Copilot Experiences**; enterprise AI apps) | Purview **Data Lifecycle Management** > **Policies** > **Retention Policies** | GA | Data lifecycle for agent data needs A365 | [Copilot Studio in Purview](https://learn.microsoft.com/purview/ai-copilot-studio) |
| Insider Risk Management templates **Risky AI usage** and the agent template (Copilot Studio and Foundry agents; applied by default) | Purview **Insider Risk Management** | GA | E5 class; A365 for agents | [IRM templates](https://learn.microsoft.com/purview/insider-risk-management-policy-templates) |
| Communication compliance on prompts and responses; Compliance Manager AI regulation templates | Purview | GA | E5 class; A365 to extend to agents | [Copilot Studio in Purview](https://learn.microsoft.com/purview/ai-copilot-studio) |
| Agent 365 observability (OpenTelemetry) for custom agents; developers must instrument it | Agent 365 SDK | GA | A365 | [Observability](https://learn.microsoft.com/microsoft-agent-365/admin/monitor-agents) |
| Usage insights: basic and advanced for Microsoft agents (Core); third-party agents (A365) | Microsoft 365 admin center | GA | Core and A365 | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |
| Entra sign-in and audit logs separate blueprint, agent identity and agent user account | Entra | GA | Core | [Agent 365 identity](https://learn.microsoft.com/microsoft-agent-365/developer/identity) |
| Cost management: spending policies and alerts for Microsoft agents (Core), third-party AI spend (A365) | Agent 365 Cost Management | GA | Core and A365 | [Service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |
| Copilot Credit caps for Copilot Studio | Power Platform admin center (Copilot hub) | GA | Included | [Copilot Studio governance](https://learn.microsoft.com/microsoft-copilot-studio/security-and-governance) |

Customer Lockbox does not cover Copilot Studio security audit telemetry or Agent 365 governance and audit events ([Copilot Studio governance](https://learn.microsoft.com/microsoft-copilot-studio/security-and-governance)). Raise this with regulated customers.

## 7. Admin tooling for the governance team

| Tool | What it does | Notes | Source |
|---|---|---|---|
| Microsoft MCP Server for IT Admins (`https://mcp.svc.cloud.microsoft/admin`) | Natural language reads of Entra posture (Conditional Access, privileged roles, app risk, access governance, sign-in and audit logs) and Intune devices (read-only); directory writes with confirmation | Runs with the signed-in user's permissions; needs an app registration with `MCP.Server.Access` and admin consent. The `/enterprise` endpoint is deprecated. Microsoft 365 data (mail, files, Teams) is out of scope. Not in US Government or 21Vianet clouds. | [Overview](https://learn.microsoft.com/graph/mcp-server/overview), [Get started](https://learn.microsoft.com/graph/mcp-server/get-started) |
| Conditional Access Optimization Agent | Finds agent identities not covered by policy, suggests least privilege for agent identities (preview); new policies created report-only | Security Copilot SCU billing applies | [CA Optimization Agent](https://learn.microsoft.com/entra/security-copilot/conditional-access-agent-optimization) |
| SharePoint Admin Agent, AI insights on reports | Prioritizes oversharing risk | SAM | [Get ready with SAM](https://learn.microsoft.com/microsoft-365/copilot/get-ready-copilot-sharepoint-advanced-management) |
