# d365-customer-service-architect: guidance for AI agents

This plugin helps people decide how to deliver customer service on Dynamics 365 Customer Service and Dynamics 365 Contact Center, what it will cost, and how to hand it to build. It does not build. Microsoft's official plugins build, and much of Customer Service is configured in Copilot Service admin center (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-cs-assessment.md` with a decision log. Every other skill reads that file when it exists.
2. `solution-fit` chooses the product shape per seat group: Customer Service Professional, Enterprise or Premium, Contact Center with Customer Service or another CRM, Copilot Studio self service only, or a custom Power Apps build.
3. `licensing-estimate` prices it with `scripts/calc_licensing.py` over `scripts/pricing.json` and checks license fit.
4. `routing-and-channels`, `case-and-knowledge-design` and `copilot-and-agents` design the service.
5. `architecture-decision-record` records the expensive decisions.
6. `build-handoff` writes briefs for Microsoft's plugins and for admin center configuration.

Agents: `architecture-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labelled as assumptions.
- **Never quote a price from memory.** Use the calculator. Prices Microsoft does not publish (Contact Center attach discount, capacity packs, Team Members, telephony, negotiated prices) come from the customer's quote. Customer Service Enterprise is held as quote needed in `pricing.json` to stay identical to other plugins in this marketplace.
- **Microsoft Learn wins.** Ground product, limit, licensing and deprecation statements in Learn (Microsoft Learn MCP server when available) and Microsoft's pricing pages, and cite the URL. When community advice differs, follow Learn and say so.
- **Watch deprecations and previews.** The table in `references/product-facts.md` lists what not to design on. Never plan production on a preview feature.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Use Contoso, `https://contoso.crm.dynamics.com`, `<envUrl>` and fictional phone numbers; never real tenant, environment or number details.
- **Style.** Plain direct sentences, no emoji, no em or en dashes, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes prices or licensing, update `skills/licensing-estimate/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/product-facts.md` together. The validator checks that any key shared with another plugin's `pricing.json` has the same price and unit.
- Re-read the [Customer Service deprecations page](https://learn.microsoft.com/dynamics365/customer-service/implement/deprecations-customer-service) at each release wave and update the deprecation table.
- When an official plugin ships a new version, re-run the evals in `evals/d365-customer-service-architect/` before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
