---
name: copilot-setup
description: "Set up GitHub Copilot for an organization or enterprise: choose plans per group, estimate seats and pooled AI credits from GitHub published prices with a calculator (never from memory), set budgets and the AI credits paid usage policy, decide feature and model policies, configure content exclusion and explain its limits, and govern MCP with the MCP servers in Copilot policy and an allowlist. Notes that premium requests are legacy billing. WHEN: which Copilot plan, Copilot Business or Enterprise, how much will Copilot cost, AI credits, premium requests, Copilot budget, overage, Copilot policies, content exclusion, MCP allowlist, managed settings, enable cloud agent policy, public code matching, seat assignment."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot setup: plans, cost, policies, exclusions and MCP

Facts, prices and policy names are in `../../references/copilot-facts.md` (checked 2026-11-27). Read the section you need before answering, and re-check GitHub Docs when a decision depends on it. If a readiness file exists (`<team>-hve-readiness.md`), read Tracks B and E first and write decisions back to its log.

## 1. Plans per group

Decide per group, not per company:

- **Copilot Business** ($19 per seat, 1,900 pooled credits): the default for organizations.
- **Copilot Enterprise** ($39 per seat, 3,900 pooled credits): requires GitHub Enterprise Cloud. Justify it by credit use or Enterprise features the group needs, not by title.
- **Copilot access**: $0 seat for licensed Enterprise Cloud users or $10 Copilot Standalone, with no included credits. Fits light or occasional users whose usage is metered.
- Copilot is not available on GitHub Enterprise Server. Copilot cloud agent needs GitHub hosted repositories; repositories in Azure DevOps need a different plan of record.

Record the plan per group as a decision with the person who decided.

## 2. Cost estimate (run the calculator)

Never quote a total from memory. Use `scripts/estimate_copilot.py` over `scripts/pricing.json`:

```bash
python3 scripts/estimate_copilot.py --example > scenario.json   # edit it
python3 scripts/estimate_copilot.py scenario.json
python3 scripts/estimate_copilot.py scenario.json --price github_copilot_enterprise=33   # customer's quote
```

It computes seat cost per group, the pooled credit allowance, expected credit use, credits beyond the pool at $0.01 per credit, and what a budget cap would block.

Rules:

- **Credits per active user come from data**, not a guess: the usage metrics API or export for current users, or a two to four week pilot. If you have neither, leave it null; the script marks the estimate INCOMPLETE and says so. Say that in your answer too.
- Credit use depends on model choice (token rates per model at https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing). Do not convert models to multipliers; that was premium request billing.
- **Premium requests are legacy.** They apply only to Pro and Pro+ annual subscribers who stayed on request based billing after June 1, 2026. If a stakeholder brings a premium request spreadsheet for Business or Enterprise, explain the change to AI credits.
- Copilot code review uses GitHub's published average per review (Lite, Balanced, Max) as an estimate; agentic review and cloud agent also use GitHub Actions minutes, which the script does not price. Point to the account's Actions allowance or the invoice.
- Inline completions and next edit suggestions do not consume credits; a $0 budget still leaves them working.
- Agreements and discounts are never published: ask for the quote and pass it with `--price`.

## 3. Budgets and the paid usage policy

- "AI credits paid usage" is **enabled by default**. Decide on purpose: leave it on with budgets, or disable it to stop all spend beyond the pool.
- Budgets in USD at user, cost center, organization or enterprise level. User budgets always hard stop. Enterprise spending limits stop usage only with "Stop usage when budget limit is reached" on.
- Put pilots in their own cost center so their spend is visible.
- Budgets never remove seats; seat assignment is a separate decision (teams, REST API, or identity groups).

## 4. Feature and model policies

Decide and record, per organization or enterprise:

- Which features are on: Copilot cloud agent, Copilot code review (including for members without a license, a sub policy that is off by default), Copilot CLI, Spaces, Spark, third party coding agents.
- Which models are allowed. Stronger models cost more credits; allow them where the work needs them.
- **"Suggestions matching public code"**: allowed or blocked. This is a legal decision; get it from whoever owns IP risk.
- Organization custom instructions (Business and Enterprise): short, cross cutting rules only; they apply on GitHub.com and in code review, not in local clients.
- Audit log: confirm who reviews Copilot and agent events.

## 5. Content exclusion

- Configure at repository, organization or enterprise level for paths Copilot must not read (third party code under restrictive terms, secrets that cannot yet be removed, generated code).
- Say the limits plainly every time: **it is not a security boundary**. Agents can reach files indirectly, third party MCP servers may ignore it, IDE semantic information can leak in, and symlinks and remote filesystems are not covered. Secrets move to a secret store; regulated code that must never reach a model stays out of Copilot enabled repositories.
- Excluded files are also skipped by Copilot code review. If that removes review from a sensitive area, require a human code owner for those paths.

## 6. MCP governance

- Keep **"MCP servers in Copilot"** enabled and restrict it, rather than turning it off and pushing people to unmanaged tools.
- Prefer the **managed settings file** (`managed-settings.json`, generally available, users cannot override, matches by name, URL or `stdio` command). A custom registry with "Restrict MCP access to registry servers" set to "Registry only" is public preview and can be bypassed by editing config files; use it only as a convenience catalog.
- Start the allowlist small: the GitHub MCP server (built in), Microsoft Learn (`https://learn.microsoft.com/api/mcp`), and the Dataverse MCP server for Power Platform teams (which also needs tenant admin consent and the client allowed per environment).
- Review each MCP server's code, publisher and data flow before allowing it, and record who approved it.
- Use `strictKnownMarketplaces` to limit plugin marketplaces to approved sources (for example `microsoft/hve-core`, `microsoft/power-platform-skills`, this marketplace).

## Output

Write a setup section into the readiness file (or `<team>-copilot-setup.md`): plan per group, the calculator output with its date and INCOMPLETE flag if any, budget and policy decisions with owners, exclusions with their stated limits, and the MCP allowlist with approvers. List open items, for example "credits per active user for makers: run a four week pilot, owner, date".
