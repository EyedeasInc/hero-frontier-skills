# frontier-engineer: guidance for AI agents

This plugin helps executive teams decide which Microsoft technology to use and why, across Microsoft 365 and Copilot, Dynamics 365 (including Business Central), Power Platform, Azure, Microsoft Foundry, Fabric and GitHub. It works at the level of the whole estate and hands depth to the Hero product architects and hands-on work to Microsoft's official plugins and MCP servers (`references/product-map.md`, `upstream.json`).

## How the skills fit together

1. `assess-requirements` runs discovery and keeps `<customer>-frontier-assessment.md` with a decision log.
2. `map-current-estate` builds `<customer>-estate-map.md` from the customer's exports (the `estate-analyst` agent can parse them).
3. `select-solution` composes two or three options using `references/decision-trees.md`.
4. `estimate-licensing` prices every option with `scripts/estimate.py` over `scripts/pricing.json`.
5. `validate-architecture` checks the recommendation (the `independent-reviewer` agent gives a second opinion).
6. `executive-brief` writes the board paper.

## Rules for this plugin

- **Never invent answers, numbers or prices.** Unknowns become open items with owners. Prices Learn does not publish come from the customer's quote, and estimates stay marked incomplete until they arrive.
- **Microsoft Learn wins.** Ground product, limit, lifecycle and licensing statements in Learn (Microsoft Learn MCP server when available) and cite URLs with the date checked. When community advice differs, follow Learn and say so.
- **Stay at decision level where no Hero architect exists** (Dynamics 365 apps, Microsoft 365, Azure today), and flag what a specialist should validate.
- **Paraphrase and credit** community material in `references/community-credits.md`. Never paste text from blogs, books or courses.
- **Placeholders only** (Contoso, `<envUrl>`). Mask personal data from exports.
- **Style:** plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills".

## Maintaining it

- `skills/estimate-licensing/scripts/pricing.json` shares SKUs with `power-platform-architect`; the validator fails if a shared price differs. Update both together.
- Re-run `evals/frontier-engineer/` before raising any `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests when behavior changes, and run `node scripts/validate.mjs`.
