# power-pages-architect: guidance for AI agents

This plugin is the Power Pages architect and a superset of Microsoft's `power-pages` plugin. Its architect AI skills decide what to build and record why. Its `pp-*` AI skills build classic (non-SPA, enhanced data model) sites record by record on the live site. Microsoft's plugin creates sites and builds SPA code sites (see `upstream.json` and the README's table "Using it with Microsoft's Power Pages plugin").

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-pages-assessment.md` with a decision log. The other architect AI skills read that file when it exists.
2. `site-type-decision` scores the requirements against the classic versus SPA differences documented on Microsoft Learn and names who builds next.
3. `pp-licensing` prices capacity with `skills/pp-licensing/scripts/calc_licensing.py` over `scripts/pricing.json`.
4. `architecture-decision-record` records the expensive decisions in a numbered `adr/` log.
5. `build-handoff` writes build briefs and routes each to a `pp-*` AI skill or a Microsoft `power-pages` or `dataverse` skill by name.
6. The `pp-*` AI skills do the record-level work. Every content skill follows `references/non-spa-site-editing-model.md`: read live first, parse robustly, PATCH one component, flush the cache.

Agents: `security-auditor` (read-only security audit, spawned from `pp-securityreview`) and `web-template-architect` (reusable component and Liquid design). The `hooks/` reminder nudges a cache flush and a permission check after content-changing `pp-*` skills.

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Visitor counts are never estimated for the customer. Assumptions are labelled as assumptions.
- **Never quote a price from memory.** Use the `pp-licensing` calculator.
- **Microsoft Learn wins.** Ground product, limit and licensing statements in Learn (use the Microsoft Learn MCP server when available) and cite the URL. When community advice differs, follow Learn and say so.
- **Route by site type.** `pp-*` AI skills edit classic site records only. SPA sites are built with Microsoft's `power-pages` plugin; its `/edit-site` is for classic sites only.
- **Do not mix live edits with a stale download.** An upload pushes the whole local folder and can overwrite live `pp-*` changes.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Use Contoso, `https://contoso.crm.dynamics.com`, `<envUrl>` or `<siteId>`; never real tenant, environment or site identifiers.
- **Style.** Plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- Keep each existing `pp-*` skill's behavior stable; change it only with a clear reason and an eval update.
- When Microsoft changes Power Pages prices, update `skills/pp-licensing/scripts/pricing.json` (with `checkedOn` and source URLs). The validator checks that any key shared with another plugin's `pricing.json` has the same price.
- When Microsoft's `power-pages` or `dataverse` plugin ships a new version, check its skill names (the README table, `site-type-decision` and `build-handoff` name them), re-run the evals in `evals/power-pages-architect/`, then raise `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
