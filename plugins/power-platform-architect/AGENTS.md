# power-platform-architect: guidance for AI agents

This plugin helps people decide what to build on Power Platform, what it will cost, and how to run it safely. It does not build. Microsoft's official plugins build (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-pp-assessment.md` with a decision log. Every other skill reads that file when it exists.
2. `select-components` recommends the composed solution.
3. `estimate-licensing` prices it with `scripts/calc_licensing.py` over `scripts/pricing.json`.
4. `environment-strategy`, `alm-strategy` and `governance-dlp` design how it runs.
5. `architecture-decision-record` records the expensive decisions.
6. `build-handoff` writes briefs for Microsoft's plugins. When a component is built in code, `hypervelocity-engineer` runs the delivery workflow alongside them.

Other specialists in this marketplace: `copilot-agents-architect` (Copilot and Copilot Studio agents), `foundry-agents-architect` (pro-code agents on Foundry), `ai-governance-architect` (agent governance, identity, Purview, responsible AI), `fabric-powerbi-architect` (reporting and Fabric), `power-pages-architect` (non-SPA Power Pages sites).

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labelled as assumptions.
- **Never quote a price from memory.** Use the calculator. Prices Learn does not publish come from the customer's quote.
- **Microsoft Learn wins.** Ground product, limit and licensing statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. When community advice differs, follow Learn and say so.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`. Do not paste text from blogs, books or courses.
- **Placeholders only.** Use Contoso, `https://contoso.crm.dynamics.com` or `<envUrl>`; never real tenant or environment identifiers.
- **Style.** Plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes prices or licensing, update `skills/estimate-licensing/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/licensing-facts.md` together. The validator checks that any SKU shared with another plugin's `pricing.json` has the same price.
- When an official plugin ships a new version, re-run the evals in `evals/power-platform-architect/` before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
