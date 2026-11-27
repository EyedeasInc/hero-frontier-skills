# d365-business-central-architect: guidance for AI agents

This plugin helps people decide whether and how to run Dynamics 365 Business Central online, what it will cost, and how to keep it updatable. It does not build. The partner, the customer's team and Microsoft's tools build (see `references/official-tooling-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-bc-assessment.md` with a decision log. Every other skill reads that file when it exists.
2. `solution-fit` decides Business Central versus a Finance and Operations assessment, the edition per company and the environment and company topology.
3. `licensing-estimate` prices it with `scripts/calc_bc_licensing.py` over `scripts/pricing.json`.
4. `extension-strategy`, `integration-patterns`, `data-migration` and `copilot-and-agents` design the solution around standard Business Central.
5. `architecture-decision-record` records the expensive decisions.
6. `build-handoff` writes work packages and briefs.

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labeled as assumptions.
- **Never quote a price from memory.** Use the calculator. Learn prices are used directly; Business Central user prices are US list prices from Microsoft's pricing page, labelled informational, and the CSP quote overrides them; everything else comes from the CSP quote.
- **Microsoft Learn wins.** Ground product, limit, licensing and deprecation statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. When community advice differs, follow Learn and say so.
- **Do not stretch Business Central.** When fit signals point to Finance and Operations, say so and hand off rather than design workarounds.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`. Do not paste text or code from blogs, books or courses.
- **Placeholders only.** Use Contoso, `CRONUS` sample companies, `<tenantId>` and `<environmentName>`; never real tenant IDs, environment names or customer data.
- **Style.** Plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes prices, licensing, limits, agent rates or deprecations, update `skills/licensing-estimate/scripts/pricing.json` (with `checkedOn` and source URLs), `references/licensing-facts.md` and `references/platform-facts.md` together. Keep `items` identical to any SKU shared with another plugin's `pricing.json` (the validator checks); put pricing page figures only in `published_list_prices`.
- Major updates ship every April and October. After each, re-check `references/platform-facts.md` (update periods, deprecations, MCP server and agent features) and re-run the evals in `evals/d365-business-central-architect/`.
- When an upstream tool ships a new version, re-run the evals before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
