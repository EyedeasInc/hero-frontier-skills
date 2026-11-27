---
name: select-solution
description: "Recommend the mix of Microsoft products for a set of requirements, with trade-offs stated: Microsoft 365 Copilot and its agents, Copilot Studio, Microsoft Foundry, Work IQ and Agent 365; Dynamics 365 Sales, Customer Service, Field Service, Finance, Supply Chain, Project Operations, Human Resources and Business Central; Power Platform; Azure integration and app services; Fabric and Power BI; GitHub Copilot. Uses decision trees grounded in Microsoft Learn, prefers what the customer already owns and prebuilt over custom, gives two or three real options rather than one answer, and hands depth to the Hero product architects. WHEN: which Microsoft products should we use, Dynamics 365 or Power Platform, Business Central or Finance and Operations, Copilot Studio or Foundry, Microsoft 365 Copilot or custom agent, build or buy, solution options, target architecture, recommend a Microsoft solution, frontier transformation design."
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
4. **Prefer, in order:** what the customer already owns and does not use; prebuilt (Microsoft 365 Copilot agents, Dynamics 365 apps and agents); extend (Dynamics 365 or Power Platform on the existing Dataverse); build low code; build pro code. Explain every step down this list.
5. **Compose two or three options.** Typical shapes: "extend what you have", "adopt the Microsoft business application", "custom on Power Platform or Azure". Each option must be something a real customer could choose; no straw men.
6. **Check lifecycle for every product named:** generally available or preview, announced deadlines or end of sale, governance path. Record each with its Learn URL.
7. **Price each option** with `estimate-licensing`, not only the recommended one.
8. **Hand off depth.** For Power Platform choices, offer `power-platform-architect`. For reporting and data, `fabric-powerbi-architect`. For Dynamics 365 apps, Microsoft 365 and Azure, no Hero architect exists yet: keep the recommendation at decision level, cite Learn, and record what a specialist should validate.

## Output

Add a **Solution options** section to the assessment, or write `<customer>-solution-options.md`:

1. **The question** in one sentence (the outcome and the constraint that matters most).
2. **Options table:** option, products, what it reuses from the estate, what is new, main benefit, main risk, rough cost (from `estimate-licensing`), time to first value.
3. **Recommendation** and why, against the customer's own decision criteria and weights (Track E).
4. **Capability map** for the recommended option: capability, outcome, product, users and channel, Learn source.
5. **Lifecycle check:** each product's status, deadlines, governance path.
6. **What it rules out**, and what would make you change the recommendation.
7. **Assumptions and open items** carried and added.
8. **Next steps:** `validate-architecture`, then `executive-brief`; depth handoffs to Hero architects; build handoffs to Microsoft plugins.

## Rules

- Microsoft Learn wins over community opinion. If a community source suggests otherwise, say so and follow Learn.
- Do not recommend a preview capability for a production commitment without saying it is preview and offering a generally available fallback.
- Do not name prices from memory; use `estimate-licensing`.
- No real tenant or environment identifiers.
