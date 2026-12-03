---
name: validate-architecture
description: "Check a proposed Microsoft solution against governance, security, compliance, platform limits, licensing, data residency, operations and responsible AI before it reaches the board. Uses the Azure and Power Platform Well-Architected pillars, Cloud Adoption Framework agent governance (Agent 365, Entra Agent ID, Purview, Defender), product lifecycle status, and the customer's own constraints, and returns blockers, majors and minors with the Microsoft Learn source for each. WHEN: validate the architecture, review this design, architecture review, is this design sound, risk review, security review of the solution, governance check, check against Well-Architected, red team the recommendation, before the board sees it, responsible AI review, Responsible AI Standard, agent governance, agent security, prompt injection, data residency for AI, audit trail for agents and models."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Validate the architecture

A recommendation that fails in security review or blows its budget after approval costs more credibility than one that took an extra week. This skill checks the recommended option (and, briefly, the alternatives) before `executive-brief`.

For a reviewer who did not write the design, spawn the `independent-reviewer` agent with the assessment, current state map, options and estimate. Then reconcile its findings with yours.

## Inputs

The assessment (constraints in Track D, criteria in Track E), the current state map, the solution options and the licensing estimate. If any is missing, review what exists and list the rest as a gap.

## Checks

Work through each area. For every finding, record the severity, what is wrong, why it matters to the business, the fix, and the Microsoft Learn URL. If you cannot verify a point, say "requires verification", do not assert it.

### 1. Fit to outcomes and constraints
- Every product in the option serves a capability tied to an outcome in Track A.
- Every hard constraint (budget, residency, regulation, deadline, skills) is met or explicitly traded off with the sponsor's agreement.

### 2. Lifecycle and roadmap risk
- Each product is generally available, or the preview dependency is named with a fallback.
- No dependency on announced end-of-sale or deprecated offerings (for example Power Apps per app for new customers, Dataverse for Teams, unmanaged developer environments, the CoE Starter Kit as a supported tool).

### 3. Identity, security and data protection
- One identity plane in Microsoft Entra ID; external users handled through a supported pattern.
- Microsoft 365 content is ready for Copilot: permissions reviewed, oversharing addressed, sensitivity labels and Purview policies planned.
- Data loss prevention covers both Microsoft 365 and Power Platform connectors.
- Secrets in Azure Key Vault, not in flows or code.

### 4. AI and agents
- Agents are prebuilt where possible; each custom agent has an owner, an identity, a registry entry and a retirement plan. Microsoft positions Agent 365, Entra Agent ID, Defender and Purview for these risks ([AI agent adoption strategy](https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/technology-solutions-plan-strategy)).
- Higher-risk actions need human approval. AI output that affects customers is validated.
- Model and data processing locations match residency requirements; cross-region and external model settings are decided deliberately.
- Credit consumption is estimated and capped where needed (monthly limits, pay-as-you-go overflow).

### 5. Platform limits and scale
- Power Platform request entitlements and service protection limits, Power Automate action limits, connector throttling, Dataverse capacity.
- Fabric capacity size against expected load; Power BI viewer licensing at the chosen SKU.
- Dynamics 365 and Business Central API and MCP tool limits where agents call them heavily.

### 6. Integration and data
- One system of record per domain; integration pattern chosen deliberately (Dataverse and Power Platform first for Dynamics 365, data entities and dual-write or virtual tables for finance and operations, Azure integration services for IT-owned high-volume flows).
- Analytics without uncontrolled copies (Link to Fabric, shortcuts).

### 7. Operations and ALM
- Environments, ALM and release gates exist for every build layer (Power Platform pipelines or DevOps, Azure landing zone for Azure workloads).
- Someone runs it after go-live: support model, monitoring, admin capacity.

### 8. Licensing and cost
- The estimate is complete or the missing quotes are named.
- No multiplexing pattern used to reduce licenses.
- Managed environment licensing counted.

