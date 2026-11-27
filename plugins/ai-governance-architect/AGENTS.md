# ai-governance-architect: guidance for AI agents

This plugin helps an organization observe, govern and secure every AI app, Copilot and agent it runs, whatever it was built with. It designs controls and records decisions. It does not configure tenants: administrators configure, and Microsoft's official plugins build changes into custom agents (see `references/official-plugin-map.md` and `upstream.json`).

## How the AI skills fit together

1. `governance-assessment` runs discovery and keeps `<customer>-ai-governance-assessment.md` with a decision log. Every other skill reads it when it exists.
2. `agent-inventory-and-registry` designs the registry and lifecycle, and runs `scripts/inventory_gaps.py` over an inventory export.
3. `agent-identity-and-access`, `data-security-for-ai`, `threat-protection` and `observability-and-audit` design the controls.
4. `policy-pack` maps policy statements to Microsoft controls.
5. `responsible-ai-review` writes the review record for each use case.
6. `rollout-readiness` runs evidence-based gates for each Copilot or agent rollout wave.
7. `estimate-licensing` prices the program with `scripts/calc_licensing.py` over `scripts/pricing.json`.
8. `architecture-decision-record` records the expensive decisions; `build-handoff` writes briefs for admins and official plugins.

Agents: `governance-auditor` (read-only second opinion on a design, policy pack, gate sheet or inventory export) and `risk-analyst` (AI risk register).

`references/control-map.md` is the single list of controls with surface, UI label, status, licensing and source. Update it first when Microsoft changes something.

## Rules for this plugin

- **Never guess.** Unknown counts, owners, licenses and policies become open items with an owner and date. Assumptions are labelled.
- **Never quote a price from memory.** Use the calculator. Only prices Microsoft publishes are in `pricing.json`; everything else needs the customer's quote.
- **Microsoft Learn wins.** Ground product, status and licensing statements in Learn (Microsoft Learn MCP server when available) and cite the URL and date. Say when a feature is preview or retiring.
- **Read-only toward tenants.** If the Microsoft MCP Server for IT Admins is connected, use it only for reads the user allows, and record findings as aggregates. Never request writes and never paste tenant identifiers into files.
- **No real tenant data.** Placeholders only: Contoso, `user@contoso.com`, `<tenantId>`, `https://contoso.crm.dynamics.com`. Summarize exports as counts.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`. Nothing from paid or enrollment-gated courses.
- **Style.** Plain direct sentences, no emoji, no em or en dashes, no hyphens as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- Agent 365, Agent ID, DSPM and Security for AI change monthly. Re-check `control-map.md` and `licensing-facts.md` at least every 90 days and update `checkedOn` in `pricing.json` and `upstream.json`.
- When Microsoft changes a price, update `skills/estimate-licensing/scripts/pricing.json` with the source URL. The validator checks that any SKU shared with another plugin's `pricing.json` has the same price.
- When an official plugin ships a new version, re-run the evals in `evals/ai-governance-architect/` before raising `testedVersion`.
- Bump `version` in all three manifests when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
