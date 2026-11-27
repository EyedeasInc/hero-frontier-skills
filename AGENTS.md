# Hero Frontier Skills: guidance for AI agents

This file guides AI agents working in this repository. Each plugin may also have its own `AGENTS.md`.

## What this repo is

A plugin marketplace. Three catalog files (`marketplace.json`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`) list the plugins in `plugins/`. Every plugin builds on Microsoft's official plugins and MCP servers and adds community knowledge.

## This repo is public

Everything here, including commit messages and pull request text, is world-readable.

- Never commit real tenant, environment or organization identifiers. Use placeholders such as `https://contoso.crm.dynamics.com`, `https://org.crm.dynamics.com` or `<envUrl>`.
- Never commit customer data, private documents or content from paid courses.
- Never commit roadmaps or notes about plugins that have not been built.

## Knowledge rules

Follow [KNOWLEDGE_POLICY.md](KNOWLEDGE_POLICY.md):

- Ground every claim in Microsoft Learn or Microsoft's official plugins first.
- Paraphrase community sources, never copy them, and credit and link each one.
- When community advice conflicts with Microsoft, follow Microsoft and say so.

## Writing style for skills and docs

- Plain, direct sentences. Say what to do and why.
- No emoji. Avoid em dashes and en dashes as punctuation; use commas, colons, parentheses or separate sentences.
- Keep Microsoft UI labels exactly as they appear in the product.
- Use "AI skills" when describing skills to people.

## Making changes

- Keep a change inside one plugin where possible.
- Bump the plugin version in `.claude-plugin/plugin.json` when skill behavior changes.
- Keep the three catalogs in sync when adding or renaming a plugin.
- Run `node scripts/validate.mjs` before committing.
- After changing any `references/community-credits.md`, run `node scripts/community.mjs` to regenerate `COMMUNITY.md`, the community roll in the root README (`<!-- community:roll -->`) and the "Community knowledge in this plugin" section of each plugin README (`<!-- community:plugin -->`); CI fails if they are stale. To word a short "what we drew on" phrase by hand, add it to `scripts/community-summaries.json`.
- After changing any `upstream.json`, run `node scripts/companions.mjs` to regenerate the "Install alongside" section of the plugin README (`<!-- companions -->`). It reads Claude Code marketplace names from `scripts/upstream-marketplaces.json`; when you add a new upstream repository, run `node scripts/companions.mjs --refresh` once to record it. CI fails if the sections are stale.
- `node scripts/upstream-drift.mjs` compares each Microsoft dependency's `testedVersion` with the latest published version (GitHub manifests, npm, PyPI, VS Code Marketplace). The Upstream drift workflow runs it weekly and keeps one "Upstream drift report" issue open while something is newer or missing. When you raise a `testedVersion`, rerun the plugin's evals first and update `checkedOn`.
- Never edit text between generated markers (`<!-- name -->` ... `<!-- /name -->`) by hand; change the source and rerun the script.