### 9. Responsible AI and agent governance pass
Run this pass for every option that includes AI features or agents, sized to each agent's risk tier (Tier 1 low, Tier 2 medium, Tier 3 high, as in `ai-coe-operating-model` and [Govern agents by risk](https://learn.microsoft.com/agents/center-of-excellence/govern-agents-risk)). It checks that the design can pass review; the review itself belongs to the customer's governance specialist (the security, risk and compliance lead and the responsible AI lead, or the customer's responsible AI council). Hand depth to `ai-governance-architect` (it runs the governance assessment, policy pack and responsible AI review with them), with the findings below as the starting list; the customer's roles still sign off.

- **Responsible AI Standard and impact assessment.** The design maps to Microsoft's six principles (fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability). Each Tier 2 or Tier 3 agent has a Responsible AI Impact Assessment (decision scope, affected people, risks, mitigations) completed before build, not after the capability is "proven" ([Microsoft Responsible AI Standard](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence); [Apply responsible AI](https://learn.microsoft.com/agents/center-of-excellence/responsible-ai); [Define value before you build](https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-business-value-define-value)). Customer facing agents disclose that they are AI. Custom engine agents carry their own responsible AI obligations; declarative agents inherit Microsoft 365's ([Compare declarative and custom engine agents](https://learn.microsoft.com/plugins/agents-overview)).
- **Policies and regulation.** The customer has responsible AI policies aligned to a framework (Microsoft's principles or the NIST AI Risk Management Framework) and reviews them against the regulations that apply, such as the EU AI Act and ISO/IEC 42001 ([CAF: responsible AI policies](https://learn.microsoft.com/azure/cloud-adoption-framework/ai/responsible-ai-policies)). Industry obligations come from the industry lens in the hero-frontier-skills repository ([knowledge/industries](https://github.com/EyedeasInc/hero-frontier-skills/tree/main/knowledge/industries)).
- **Security for agents.** Every agent has its own identity (Microsoft Entra Agent ID), least-privilege access to data and tools, a registry entry and an owner; Agent 365 is the control plane; Defender and Agent 365 discover shadow agents ([Secure agents](https://learn.microsoft.com/agents/center-of-excellence/secure-agents)). Multi-agent chains never widen the calling user's access. Copilot Studio mission-critical agents consider virtual networks, IP firewall, continuous access evaluation and sharing limits ([Secure your Copilot Studio projects](https://learn.microsoft.com/microsoft-copilot-studio/guidance/sec-gov-phase3)).
- **Model and prompt security.** Prompt manipulation and indirect prompt injection are in the threat model, with content safety, grounding only on approved sources, and red teaming for Tier 3 agents (Microsoft's own lifecycle uses impact assessment, threat modeling and AI red teaming) ([Microsoft AI assurance](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence)). Access to grounding data and to model tuning or fine-tuning data is restricted and reviewed.
- **Human oversight.** Actions that are hard to reverse or that affect people, money or compliance require human approval; escalation paths are visible to users.
- **Data residency and movement.** Where data is stored and where AI processing happens is decided per platform: Copilot Studio and Power Platform **Move data across regions** (data that moved while it was on cannot be recalled), model availability by region, Fabric cross-geography processing for Copilot integrations, Azure region choice for Foundry and Foundry IQ ([Move data across regions for Copilots and generative AI features](https://learn.microsoft.com/power-platform/admin/geographical-availability-copilot); [Geographic data residency in Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/geo-data-residency)). Government and sovereign cloud availability is checked where required.
- **Audit trails.** Agent actions are audited in Microsoft Purview; changes to agents, prompts, knowledge, models and grounding data are versioned through ALM with who changed what and who approved it; evaluation results are kept per release ([Monitor, measure, and report value](https://learn.microsoft.com/agents/center-of-excellence/measure-report-value)).
- **Evaluation and monitoring.** Agents are evaluated before every release and on a schedule (Copilot Studio agent evaluation, Foundry agent evaluators), with alerts on accuracy, groundedness and safety thresholds. Evaluation does not replace responsible AI review.
- **Operating model.** A named owner, a CoE or equivalent with release gates, and a decommission criterion per agent. If none exists, recommend `ai-coe-operating-model`.

Any Tier 3 agent without an impact assessment, an identity, human approval for consequential actions or an audit trail is a **Blocker**.

Frameworks to cite: [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/), [Power Platform Well-Architected](https://learn.microsoft.com/power-platform/well-architected/), [Azure landing zones](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/), [Dynamics 365 implementation guide](https://learn.microsoft.com/dynamics365/guidance/implementation-guide/overview).

## Output

Add a **Validation** section to the assessment or write `<customer>-validation.md`:

1. Verdict: ready for the board, ready with conditions, or not ready.
2. Findings table: severity (Blocker, Major, Minor), area, finding, business impact, fix, source.
3. Conditions the sponsor must accept if the verdict is "with conditions".
4. Questions only the customer can answer, as open items with owners.

Do not change the recommendation silently. If a blocker changes the answer, go back to `select-solution` and record why.
