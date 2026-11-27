# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so. No content from paid or enrollment-gated courses is used.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, probe, record each statement as decision, assumption, constraint or open item, never invent answers, flag load-bearing decisions. Adapted for AI governance in `governance-assessment`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Tony Redmond | Person |  | Practical testing of the DLP policy for Microsoft 365 Copilot: labels alone stop content use but not metadata discovery, the DLP rule closes that gap, blocked files are silent to users, one rule per label is simpler, and the site-level (Restricted Content Discovery) and file-level (DLP) controls complement each other. Used in `data-security-for-ai`. | ["Use Data Loss Prevention to Stop Microsoft 365 Copilot Chat from Processing Documents in Its Responses"](https://office365itpros.com/2025/03/20/dlp-policy-for-microsoft-365-copilot/), Office 365 for IT Pros, March 20, 2025 (updated July 2025) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Tony Redmond | Person |  | Restricted Content Discovery as a key pre-Copilot control next to DLP; the 2026 change that keeps recently used files from protected sites out of most-recently-used results; discoverability is not access, so verify coverage. Used in `data-security-for-ai`. | ["Restricted Content Discovery Gets a Makeover"](https://office365itpros.com/2026/08/05/restricted-content-discovery-2/), Office 365 for IT Pros, August 5, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Amy Babinchak | Person | MVP | Oversharing framed as a permissions problem that Copilot reveals; fix the broadest exposures first (everyone groups, anonymous links, ownerless sites, broken inheritance), temporarily keep high risk workspaces out of Copilot, review access on role changes, and make cleanup recurring. Used in `data-security-for-ai` and `rollout-readiness`. | ["Copilot Didn't Overshare Your Data. Your Permissions Did"](https://petri.com/copilot-didnt-overshare-your-data-your-permissions-did/), Petri, July 7, 2026 (updated September 15, 2026) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Structure of the policy pack, rollout gates and control map. Only facts Microsoft documents publicly are included, each linked to Learn. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins and tools (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `agent365` (microsoft/agent365-skills), `copilot-studio` (microsoft/skills-for-copilot-studio), `powercat-governance` (microsoft/power-cat-skills), all MIT licensed; the Microsoft Learn MCP server; and the Microsoft MCP Server for IT Admins (offered under the Microsoft APIs Terms of Use).

## Microsoft Learn (authoritative)

Agent 365 and the Microsoft 365 admin center
- Agent 365 overview and availability: https://learn.microsoft.com/microsoft-agent-365/overview
- Agent 365 service description (core and premium capabilities): https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365
- Agent management overview: https://learn.microsoft.com/microsoft-agent-365/admin/agent-365-overview
- Agent registry: https://learn.microsoft.com/microsoft-agent-365/admin/agent-registry-overview
- Agent settings: https://learn.microsoft.com/microsoft-agent-365/admin/agent-settings
- Governance and lifecycle actions: https://learn.microsoft.com/microsoft-agent-365/admin/agent-actions
- Observability: https://learn.microsoft.com/microsoft-agent-365/admin/monitor-agents
- Connect existing agents: https://learn.microsoft.com/microsoft-agent-365/connect-existing-agents
- Frontier program: https://learn.microsoft.com/microsoft-agent-365/frontier
- Agent 365 identity: https://learn.microsoft.com/microsoft-agent-365/developer/identity
- Foundry integration: https://learn.microsoft.com/azure/foundry/agents/concepts/agent-365-integration
- Plans and pricing: https://www.microsoft.com/microsoft-agent-365#plans-and-pricing

Microsoft Entra Agent ID
- What is Agent ID: https://learn.microsoft.com/entra/agent-id/what-is-microsoft-entra-agent-id
- What's new (general availability): https://learn.microsoft.com/entra/agent-id/whats-new-agent-id
- Agent identities: https://learn.microsoft.com/entra/agent-id/agent-identities
- Create a blueprint: https://learn.microsoft.com/entra/agent-id/create-blueprint
- Registry convergence: https://learn.microsoft.com/entra/agent-id/agent-registry-convergence
- Conditional Access for agents: https://learn.microsoft.com/entra/identity/conditional-access/agent-id
- Target agent identities: https://learn.microsoft.com/entra/identity/conditional-access/howto-target-agent-identities
- Secure autonomous agents: https://learn.microsoft.com/entra/identity/conditional-access/policy-autonomous-agents
- Secure agents that act as users: https://learn.microsoft.com/entra/identity/conditional-access/policy-agent-user
- Governing agent identities: https://learn.microsoft.com/entra/id-governance/agent-id-governance-overview
- Entra licensing: https://learn.microsoft.com/entra/fundamentals/licensing
- Zero Trust for AI: https://learn.microsoft.com/entra/fundamentals/zero-trust-ai
- Conditional Access Optimization Agent: https://learn.microsoft.com/entra/security-copilot/conditional-access-agent-optimization

