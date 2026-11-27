# d365-human-resources-architect: guidance for AI agents

This plugin helps people decide whether and how to use Dynamics 365 Human Resources, what it will cost, how hire to retire processes and integrations should work, and how sensitive HR data is protected. It does not configure or build. The implementation team configures the product; Microsoft's official plugins and MCP servers build extensions (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-hr-assessment.md` with a decision log. Every other skill reads that file when it exists.
2. `solution-fit` decides the product shape (Human Resources in its own environment, in the Finance environment, the Human Resources module in Finance, a custom Power Apps build, or Human Resources plus extensions).
3. `licensing-estimate` prices it with `scripts/calc_hr_licensing.py` over `scripts/pricing.json`.
4. `process-design` designs hire to retire processes and the configuration workbook.
5. `payroll-and-integrations` designs payroll, Finance, Dataverse, recruiting, Teams and agent integrations.
6. `security-and-privacy` designs roles, data classification, boundaries, data subject requests and retention.
7. `architecture-decision-record` records the expensive decisions.
8. `build-handoff` writes configuration and extension briefs and the shared decision brief for the Finance and Operations architect.

Agents: `hr-architecture-reviewer` (read-only second opinion, with a privacy focus) and `hr-licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Country rules (statutory leave, benefits, retention) always need a customer source.
- **Never quote a price from memory.** Use the calculator. Prices Microsoft does not publish come from the customer's quote, and the estimate says it is incomplete until they arrive.
- **Current product only.** Human Resources runs on the finance and operations infrastructure. The standalone infrastructure is retired; never design on it. Check `references/product-facts.md` for deprecations and preview features.
- **Microsoft Learn wins.** Ground product, date and licensing statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. When community advice differs, follow Learn and say so.
- **Protect HR data.** Never put real employee data into files, examples or prompts. Use counts, roles and synthetic data.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Use Contoso, `https://contoso.operations.dynamics.com`, `https://contoso.crm.dynamics.com` or `<envUrl>`.
- **Style.** Plain direct sentences, no emoji, no em or en dashes, no hyphens as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes prices or licensing, update `skills/licensing-estimate/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/licensing-facts.md` together. The validator checks that any SKU shared with another plugin's `pricing.json` has the same price and unit.
- When Microsoft changes product state (new deprecations, preview to general availability), update `references/product-facts.md` and the skills that mention the feature.
- When an official plugin ships a new version, re-run the evals in `evals/d365-human-resources-architect/` before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
