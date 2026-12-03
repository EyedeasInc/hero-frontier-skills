---
name: ai-coe-operating-model
description: "Design an AI Center of Excellence (AI CoE) and its operating model, grounded in the Cloud Adoption Framework AI adoption guidance and Microsoft's published agentic Center of Excellence material: executive sponsorship, placement (extend a Cloud CoE or Power Platform CoE before building a new team), centralized, hybrid or federated structure, named roles with a RACI and decision rights, structured intake and prioritization of AI use cases, risk-tiered guardrails and release gates, funding model, metrics across adoption, value, governance coverage and quality, the operating rhythm and the community of practice. Writes a charter that never invents names, budgets or targets. WHEN: AI Center of Excellence, AI CoE, agent CoE, AI governance board, operating model for AI, who owns our agents, intake process for AI ideas, prioritize AI use cases, AI guardrails, fund AI program, AI metrics, champions network, community of practice, scale agents safely."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# AI Center of Excellence operating model

Microsoft frames the AI CoE as an internal team of experts that prevents fragmented or ungoverned AI adoption and drives valuable outcomes ([CAF: Establish an AI Center of Excellence](https://learn.microsoft.com/azure/cloud-adoption-framework/ai/center-of-excellence)). For agents, Microsoft adds four functions: **govern, enable, optimize, scale**, and warns against three failure modes: the gatekeeper, the ghost and the perfectionist ([Build an agentic Center of Excellence](https://learn.microsoft.com/agents/center-of-excellence/)). This AI skill turns that guidance into a charter for one customer. It decides structure, roles and rhythm; it does not configure tools. Configuration goes to Microsoft's plugins (`agent365-skills`, `power-cat-skills`) Power Platform depth to `power-platform-architect`, agent governance depth (Agent 365, Entra Agent ID, Purview, responsible AI review) to `ai-governance-architect`, and Copilot Studio agent standards to `copilot-agents-architect`.

Inputs: the assessment (`assess-requirements`, especially A2 decision rights, C6 agents, D1 constraints, D3 operating model, E3 success measures) and the current state map. If they are missing, ask at most five questions: who sponsors and funds AI, which governance bodies already exist, how many agents exist or are planned, which patterns (employee productivity, expert knowledge, IT services, core process, external engagement, AI-first products), and what regulation applies.

## Design steps

Work through these in order. Each produces a section of the charter (`assets/coe-charter-template.md`). Record every choice in the assessment's decision log; anything the customer has not decided is an open item with an owner, never a default you fill in.

### 1. Sponsorship and mandate
A named executive sponsor supplies budget, authority and credibility; name a backup sponsor and a business advocate per unit ([Get executive sponsorship](https://learn.microsoft.com/agents/center-of-excellence/executive-sponsorship)). CAF adds a steering committee with business and IT leaders, monthly sponsor reviews and direct access to C-level decision makers. No named sponsor is a load-bearing open item.

### 2. Placement
Build on what exists. CAF says to integrate AI into an existing Cloud Center of Excellence if there is one and create a standalone AI team only when current teams cannot support AI adoption or critical risks exist. The agentic CoE adds agent capability on top of security and compliance, cloud and IT governance, a Power Platform or low-code CoE, Microsoft 365 governance and a responsible AI council; it does not replace them.

### 3. Structure and operating model
Choose per pattern, not per org chart ([Choose your CoE structure](https://learn.microsoft.com/agents/center-of-excellence/operating-models)):

| Model | Who builds | Who governs | Fits |
|---|---|---|---|
| Centralized | Central team | Central team | Early maturity, high risk, employee AI enablement, external engagement |
| Hybrid | Central and local teams | Central standards, shared oversight | Workplace and IT services as teams mature |
| Federated | Business units | Central standards, govern by exception | Business expert empowerment, core process, AI-first capabilities, mature teams |

Most organizations blend models ("hub and spoke": central platform, identity, security baseline, standards and agent registry; federated delivery). Start centralized and move toward advisory when approval delays, knowledge bottlenecks and priority debates appear and the platform enforces guardrails automatically (CAF and the agentic CoE agree on this path).

### 4. Roles, RACI and decision rights
Use Microsoft's role set ([Define roles, responsibilities, and decision rights](https://learn.microsoft.com/agents/center-of-excellence/roles-responsibilities)): executive sponsor, business owner, CoE lead or AI program manager, agent product owner, security, risk and compliance lead, responsible AI lead, data governance, privacy and compliance, platform and operations, enterprise and solution architects, service and platform admins, makers, pro-code developers, domain experts, adoption leads, champions, service owners. CAF adds data scientists, machine learning engineers, AI governance and AI security specialists and AI operations for teams that build models.
- Assign roles to **named people**, not teams. Unnamed roles stay open items.
- Exactly one Accountable per task in the RACI.
- Decision rights: the CoE owns platform and environment strategy, security and compliance policy, architecture standards, release gates, monitoring standards, risk tiers, autonomy limits and responsible AI guidelines; domains own prioritization within the domain, agent design within standards, knowledge quality, day-to-day operation of lower-risk agents, user experience and domain KPIs.

### 5. Intake and prioritization of use cases
One front door that captures business value, data sources and integrations, pattern, initial risk level, requester and sponsor ([Intake and prioritize agent ideas](https://learn.microsoft.com/agents/center-of-excellence/intake-prioritization)). Score every request on business value, technical feasibility and resource requirements; route by risk tier; keep one visible backlog with the reason for each decision; balance horizons (immediate, near-term, strategic). Use the impact and effort grid Microsoft publishes for agents: quick wins first (three to five in parallel), one or two strategic investments after a quick win reaches baseline, nice-to-haves to the maker community, reconsider the rest ([Define value before you build](https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-business-value-define-value)). An agent front door can be built in Copilot Studio; Microsoft publishes a sample.

### 6. Guardrails and release gates
Govern by risk ([Govern agents by risk](https://learn.microsoft.com/agents/center-of-excellence/govern-agents-risk)):
- **Tier 1, low** (assists one person or a small team): named owner, basic monitoring, standard release checklist, self-service within guardrails.
- **Tier 2, medium** (expert knowledge, internal services): owner plus domain-expert validator, knowledge-quality monitoring, formal release gate, accuracy tracking.
- **Tier 3, high** (core process or external facing, executes actions): owner plus process owner, SLA monitoring, security review and responsible AI assessment before release, decision-rights framework for autonomy, incident-response plan, quarterly maturity review.
The assist versus execute line is the clearest risk signal. Identity, registry and data protection controls come from [Secure agents](https://learn.microsoft.com/agents/center-of-excellence/secure-agents); responsible AI gates from [Apply responsible AI](https://learn.microsoft.com/agents/center-of-excellence/responsible-ai). Detailed review belongs to `validate-architecture`.

### 7. Funding
Microsoft's guidance: the sponsor commits sustained funding for people, platforms and enablement, not a one-time pilot allocation; quick wins are funded from operating budget, strategic investments need dedicated program funding, and nice-to-haves need no central funding. Write the customer's chosen model (central budget, chargeback or showback, business unit funded with a central platform fee, or a mix) and who approves spend. Platform costs (Copilot Credits pools, Fabric capacity, Azure) come from `estimate-licensing`; benefits and payback from `roi-and-tco`. Never write a budget figure the customer has not given.

### 8. Metrics
A short balanced set, each with a baseline, a target set by the customer, an owner and a source ([Monitor, measure, and report value](https://learn.microsoft.com/agents/center-of-excellence/measure-report-value)):
- **Adoption and delivery**: active users against assigned licenses, routine adoption, time from idea to production.
- **Value**: outcomes delivered, time returned, cost avoided, ROI (`roi-and-tco`).
- **Governance coverage**: share of agents registered and under managed identity, shadow-agent count, audit-log completeness.
- **Quality and risk**: accuracy, review pass rate, incidents and time to respond, policy compliance.
CAF adds compliance levels and project cycle times. Report in business terms, measure outcomes and risk prevented, not agents shipped.

### 9. Community of practice and enablement
Golden paths, templates and reusable assets so the safe path is the fast path; role-based training with managers first; a champions network; a maker community for nice-to-have ideas; shared prompt libraries reviewed monthly ([Enable makers and grow the community](https://learn.microsoft.com/agents/center-of-excellence/enablement-community); [Build reusable assets](https://learn.microsoft.com/agents/center-of-excellence/reusable-assets)). CAF asks the CoE to assess AI skills, run learning pathways and provide hands-on experimentation.

### 10. Operating rhythm and lifecycle
Weekly intake and triage, monthly adoption and risk review, quarterly value and portfolio review with the sponsor ([Run the CoE operating rhythm](https://learn.microsoft.com/agents/center-of-excellence/operating-rhythm)). Manage agents as products: owner, evaluation before every release and on a schedule, a decommission criterion written at build time ([Manage the agent lifecycle](https://learn.microsoft.com/agents/center-of-excellence/agent-lifecycle)).

## Output

Copy `assets/coe-charter-template.md` to `<customer>-ai-coe-charter.md` and fill it. Then list: decisions made, open items with owners, the first 90 days (sponsor named, minimum guardrails published, front door live, first quick wins in build), and handoffs (`validate-architecture` for the governance pass, `roi-and-tco` for the business case, `executive-brief` if the board must approve the CoE).

## Rules

- Microsoft Learn wins. Paraphrase; do not paste guidance text.
- Never invent people, budgets, headcount or targets. Leave a labelled blank and an open item.
- Do not present the CoE Starter Kit as a supported Microsoft tool; Microsoft treats it as unsupported community tooling (see `../../references/decision-trees.md`).
- Placeholders only for tenant and environment identifiers.
