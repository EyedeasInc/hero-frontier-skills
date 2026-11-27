---
name: select-solution
description: "Recommend the mix of Microsoft products for a set of requirements, with trade-offs stated: Microsoft 365 Copilot and its agents, Copilot Studio, Microsoft Foundry, Work IQ and Agent 365; Dynamics 365 Sales, Customer Service, Field Service, Finance, Supply Chain, Project Operations, Human Resources and Business Central; Power Platform; Azure integration and app services; Fabric and Power BI; GitHub Copilot. Uses decision trees grounded in Microsoft Learn, prefers what the customer already owns and prebuilt over custom, gives two or three real options rather than one answer, and hands depth to the Hero product architects. WHEN: which Microsoft products should we use, Dynamics 365 or Power Platform, Business Central or Finance and Operations, Copilot Studio or Foundry, Microsoft 365 Copilot or custom agent, build or buy, solution options, target architecture, recommend a Microsoft solution, frontier transformation design, extend Microsoft 365 Copilot or build a custom agent, declarative or custom engine agent, multi-agent design, one agent or several, A2A, MCP, agent orchestration across Copilot Studio and Foundry."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Select the solution

Give the executive team two or three genuine options and a recommendation, each tied to their outcomes, their estate and their constraints. The decision trees are in `../../references/decision-trees.md`; who goes deeper on each product is in `../../references/product-map.md`.

## Inputs

- The assessment (`<customer>-frontier-assessment.md`), Tracks A to D. Treat decisions and constraints as firm, assumptions as assumptions.
- The estate map (`<customer>-estate-map.md`). Prefer what they already license.
- If either is missing, say what you are missing and ask at most five questions that change the answer (outcome, kind of problem, systems of record, users and channels, constraints). Anything you still do not know becomes a labelled assumption.

## Method

1. **Name the kind of problem** (people's own work, what the organization delivers, building software) and confirm it with the user. It sets the budget and governance conversation.
2. **Map capabilities to outcomes.** For each capability in Track C, write the outcome it serves and its users and channel.
3. **Walk the decision trees** for each capability. At each branch write the deciding question and the answer from the assessment. If the answer is unknown, stop on that branch and record an open item; do not pick the branch that leads to the product you prefer.
4. **For AI and agent capabilities, walk the agent branches too** (`../../references/decision-trees.md` sections 1, 2, 2a and 2b): is it an agent at all; does a prebuilt agent cover it; extend Microsoft 365 Copilot with a declarative agent or build a custom engine agent; one agent or several; which platform hosts each agent; which open protocol connects them (A2A to delegate to another agent, MCP to reach tools). Start with one agent unless the use case crosses a security or compliance boundary, spans teams, or is known to grow; draw any multi-agent design as orchestrator plus specialists with the platform, identity, data boundary and protocol of each. Name the context layer each agent needs with `microsoft-iq-strategy`.
5. **Prefer, in order:** what the customer already owns and does not use; prebuilt (Microsoft 365 Copilot agents, Dynamics 365 apps and agents); extend (Dynamics 365 or Power Platform on the existing Dataverse); build low code; build pro code. Explain every step down this list.
6. **Compose two or three options.** Typical shapes: "extend what you have", "adopt the Microsoft business application", "custom on Power Platform or Azure". Each option must be something a real customer could choose; no straw men.
7. **Check lifecycle for every product named:** generally available or preview, announced deadlines or end of sale, governance path. Record each with its Learn URL.
8. **Price each option** with `estimate-licensing`, not only the recommended one, and build the business case per option with `roi-and-tco` (it compares build, buy and extend on the same assumptions).
9. **Hand off depth** to the Hero specialist for each product line in the option (full map in `../../references/product-map.md`):
   - Power Platform: `power-platform-architect`; Power Pages sites: `power-pages-architect`; reporting and data: `fabric-powerbi-architect`.
   - Microsoft 365 Copilot and low-code agents: `copilot-agents-architect`; pro-code agents on Microsoft Foundry: `foundry-agents-architect`; AI governance and security: `ai-governance-architect`.
   - Dynamics 365: `d365-sales-architect`, `d365-customer-service-architect`, `d365-field-service-architect`, `d365-project-operations-architect`, `d365-finance-operations-architect`, `d365-human-resources-architect`, `d365-business-central-architect`.
   - Any build in code: `hypervelocity-engineer` for the delivery workflow with GitHub Copilot.
   - Azure outside Foundry and Microsoft 365 workloads outside Copilot have no Hero specialist yet: keep the recommendation at decision level, cite Learn, and record what a specialist should validate.

## Output

Add a **Solution options** section to the assessment, or write `<customer>-solution-options.md`:

1. **The question** in one sentence (the outcome and the constraint that matters most).
2. **Options table:** option, products, what it reuses from the estate, what is new, main benefit, main risk, rough cost (from `estimate-licensing`), time to first value.
3. **Recommendation** and why, against the customer's own decision criteria and weights (Track E).
4. **Capability map** for the recommended option: capability, outcome, product, users and channel, Learn source.
5. **Agent architecture** when the option includes agents: each agent with its approach (prebuilt, extend, build), platform, orchestrator or specialist role, protocol (A2A, MCP, connector), identity, data boundary, IQ layers and preview dependencies. State why it is one agent or several.
6. **Lifecycle check:** each product's status, deadlines, governance path.
7. **What it rules out**, and what would make you change the recommendation.
8. **Assumptions and open items** carried and added.
9. **Next steps:** `validate-architecture`, then `executive-brief`; depth handoffs to the Hero specialists named in step 9; build handoffs to Microsoft plugins.

## Rules

- Microsoft Learn wins over community opinion. If a community source suggests otherwise, say so and follow Learn.
- Do not recommend a preview capability for a production commitment without saying it is preview and offering a generally available fallback.
- Do not name prices from memory; use `estimate-licensing`.
- Do not add agents to look modern. Each extra agent needs a boundary, a team or a growth reason that a single agent cannot meet.
- Foundry visual workflows retire on December 1, 2026; design new Foundry orchestration on Microsoft Agent Framework, Azure Logic Apps or A2A.
- No real tenant or environment identifiers.
