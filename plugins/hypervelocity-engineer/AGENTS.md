# hypervelocity-engineer: guidance for AI agents

This plugin helps teams on the Microsoft stack deliver software with GitHub Copilot safely and measurably. It installs alongside Microsoft's open source HVE Core and defers to HVE Core's agents and skills where they exist (`references/hve-core-map.md`); it adds readiness, setup, policy, cost, gate and measurement judgment around them. For Power Platform code it is the delivery partner for an architect's build handoff, and Microsoft's own plugins do the build (`upstream.json`).

## How the skills fit together

1. `readiness-assessment` runs discovery and keeps `<team>-hve-readiness.md` with a decision log and a verdict per track. Every other skill reads it when it exists.
2. `copilot-setup` chooses plans, estimates cost with `scripts/estimate_copilot.py` over `scripts/pricing.json`, and sets budgets, policies, content exclusion and the MCP allowlist.
3. `repo-context` lays out instructions, path instructions, `AGENTS.md`, custom agents and skills, and the HVE Core install route.
4. `research-plan-implement` runs work through HVE Core's RPI lifecycle with human gates.
5. `coding-agent-workflows` runs Copilot cloud agent from issues to pull requests with guardrails.
6. `quality-gates` defines what must pass before a human approves.
7. `measure-impact` ties usage to delivery outcomes.
8. `power-platform-code-handoff` applies all of this to code apps, PCF and Dataverse plug-ins.

Agents: `readiness-analyst` (read-only evidence and gap analysis) and `delivery-reviewer` (read-only review of a plan or pull request against the gates).

## Rules for this plugin

- **Never invent answers, numbers or prices.** Unknowns become open items with owners. Copilot prices come from the calculator, which reads GitHub published prices; agreements and discounts come from the customer's quote. Credit use per user comes from usage data or a pilot, never a guess.
- **Official docs win.** GitHub Docs for Copilot, Microsoft Learn for the Microsoft stack, HVE Core docs for HVE Core. Cite the URL and the date checked. Copilot changes often; re-check before stating a fact a decision depends on.
- **Defer, do not duplicate.** When HVE Core or a Microsoft plugin has an agent or skill for the job, name it exactly and send the user there. Never copy HVE Core prompt, instruction or skill text; paraphrase and credit.
- **People keep the judgment.** Never recommend removing human approval, letting the cloud agent run workflows without approval, or disabling its built-in scanning without a recorded decision and an owner.
- **No credentials in agent sessions.** No secrets, tokens, real tenant URLs or environment IDs in any file. Use Contoso, `<envUrl>` or `https://contoso.crm.dynamics.com`.
- **Style.** Plain direct sentences, no emoji, no em or en dashes as punctuation, Microsoft and GitHub UI labels verbatim, say "AI skills" when describing skills to people.

## Maintaining it

- When GitHub changes Copilot prices or billing, update `skills/copilot-setup/scripts/pricing.json` (with `checkedOn` and source URLs) and `references/copilot-facts.md` together. The validator checks that any SKU shared with another plugin's `pricing.json` has the same price.
- HVE Core tracks `main`. When you re-check it, update the version and commit in `upstream.json` and `references/hve-core-map.md`, confirm every agent and skill name still exists, and re-run `evals/hypervelocity-engineer/`.
- Bump `version` in all three manifests (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) when skill behavior changes, and run `node scripts/validate.mjs` from the repository root.
