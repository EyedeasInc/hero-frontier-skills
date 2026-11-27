---
name: validate-architecture
description: "Check a proposed Microsoft solution against governance, security, compliance, platform limits, licensing, data residency, operations and responsible AI before it reaches the board. Uses the Azure and Power Platform Well-Architected pillars, Cloud Adoption Framework agent governance (Agent 365, Entra Agent ID, Purview, Defender), product lifecycle status, and the customer's own constraints, and returns blockers, majors and minors with the Microsoft Learn source for each. WHEN: validate the architecture, review this design, architecture review, is this design sound, risk review, security review of the solution, governance check, check against Well-Architected, red team the recommendation, before the board sees it."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Validate the architecture

A recommendation that fails in security review or blows its budget after approval costs more credibility than one that took an extra week. This skill checks the recommended option (and, briefly, the alternatives) before `executive-brief`.

For a reviewer who did not write the design, spawn the `independent-reviewer` agent with the assessment, estate map, options and estimate. Then reconcile its findings with yours.

## Inputs

The assessment (constraints in Track D, criteria in Track E), the estate map, the solution options and the licensing estimate. If any is missing, review what exists and list the rest as a gap.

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

Frameworks to cite: [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/), [Power Platform Well-Architected](https://learn.microsoft.com/power-platform/well-architected/), [Azure landing zones](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/), [Dynamics 365 implementation guide](https://learn.microsoft.com/dynamics365/guidance/implementation-guide/overview).

## Output

Add a **Validation** section to the assessment or write `<customer>-validation.md`:

1. Verdict: ready for the board, ready with conditions, or not ready.
2. Findings table: severity (Blocker, Major, Minor), area, finding, business impact, fix, source.
3. Conditions the sponsor must accept if the verdict is "with conditions".
4. Questions only the customer can answer, as open items with owners.

Do not change the recommendation silently. If a blocker changes the answer, go back to `select-solution` and record why.
