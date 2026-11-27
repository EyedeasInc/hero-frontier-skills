# d365-finance-operations-architect: guidance for AI agents

This plugin helps people decide what to implement on Dynamics 365 finance and operations apps (Finance, Supply Chain Management, Commerce touchpoints, Project Operations integrated with ERP), what it will cost, and how to run it. It does not build. Microsoft's `dataverse` plugin (`erp-xpp`, `erp-sql`, `dv-*`), the Dynamics 365 ERP MCP server and Copilot Studio tooling build and run it (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-fo-assessment.md` with a decision log. Every other skill reads that file when it exists.
2. `solution-fit` decides finance and operations versus Business Central or Project Operations Core, and the apps, editions and touchpoints.
3. `licensing-estimate` prices it with `scripts/calc_fo_licensing.py` over `scripts/pricing.json`.
4. `environment-and-alm`, `extensibility-strategy`, `integration-patterns`, `data-migration` and `copilot-and-agents` design how it is built and run.
5. `architecture-decision-record` records the expensive decisions.
6. `build-handoff` writes briefs for Microsoft's tooling.

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date; assumptions are labelled.
- **Never quote a price from memory.** Learn publishes no finance and operations list prices. The calculator uses the US list prices from Microsoft's pricing pages, labelled as informational, and the customer's quote overrides them; everything else says a quote is needed.
- **Microsoft Learn wins.** Ground product, date, limit and licensing statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. Keep `references/platform-dates.md` current; dates and previews move.
- **Read, don't write, environments.** When the ERP MCP server is connected during assessment or review, read only, under the user's own role. Writes and deployments belong to Microsoft's skills with their own confirmations.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Use Contoso, `https://contoso.operations.dynamics.com`, `https://contoso.crm.dynamics.com` or `<envUrl>`; never real tenant or environment identifiers.
- **Style.** Plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes licensing, capacity or MCP billing, update `skills/licensing-estimate/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/licensing-facts.md` together. The validator checks that SKUs shared with another plugin's `pricing.json` (for example `d365_finance`, `copilot_credit_payg`) keep the same price and unit.
- When a deprecation or preview changes, update `references/platform-dates.md` and the skills that cite it.
- When an official plugin ships a new version, re-run the evals in `evals/d365-finance-operations-architect/` before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
