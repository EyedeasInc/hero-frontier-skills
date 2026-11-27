---
name: data-security-for-ai
description: "Design data security for Copilot, agents and other AI apps with Microsoft Purview and SharePoint: oversharing remediation before Copilot (data access governance reports, DSPM for AI data risk assessments, Restricted Content Discovery, Restricted Access Control, site access reviews; Restricted SharePoint Search is retiring), sensitivity labels and label inheritance, DLP for the Microsoft Copilot, Copilot Chat, and Copilot Cowork location (block labeled files and emails, sensitive prompts, web search, external email), endpoint and browser DLP for third-party AI sites, Purview for non-Microsoft AI apps (pay-as-you-go), Copilot Studio knowledge source data policies, and DSPM (current and classic). WHEN: oversharing, Copilot oversharing, DSPM for AI, data risk assessment, DLP for Copilot, block Copilot from labeled files, sensitive prompts, sensitivity labels and Copilot, restricted content discovery, restricted SharePoint search, ChatGPT data leakage, shadow AI data, knowledge sources for agents, protect grounding data."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Data security for AI

Copilot and agents run in the user's security context: they do not create new access, they expose the access people already have. The data work is mostly old work done properly (permissions, labels, retention), plus a few AI-specific controls. Facts and status: `../../references/control-map.md` sections 3 and 4.

## Inputs

Assessment C2 and C3, the label taxonomy, current DLP policies (export from the Purview portal), the latest data access governance reports and any DSPM for AI assessment. Licensing from B4: E5 class or not decides which DLP actions exist.

## Stage 1: discover

1. Confirm **Purview Audit** is on (it is on by default for new tenants).
2. In DSPM (current) or **DSPM for AI (classic)**, review the default weekly data risk assessment (top 100 SharePoint sites by usage) and the recommendations. Add custom assessments (preview) for sites the customer names as sensitive.
3. Run SharePoint data access governance reports: sharing links, "Everyone except external users", permission state, sensitivity labels (needs E5 or G5). Use AI insights or the SharePoint Admin Agent to prioritize.
4. Build the high risk site list: sites where signals overlap (sensitive content plus anyone links, public sites without owners, large audiences with broken inheritance).

## Stage 2: contain before rollout

| Need | Control | Note |
|---|---|---|
| Keep a site out of Copilot and org-wide search while permissions are reviewed | **Restrict content discovery** on the site (Restricted Content Discovery) | Permissions do not change; users with access can still open files. Propagation takes time on large sites. Included with Microsoft 365 Copilot through SAM. |
| Only a group may open a site at all | Restricted Access Control (**Policies** > **Access control**) | A real access boundary, unlike discovery controls |
| Owners must review access | Site access review from the reports | Delegates the work to site owners |
| A tenant allow list of sites for Copilot | Restricted SharePoint Search | **Retiring: new enablement blocked from July 31, 2026.** Not a security boundary. Do not design new rollouts on it; migrate existing users to Restricted Content Discovery and remediation. |

Practitioner note (paraphrased from Tony Redmond, Office 365 for IT Pros, August 2026): Restricted Content Discovery is a key pre-Copilot control alongside DLP, and a 2026 update stopped recently used files from protected sites resurfacing through most-recently-used lists; it still controls discoverability, not access, so verify coverage of the most sensitive sites rather than relying on it alone.

## Stage 3: protect

1. **Labels.** Agree the taxonomy and auto-labeling scope. Copilot conversations and generated content inherit the most restrictive label used; for encrypted labels users need EXTRACT as well as VIEW for AI apps to return the content.
2. **DLP location Microsoft Copilot, Copilot Chat, and Copilot Cowork** ([DLP for Copilot](https://learn.microsoft.com/purview/dlp-microsoft365-copilot-location-learn-about)):
   - **Content contains** > **Sensitivity labels** with **Prevent Copilot and Cowork from processing content**: content is not summarized, but the item can still appear in citations. Needs E5 class licensing. In Word, Excel and PowerPoint it is evaluated at file open.
   - **Content contains** > **Sensitive information types** with **Processing prompts**: blocks the response. Preview and rolling out; available to all Copilot users.
   - Same condition with **Performing Web Searches**: keeps sensitive prompts out of web grounding.
   - **Email is received from** > **External users**: excludes external mail from grounding (preview), which also reduces prompt injection exposure.
   - Labels and sensitive information types cannot share one rule; use separate rules in one policy.
   - Start with the **Default DLP policy - Protect sensitive M365 Copilot interactions**, which runs in simulation; turn on incident reports to the security team, then enforce.
3. **Third-party AI sites.** Onboard devices and use endpoint DLP to warn or block pasting sensitive data into generative AI sites; Edge configuration activates the Purview integration. Network data security is pay-as-you-go.
4. **Enterprise AI apps outside Microsoft 365** (Entra-registered AI apps, Foundry, ChatGPT Enterprise, Claude Enterprise): collection policies and pay-as-you-go billing on an Azure subscription. Say which connectors are preview.
5. **Agents built in Copilot Studio.** Power Platform data policies govern knowledge sources (SharePoint, public websites, documents), connectors, HTTP, channels, authentication and triggers; enforcement applies to all tenants and exemptions are no longer supported ([data policies for agents](https://learn.microsoft.com/microsoft-copilot-studio/admin-data-loss-prevention)). Block public website knowledge in the default environment unless approved. Depth: `power-platform-architect` `governance-dlp`.
6. **Agent 365 premium data controls**: agents inherit and honor labels; DLP blocks agents from accessing and sharing sensitive content; data lifecycle for agent data (Agent 365 license).

Practitioner notes (paraphrased): Tony Redmond's testing of the Copilot DLP policy (Office 365 for IT Pros, 2025) found that labels alone stop Copilot using content but not finding the file through metadata, which is the gap the DLP rule closes, and that blocked files are silent to the user. Amy Babinchak (MVP, Petri, 2026) frames oversharing as a permissions problem Copilot only reveals, and recommends fixing the broadest exposures first (everyone groups, anonymous links, ownerless sites, broken inheritance) and treating cleanup as recurring work. Where these notes and Learn differ, follow Learn.

## Stage 4: govern

Retention, eDiscovery and insider risk for AI interactions are in `observability-and-audit`.

## Output

A **Data security for AI** section with: discovery results summary (counts, not file names), the high risk site list owner and dates, containment decisions per site group, label and DLP rule table (name, location, condition, action, mode, licensing), third-party AI controls, Copilot Studio knowledge source policy per environment group, and open items. Note any decision to roll out before remediation as an Architect's note with the risk.

Do not create or change policies yourself. A compliance administrator applies them in the Purview portal and the SharePoint admin center.
