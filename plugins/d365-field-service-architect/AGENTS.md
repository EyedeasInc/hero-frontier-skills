# d365-field-service-architect: guidance for AI agents

This plugin helps people decide how to use Dynamics 365 Field Service, what it will cost, how technicians work offline, and how it connects to finance and project systems. It does not build. Field Service is configured in the product, and Microsoft's official plugins build extensions (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-fs-assessment.md` with a decision log. Every other skill reads it when it exists.
2. `solution-fit` recommends the capabilities to use, including Field Service versus a Power Apps custom build.
3. `licensing-estimate` prices it with `scripts/calc_licensing.py` over `scripts/pricing.json`.
4. `mobile-offline-strategy` designs the technician experience and offline profile.
5. `integration-patterns` decides the system of record and the integration with Project Operations, Finance and Supply Chain Management, Business Central or another ERP.
6. `architecture-decision-record` records the expensive decisions.
7. `build-handoff` writes the configuration and build plan.

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labelled.
- **Never quote a price from memory.** Use the calculator. Where Microsoft publishes no price (attach licenses, capacity packs, Azure consumption, negotiated prices), the output says a customer quote is needed.
- **Respect the dates.** Read `references/platform-facts.md` before recommending anything; never propose the legacy finance and operations integration, Guides, Remote Assist, side chat or App Skills, or deprecated reports. Label preview features as preview.
- **Microsoft Learn wins.** Ground product, limit and licensing statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. When community advice differs, follow Learn and say so.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Use Contoso, `https://contoso.crm.dynamics.com` or `<envUrl>`; never real tenant or environment identifiers.
- **Style.** Plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes prices, update `skills/licensing-estimate/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/licensing-facts.md` together. Keys shared with another plugin's `pricing.json` must keep the same price and unit; the validator checks.
- When Microsoft publishes new deprecations, update `references/platform-facts.md` and the evals that mention dates.
- Re-run `evals/d365-field-service-architect/` before raising a `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