Microsoft Purview and SharePoint
- Purview for generative AI apps: https://learn.microsoft.com/purview/ai-microsoft-purview
- DSPM for AI (classic): https://learn.microsoft.com/purview/dspm-for-ai
- DSPM for AI considerations: https://learn.microsoft.com/purview/dspm-for-ai-considerations
- DSPM (current): https://learn.microsoft.com/purview/data-security-posture-management-learn-about
- DLP for Microsoft 365 Copilot, Copilot Chat and Cowork: https://learn.microsoft.com/purview/dlp-microsoft365-copilot-location-learn-about
- Default Copilot DLP policy: https://learn.microsoft.com/purview/dlp-microsoft365-copilot-location-default-policy
- Purview for Microsoft 365 Copilot: https://learn.microsoft.com/purview/ai-m365-copilot
- Purview for Copilot Studio: https://learn.microsoft.com/purview/ai-copilot-studio
- Secure and govern Microsoft 365 Copilot agents (deployment model): https://learn.microsoft.com/purview/deploymentmodels/depmod-sc-agents-deployment
- Insider Risk Management templates: https://learn.microsoft.com/purview/insider-risk-management-policy-templates
- Purview billing models: https://learn.microsoft.com/purview/purview-billing-models
- Purview service description: https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description
- Get ready for Copilot with SharePoint Advanced Management: https://learn.microsoft.com/microsoft-365/copilot/get-ready-copilot-sharepoint-advanced-management
- Restricted Content Discovery: https://learn.microsoft.com/sharepoint/restricted-content-discovery
- Restricted SharePoint Search (retiring): https://learn.microsoft.com/sharepoint/restricted-sharepoint-search
- SAM features in Copilot licenses: https://learn.microsoft.com/sharepoint/sharepoint-advanced-management-features-copilot-license
- Copilot data protection and auditing architecture: https://learn.microsoft.com/copilot/plan/architecture-data-protection-auditing

Microsoft Defender
- Transition of agent security to Agent 365: https://learn.microsoft.com/defender-xdr/security-for-ai/transition-agent-security-to-agent-365
- AI threat protection: https://learn.microsoft.com/azure/defender-for-cloud/ai-threat-protection
- Enable threat protection for AI services: https://learn.microsoft.com/azure/defender-for-cloud/ai-onboarding
- AI model security (preview): https://learn.microsoft.com/azure/defender-for-cloud/ai-model-security
- Cloud Security Posture Management: https://learn.microsoft.com/azure/defender-for-cloud/concept-cloud-security-posture-management

Copilot Studio and Power Platform
- Security and governance: https://learn.microsoft.com/microsoft-copilot-studio/security-and-governance
- Data policies for agents: https://learn.microsoft.com/microsoft-copilot-studio/admin-data-loss-prevention
- Zoned governance strategy: https://learn.microsoft.com/microsoft-copilot-studio/guidance/sec-gov-phase2
- Capture governance requirements: https://learn.microsoft.com/microsoft-copilot-studio/guidance/sec-gov-phase1
- Responsible AI guidance for agents: https://learn.microsoft.com/microsoft-copilot-studio/guidance/responsible-ai
- "Where do I govern my Copilot Studio agents?" (Microsoft, Copilot Studio Blog, November 2026): https://techcommunity.microsoft.com/blog/copilot-studio-blog/where-do-i-govern-my-copilot-studio-agents/4572592

Admin tooling
- Microsoft MCP Server for IT Admins: https://learn.microsoft.com/graph/mcp-server/overview
- Get started: https://learn.microsoft.com/graph/mcp-server/get-started

Responsible AI
- Microsoft Responsible AI program and Standard: https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence
- Responsible AI for agent design: https://learn.microsoft.com/agents/design-guidelines/responsible-ai
- Cloud Adoption Framework, responsible AI policies: https://learn.microsoft.com/azure/cloud-adoption-framework/ai/responsible-ai-policies

Coverage checklists (public study guides)
- AB-100: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-100
- AB-650: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-650
- AB-900: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-900

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
