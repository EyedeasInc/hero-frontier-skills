# d365-project-operations-architect: guidance for AI agents

This plugin helps people decide how to deploy Dynamics 365 Project Operations, what it will cost, and how quote to cash and resourcing should work. It does not build. Project Operations is configured in the product, and Microsoft's official plugins build extensions (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-po-assessment.md` with a decision log. Every other skill reads it when it exists.
2. `deployment-fit` chooses Core, integrated with ERP, manufacturing scenarios or the modern architecture move, or a lighter product (Planner premium, Business Central Projects).
3. `licensing-estimate` prices it with `scripts/calc_licensing.py` over `scripts/pricing.json`.
4. `quote-to-cash-design` designs contracts, pricing dimensions, capture, approvals and invoicing.
5. `resource-management` designs the staffing model.
6. `architecture-decision-record` records the expensive decisions.
7. `build-handoff` writes the configuration and build plan.

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labelled.
- **Never quote a price from memory.** Use the calculator. Where Microsoft publishes no price (Team Members, attach licenses, negotiated prices), the output says a customer quote is needed. Finance, Supply Chain Management and Business Central use the labelled US list prices in `pricing.json`, which a quote overrides.
- **Respect the dates and boundaries.** Read `references/platform-facts.md` before recommending: Project Online and standalone Project for the web are retired, Lifecycle Services project creation is frozen for new customers, irreversible steps are called out. Label production-ready previews.
- **Microsoft Learn wins.** Ground statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. When community advice differs, follow Learn and say so.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Use Contoso, `https://contoso.crm.dynamics.com`, `https://contoso.operations.dynamics.com` or `<envUrl>`.
- **Style.** Plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes prices, update `skills/licensing-estimate/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/licensing-facts.md` together. Keys shared with another plugin's `pricing.json` must keep the same price and unit; the validator checks.
- When Microsoft publishes new deprecations or limits, update `references/platform-facts.md` and the evals that mention them.
- Re-run `evals/d365-project-operations-architect/` before raising a `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
