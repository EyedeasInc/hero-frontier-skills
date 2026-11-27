# d365-sales-architect: guidance for AI agents

This plugin helps people decide how to serve a sales organization with Dynamics 365 Sales, what it will cost, and how to configure, integrate and extend it with Copilot and agents. It does not build. Microsoft's official plugins build what they can, and the product's own settings cover the rest (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-sales-assessment.md` with a decision log. Every other skill reads that file when it exists.
2. `solution-fit` recommends licenses per persona, the app strategy, and Sales versus a custom Power Apps build.
3. `licensing-estimate` prices it with `scripts/calc_sales_licensing.py` over `scripts/pricing.json`.
4. `data-model-and-process`, `integration-patterns` and `copilot-and-agents` design the solution.
5. `architecture-decision-record` records the expensive decisions.
6. `build-handoff` writes briefs for Microsoft's plugins and configuration checklists for the rest.

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labelled as assumptions.
- **Never quote a price from memory.** Use the calculator. Sales seats use the US list prices from Microsoft's Sales pricing page in `pricing.json`, labelled as list prices that the customer's quote overrides. Prices Microsoft does not publish (Team Members, Relationship Sales, LinkedIn) say "quote needed".
- **Microsoft Learn wins.** Ground product, license, limit and deprecation statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. When community advice differs, follow Learn and say so.
- **Check deprecations on the day.** `references/deprecations-and-dates.md` lists what not to design with; re-check Learn because Sales AI features change often.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Use Contoso, `https://contoso.crm.dynamics.com` or `<envUrl>`.
- **Style.** Plain direct sentences, no emoji, no em or en dashes and no hyphens as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes prices, license contents or agent billing, update `skills/licensing-estimate/scripts/pricing.json` (with `checkedOn` and sources) and `references/sales-licensing-facts.md` together. The validator checks that any key shared with another plugin's `pricing.json` (for example `d365_sales_enterprise`, `d365_team_members`, `power_apps_premium`, `copilot_credit_payg`) has the same price and unit; change shared keys in every plugin at once.
- When Learn publishes a new Sales deprecation, add it to `references/deprecations-and-dates.md` and check the skills that mention the feature.
- When an official plugin ships a new version, re-run the evals in `evals/d365-sales-architect/` before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
