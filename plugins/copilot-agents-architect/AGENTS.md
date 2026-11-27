# copilot-agents-architect: guidance for AI agents

This plugin helps people decide how to use Microsoft 365 Copilot and the agents built for it: use it as is, extend it, or build in Copilot Studio, and what that costs, how it is grounded, released and adopted. It is low code first. It does not build. Microsoft's official plugins build (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-agents-assessment.md` with a decision log. Every other skill reads it when it exists.
2. `extend-or-build` picks the lowest rung per use case and, for Copilot Studio, the harness.
3. `declarative-agent-design` or `copilot-studio-agent-design` designs the agent.
4. `knowledge-and-grounding` maps sources, owners, permissions and Work IQ.
5. `copilot-credits-estimate` prices it with `scripts/calc_copilot_credits.py` over `scripts/pricing.json`.
6. `agent-alm` designs environments, packaging, gates and releases.
7. `adoption-plan` plans the change.
8. `architecture-decision-record` records the expensive decisions.
9. `build-handoff` writes briefs for Microsoft's plugins.

Agents: `agent-design-reviewer` (read-only second opinion) and `licensing-analyst` (calculator plus rule checks).

## Hand offs to other plugins

- Governance, security, Responsible AI, data residency and audit depth: `ai-governance-architect`. Record the requirement and the risk; do not sign it off here.
- Pro-code agents with custom models, orchestration or hosting: `foundry-agents-architect`.
- Power Platform environments, data policies, Dataverse capacity, Power Apps and Power Automate licensing: `power-platform-architect`.
- Delivery workflow when the build is in code (pro-code agent projects, MCP servers, custom connectors, Azure code): `hypervelocity-engineer`, alongside the Microsoft plugin that builds it.

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labelled.
- **Never quote a rate or price from memory.** Use the calculator. The capacity pack ($200 per month) and Microsoft 365 Copilot ($30 per user per month enterprise, $21 Business) are US list prices from Microsoft's pricing pages in `pricing.json`; the prepurchase plan and any negotiated price come from the customer's quote, which always overrides a list price. Microsoft Copilot harness and Work IQ consumption come from Microsoft's estimators, labelled.
- **Microsoft Learn wins.** Ground product, status, limit and licensing statements in Learn (Microsoft Learn MCP server when available) and cite the URL and date. Flag preview features. When community advice differs, follow Learn and say so.
- **Low code first.** Each rung above the one below needs a named requirement.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Contoso, `<tenantId>`, `<envUrl>`; never real tenant or environment identifiers.
- **Style.** Plain direct sentences, no emoji, no em or en dashes, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When Microsoft changes rates, prices or inclusions, update `skills/copilot-credits-estimate/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/licensing-facts.md` together. The validator checks that any key shared with another plugin's `pricing.json` has the same price and unit (`copilot_credit_payg`, `copilot_studio_pack`, `m365_copilot`, `m365_business_standard_with_copilot`, `m365_business_premium_with_copilot`).
- Re-check the status table in `references/platform-facts.md` when Copilot Studio or Microsoft 365 Copilot release notes move a feature from preview to GA.
- When an official plugin ships a new version, re-run the evals in `evals/copilot-agents-architect/` before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
