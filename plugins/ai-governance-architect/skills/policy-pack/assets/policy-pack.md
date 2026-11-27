# <Customer> AI governance policy pack (starter)

Status of every row: **Proposed** until the approver named in the decision log accepts it. Controls and licensing checked against Microsoft Learn on 2026-11-27; re-check before approval. A365 means a Microsoft Agent 365 premium capability.

| ID | Policy statement | Enforced or evidenced by (Microsoft control, UI label) | Mode to start | Licensing | Owner | Review |
|---|---|---|---|---|---|---|
| GOV-01 | Every agent in production has a named owner and a business sponsor. | Agent registry owner field; Entra Agent ID sponsor; **Agent management rules** for ownerless agents | Detect | Registry core; rules A365 | AI Administrator | Quarterly |
| GOV-02 | Agents are published to the organization only after review and approval. | **All agents** > **Requests** approval; **Security templates** at activation | Enforce | Core; templates A365 | AI Administrator | Quarterly |
| GOV-03 | Users install only agents and plugins from approved publisher types. | **Agents** > **Settings** > **Agent and plugin access** | Enforce | Core | AI Administrator | Semiannual |
| GOV-04 | Organization-wide sharing of maker agents is limited to trained makers. | **Agents** > **Settings** > **Sharing** (**Specific users**); Power Platform sharing limits | Enforce | Core | AI Administrator | Semiannual |
| GOV-05 | Agents unused for 90 days and without an owner are blocked, then retired. | Management rule **Block ownerless agents without usage**; registry delete with 30 day recovery | Detect, then Enforce | A365 | AI Administrator | Quarterly |
| GOV-06 | Tools (plugins, connectors, MCP servers) available to agents are approved. | **Agents** > **Tools**; Power Platform data policies and advanced connector policies | Enforce | Core; data policies included | AI Administrator, Power Platform admin | Quarterly |
| IAM-01 | Only approved agent identities may access organizational resources. | Conditional Access: include **All agent identities**, exclude approved by custom security attribute, **Block** | Report-only, then On | A365 plus Entra ID P1 | Identity admin | Quarterly |
| IAM-02 | Agents at medium or high risk are blocked. | Conditional Access with **Agent risk (Preview)** | Report-only, then On | A365 plus Entra ID P2 | Identity admin | Quarterly |
| IAM-03 | Agent access is time bound and reviewed. | Entra access packages for agents; access reviews | Enforce | A365 | Identity admin, sponsors | Per package expiry |
| DATA-01 | Copilot and agents never summarize content labeled Highly Confidential (or the customer's equivalent). | DLP location **Microsoft Copilot, Copilot Chat, and Copilot Cowork**, **Content contains** > **Sensitivity labels**, **Prevent Copilot and Cowork from processing content** | Simulation, then Enforce | E5 class | Compliance admin | Quarterly |
| DATA-02 | Prompts containing defined sensitive information types are not processed. | Same location, **Sensitive information types**, **Processing prompts** (preview) | Simulation, then Enforce | Available to Copilot users | Compliance admin | Quarterly |
| DATA-03 | High risk SharePoint sites are not discoverable by Copilot until their permissions are reviewed. | **Restrict content discovery**; site access reviews; data access governance reports | Enforce | SAM (included with Microsoft 365 Copilot) | SharePoint admin, site owners | Monthly during rollout |
| DATA-04 | Sensitive data is not pasted into unapproved third-party AI sites. | Endpoint DLP for generative AI sites; Edge Purview integration | Warn, then Enforce | E5 class; network data security pay-as-you-go | Compliance admin | Semiannual |
| DATA-05 | Agents ground only on approved knowledge sources. | Copilot Studio data policies for knowledge sources (SharePoint, public websites, documents) | Enforce | Included | Power Platform admin | Quarterly |
| SEC-01 | AI agent threats are detected and suspicious tool invocations can be blocked in real time. | Defender **Security for AI Agents** toggle; **Real-time protection** policies | Audit, then Block | A365 | Security admin | Quarterly |
| SEC-02 | AI model endpoints in Azure are protected against jailbreak and data leakage. | Defender for Cloud **Defender plans** AI services (Defender for AI Services) | Enforce | Azure metered | Security admin | Semiannual |
| REC-01 | AI interactions are retained for the period the records policy sets, and no longer. | Retention policy location **Microsoft Copilot Experiences** and enterprise AI apps | Enforce | Retention core; agent data lifecycle A365 | Records manager | Annual |
| REC-02 | AI activity is audited, and prompt content is visible only to approved reviewers. | Purview Audit; **Content Explorer Content Viewer** membership | Enforce | Core | Compliance admin, DPO | Semiannual |
| REC-03 | Risky AI usage by users and agents is detected and investigated. | Insider Risk Management **Risky AI usage** and agent templates | Detect | E5 class; agents A365 | Insider risk team | Quarterly |
| RAI-01 | New AI use cases complete a responsible AI impact assessment before production. | Impact assessment record (see `responsible-ai-review`); approval in the registry request | Enforce (process) | None | AI council | Per use case |
| RAI-02 | Users are told when they interact with AI and can report harmful or wrong output. | Agent descriptions and instructions; feedback settings (**Agent feedback sharing**) | Enforce (process) | Core | Agent owners | Per release |
| COST-01 | AI consumption has budgets, alerts and an owner per department. | Agent 365 Cost Management spending policies; Copilot Credit caps in the Power Platform admin center | Detect | Core for Microsoft agents | Finance, AI Administrator | Monthly |

## Change log from the starter pack

| ID | Change (kept, changed, dropped) | Reason | Decided by | Date |
|---|---|---|---|---|

## Licensing gaps

| Policy | Control needed | License missing | Alternative until licensed |
|---|---|---|---|
