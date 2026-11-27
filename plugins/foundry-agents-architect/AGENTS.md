# foundry-agents-architect: guidance for AI agents

This plugin helps people decide how to build pro-code AI apps and agents on Microsoft Foundry, what they will cost, and how to run them safely. It does not build. Microsoft's `azure-skills` plugins build (see `references/official-plugin-map.md` and `upstream.json`).

## How the skills fit together

1. `assessment-interview` runs discovery and keeps `<customer>-foundry-assessment.md` with a decision log. Every other skill reads that file when it exists.
2. `model-selection`, `foundry-infrastructure`, `retrieval-design` and `agent-design` produce the design.
3. `evaluation-plan`, `responsible-ai-controls` and `observability-and-operations` define how quality, safety, operations and CI/CD work.
4. `cost-estimate` structures costs with `scripts/estimate_cost.py` over `scripts/pricing.json` and flags every line that needs a calculator run or a quote.
5. `architecture-decision-record` records the load-bearing decisions.
6. `build-handoff` writes briefs for Microsoft's skills.

Agents: `architecture-reviewer` (read-only second opinion) and `evaluation-analyst` (judges evaluation and red teaming results against the plan).

`references/ai-103-coverage.md` maps the public AI-103 study guide areas to these skills as a coverage checklist.

## Rules for this plugin

- **Never invent the customer's answers.** Unknowns become open items with an owner and date. Assumptions are labelled.
- **Never quote a rate from memory.** Foundry rates vary by region, currency, deployment type and agreement. Use the script; rates come from the Azure pricing calculator or a quote.
- **Microsoft Learn wins, and it changes monthly.** Check status (GA or preview), limits, regions and dates on Learn (Microsoft Learn MCP server when available) and cite the URL and date. `references/foundry-facts.md` is a dated starting point, not a substitute.
- **Hand off to the specialist plugins in this marketplace.** AI governance depth (Agent 365, Entra Agent ID, Purview, responsible AI policy) goes to `ai-governance-architect`; low-code agents to `copilot-agents-architect`; Fabric data to `fabric-powerbi-architect`; the delivery workflow for code the team writes (hosted agents, apps, Functions, infrastructure as code) to `hypervelocity-engineer`, alongside Microsoft's azure-skills that build it.
- **Paraphrase and credit.** Community material is summarized in our own words and credited in `references/community-credits.md`.
- **Placeholders only.** Contoso, `<subscriptionId>`, `<tenantId>`, `https://contoso.services.ai.azure.com`; never real identifiers.
- **Style.** Plain direct sentences, no emoji, no em or en dashes, Microsoft UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- Re-check `references/foundry-facts.md` against Learn at least monthly; Foundry features move between preview and GA often, and dated items (classic agent retirement, workflow designer end, groundedness detection retirement) drive designs.
- When Microsoft publishes a fixed figure worth encoding, add it to `skills/cost-estimate/scripts/pricing.json` with `checkedOn` and a source URL. Keep keys prefixed `foundry_` so they do not collide with other plugins' SKUs; the validator requires identical prices for shared keys.
- When an official plugin ships a new version, re-run the evals in `evals/foundry-agents-architect/` before raising `testedVersion` in `upstream.json`.
- Bump `version` in all three manifests when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
