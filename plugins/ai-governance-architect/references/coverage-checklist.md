# Coverage checklist

The public Microsoft Learn study guides below are used only as a checklist that the plugin covers the governance, security and responsible AI ground an architect is expected to know. No exam content is reproduced; objectives are paraphrased and mapped to the AI skills that handle them. Checked 2026-11-27.

## AB-100: Agentic AI Business Solutions Architect

Source: [AB-100 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-100), skills measured as of November 16, 2026, area "Design responsible AI, security, governance, risk management, and compliance", plus related monitoring objectives.

| Objective (paraphrased) | Covered by |
|---|---|
| Design security for agents | `agent-identity-and-access`, `threat-protection` |
| Design governance for agents | `agent-inventory-and-registry`, `policy-pack`, `governance-assessment` |
| Design model security | `threat-protection` (Defender for AI Services, AI model scanning, posture) |
| Analyze vulnerabilities and mitigations, including prompt manipulation | `threat-protection`, `responsible-ai-review`, `risk-analyst` agent |
| Review a solution for adherence to responsible AI principles | `responsible-ai-review` |
| Validate data residency and data movement compliance | `responsible-ai-review`, `governance-assessment` (A2) |
| Design access controls on grounding data and model tuning | `data-security-for-ai`, `agent-identity-and-access` |
| Design audit trails for changes to models and data | `observability-and-audit` (section 4) |
| Recommend process and tools for monitoring agents; interpret telemetry | `observability-and-audit` |
| Include elements of an AI Center of Excellence | `governance-assessment` (A1), `policy-pack` |

## AB-650: Administering Microsoft 365 and AI Services

Source: [AB-650 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-650). The objective group "Secure and govern agents by using Agent 365" is used as the scope statement for observing, governing and securing AI apps, Copilot and agents.

| Objective (paraphrased) | Covered by |
|---|---|
| Secure agent access with access packages and Conditional Access | `agent-identity-and-access` |
| Manage agent owners | `agent-inventory-and-registry` |
| Configure agent settings (allowed types, sharing, templates, user access) | `agent-inventory-and-registry`, `policy-pack` |
| Discover and manage Microsoft and third-party agents in the registry | `agent-inventory-and-registry` |
| Review requests and publish or reject agents | `agent-inventory-and-registry` |
| Install, block or control access to agents, including custom agents | `agent-inventory-and-registry` |
| Manage tools in Agent 365 | `agent-inventory-and-registry` (tools allowlist) |
| Monitor agent activity with Agent 365 | `observability-and-audit` |
| Protect sensitive data with Agent 365 | `data-security-for-ai` |
| Evaluate compliance gaps with Agent 365 | `observability-and-audit` (Compliance Manager), `governance-auditor` agent |
| Manage and monitor AI costs and usage | `observability-and-audit`, `estimate-licensing` |

## AB-900: Microsoft 365 Copilot and Agent Administration Fundamentals

Source: [AB-900 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-900).

| Objective (paraphrased) | Covered by |
|---|---|
| Purview capabilities for Copilot (Information Protection, DLP, Insider Risk, Communication Compliance, DSPM for AI, Data Lifecycle) | `data-security-for-ai`, `observability-and-audit` |
| How Copilot accesses data and uses permissions | `data-security-for-ai` |
| Identify and monitor oversharing; data access governance reports; SharePoint Advanced Management | `data-security-for-ai`, `rollout-readiness` |
| Responsible AI principles | `responsible-ai-review` |
