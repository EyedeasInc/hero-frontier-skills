# fabric-powerbi-architect: guidance for AI agents

A thin decision layer over Microsoft's Fabric and Power BI tooling for business application data. Microsoft's `skills-for-fabric` plugins and the Fabric and Power BI MCP servers do the hands-on work (`upstream.json`).

## Skills

- `capacity-licensing`: F SKU sizing method and Power BI licensing strategy; `scripts/compare_licensing.py` ranks strategies with quoted prices.
- `link-to-fabric`: choosing the path for Dataverse and Dynamics 365 data, and Link to Fabric prerequisites, tables, storage and security.
- `semantic-model-standards`: model and report standards with `assets/model-review-checklist.md`.

Agent: `model-reviewer` (read-only review of Power BI Project files).

## Rules

- **Never invent prices.** Learn does not publish Power BI Pro, PPU or F SKU prices; use the customer's quote.
- **Separate sizing from licensing.** The F64 viewer threshold can drive the SKU choice even when compute does not; say which one decides.
- **Microsoft Learn wins.** Cite Learn for every capacity, licensing and modeling rule; Best Practice Analyzer rules are heuristics and yield to Learn.
- **Paraphrase and credit** in `references/community-credits.md`.
- **Placeholders only** for tenant, workspace and environment identifiers.
- **Style:** plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills".

## Maintaining it

Re-run `evals/fabric-powerbi-architect/` before raising a `testedVersion`. Bump `version` in all three manifests when behavior changes, and run `node scripts/validate.mjs`.
