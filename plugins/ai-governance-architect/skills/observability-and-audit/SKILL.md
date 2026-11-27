---
name: observability-and-audit
description: "Design how AI apps, Copilot and agents are observed, audited and kept as records: Agent 365 observability (OpenTelemetry instrumentation for custom agents), usage insights for Microsoft and third-party agents, Agent Map, Purview Audit for Copilot and AI activities, activity explorer AI activities, eDiscovery of AI interactions, retention policies for Microsoft Copilot Experiences and enterprise AI apps, Insider Risk Management (Risky AI usage, agent template), communication compliance, Compliance Manager AI regulation templates, Entra sign-in and audit logs for agents, cost management and Copilot Credit caps, Customer Lockbox gaps, and AB-100 audit trails for models and data. WHEN: monitor agents, agent observability, audit Copilot, audit logs for AI, eDiscovery Copilot, retain AI interactions, insider risk AI, who can see prompts, agent telemetry, agent usage report, AI cost control, legal hold Copilot, compliance evidence for agents."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Observability and audit

Three different questions need three different answers: is the agent working (operations), what did it do (audit and evidence), and how long must we keep it (records). Facts and status: `../../references/control-map.md` section 6.

## Inputs

Assessment D2 and D3, records and legal hold obligations (A2), the inventory, and which custom agents the customer builds.

## Design steps

### 1. Operations: is it working and is it worth it

- **Microsoft 365 admin center usage insights**: basic and advanced insights for Microsoft (1P) agents are core; insights for third-party (3P) agents and the Agent Map need Agent 365.
- **Agent 365 observability for custom agents**: developers must instrument it (OpenTelemetry, Agent 365 exporter, invoke, inference and tool scopes). Microsoft's `agent365` plugin skill `instrument-observability` does this; hand off through `build-handoff`. Foundry hosted agents need explicit telemetry configuration and Entra permissions for the observability service.
- **Copilot Studio**: Copilot hub in the Power Platform admin center for usage and Copilot Credit caps; Application Insights is governed by data policy.
- **Cost**: Agent 365 Cost Management spending policies, alerts and chargeback for Microsoft agents (core); third-party AI spend tracking needs Agent 365. Some Business Analytics features are Frontier public preview: say so.

### 2. Audit and evidence: what did it do

- **Purview Audit** captures Copilot and AI prompts and responses with the service, the files referenced and their labels ([audit for Copilot](https://learn.microsoft.com/purview/audit-copilot)). Audit of agent activities and eDiscovery content search of agent interactions are core Agent 365 capabilities.
- **Activity explorer** (**AI activities** tab in DSPM and DSPM for AI) shows prompts and responses only to members of **Content Explorer Content Viewer**. Decide who that is: it is a privacy decision, record it with the DPO.
- **Entra sign-in and audit logs** distinguish the blueprint, the agent identity and the agent user account, so a reviewer can see the credential source, acting identity and token subject.
- **Defender advanced hunting** over Agent 365 observability logs for investigations (`threat-protection`).
- **Microsoft MCP Server for IT Admins** can answer investigation questions about sign-in, audit and provisioning logs in natural language with the analyst's own permissions; reads only for this purpose.
- **Gap**: Customer Lockbox does not cover Copilot Studio security audit telemetry or Agent 365 governance and audit events. Record it as a constraint for regulated customers.

### 3. Records: how long, and who can find it

- **Retention**: Purview **Data Lifecycle Management** > **Retention Policies** with the **Microsoft Copilot Experiences** location for Copilot, Copilot Studio, Fabric and Security Copilot interactions; enterprise AI apps have their own location. Auto-apply retention labels to cloud attachments and links shared in Copilot to keep the exact file version referenced. Data lifecycle for agent-generated data needs Agent 365.
- **eDiscovery**: prompts and responses are stored in the user's mailbox; search with the Copilot activity type, or the `ItemClass` value `IPM.SkypeTeams.Message.Copilot.Studio.*` for Copilot Studio. Non-Microsoft 365 AI data in cases uses pay-as-you-go storage.
- **Insider Risk Management**: the **Risky AI usage** template (needs the browser extensions) and the agent template for Copilot Studio and Foundry agents, which is applied by default; signals feed Adaptive Protection and Defender XDR.
- **Communication compliance** on AI prompts and responses; **Compliance Manager** regulatory templates for AI (Agent 365 extends Compliance Manager to agents).

### 4. Audit trails for models and data (AB-100 coverage)

For custom models and agents (Foundry, Copilot Studio): source control and ALM for prompts, instructions, knowledge and tools; change history of model deployments; evaluation results kept with each release; access controls on grounding data and model tuning data. Map each to an owner and a system of record; if the customer has none, record an open item.

## Output

An **Observability and audit** table per question (operations, evidence, records): signal, tool and UI label, who can see it, retention period, license, owner. Plus the privacy decision on prompt visibility, the retention decision with its legal basis, and the instrumentation requirement for custom agents as a release gate.

This AI skill designs. Compliance and security administrators configure Purview, Defender and Entra.
