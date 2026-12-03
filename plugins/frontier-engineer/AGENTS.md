# frontier-engineer: guidance for AI agents

This plugin helps executive teams decide which Microsoft technology to use and why, across Microsoft 365 and Copilot, Dynamics 365 (including Business Central), Power Platform, Azure, Microsoft Foundry, Fabric and GitHub. It works at the level of the whole current state and hands depth to the Hero product architects and hands-on work to Microsoft's official plugins and MCP servers (`references/product-map.md`, `upstream.json`).

## How the skills fit together

1. `assess-requirements` runs discovery and keeps `<customer>-frontier-assessment.md` with a decision log.
2. `map-current-state` builds `<customer>-current-state-map.md` from the customer's exports (the `state-analyst` agent can parse them).
3. `select-solution` composes two or three options using `references/decision-trees.md`.
4. `estimate-licensing` prices every option with `scripts/estimate.py` over `scripts/pricing.json`.
5. `validate-architecture` checks the recommendation (the `independent-reviewer` agent gives a second opinion).
6. `executive-brief` writes the board paper.

Supporting AI skills, used when the work needs them:
- `microsoft-iq-strategy` maps each agent to the Microsoft IQ layers it needs (Work IQ, Fabric IQ, Foundry IQ, Web IQ), with readiness and billing (`skills/microsoft-iq-strategy/references/iq-layers.md`).
- `ai-coe-operating-model` writes `<customer>-ai-coe-charter.md` from `assets/coe-charter-template.md`.
- `roi-and-tco` compares build, buy and extend with `scripts/roi_tco.py`, which reads (never edits) `skills/estimate-licensing/scripts/pricing.json`.
- `select-solution` covers extend Microsoft 365 Copilot vs custom agents and multi-agent patterns (`references/decision-trees.md` sections 2a and 2b).
- `validate-architecture` section 9 is the responsible AI and agent governance pass; it hands depth to `ai-governance-architect` and the customer's governance roles.
- The industry lens lives in the repository root at `knowledge/industries/` (shared, not packaged with the plugin); skills link to its published copy.

## Rules for this plugin

- **Never invent answers, numbers or prices.** Unknowns become open items with owners. Prices Microsoft does not publish come from the customer's quote, and estimates stay marked incomplete until they arrive.
- **Microsoft Learn wins.** Ground product, limit, lifecycle and licensing statements in Learn (Microsoft Learn MCP server when available) and cite URLs with the date checked. When community advice differs, follow Learn and say so.
- **Hand depth to the Hero specialists.** All 15 other plugins in this marketplace are listed in `references/product-map.md`. Stay at decision level only where none covers the line (Azure outside Foundry, Microsoft 365 workloads outside Copilot today), and flag what a specialist should validate.
- **Paraphrase and credit** community material in `references/community-credits.md`. Never paste text from blogs, books or courses.
- **Placeholders only** (Contoso, `<envUrl>`). Mask personal data from exports.
- **Style:** plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills".

## Maintaining it

- `roi-and-tco` reads `pricing.json` at a relative path; if you move either skill, update `PRICING` in `scripts/roi_tco.py`.
- Recheck industry offering status in `knowledge/industries/` and Microsoft IQ status and billing in `iq-layers.md` before raising the version; both change often.
- `skills/estimate-licensing/scripts/pricing.json` shares SKUs with `power-platform-architect`; the validator fails if a shared price differs. Update both together.
- Re-run `evals/frontier-engineer/` before raising any `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests when behavior changes, and run `node scripts/validate.mjs`.
