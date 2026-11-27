---
name: copilot-credits-estimate
description: "Estimate the cost of Microsoft 365 Copilot agents and Copilot Studio in Copilot Credits: standard harness feature rates (answers, actions, tenant graph grounding, agent flows, prompt tools, reasoning tokens, voice, computer use), where the Microsoft 365 Copilot inclusion does not apply (autonomous runs, external channels, computer use, the Microsoft Copilot harness), usage billing for the Microsoft Copilot harness and Work IQ, pay-as-you-go versus packs versus the prepurchase plan, the 125 percent enforcement point, Windows 365 for Agents Cloud PCs, and license versus metered break-even. Uses a bundled calculator over Microsoft Learn rates and never invents prices Learn does not publish. WHEN: how much will this agent cost, Copilot Credits estimate, Copilot Studio cost, pay-as-you-go or packs, do Copilot Chat users cost money, Microsoft 365 Copilot license or pay-as-you-go, autonomous agent cost, computer use cost, Work IQ cost, will we run out of credits."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot Credits estimate

Turn an agent design into a monthly credit and cost estimate that anyone can rerun. Two rules come first:

1. **Never quote a rate or price from memory.** Run `scripts/calc_copilot_credits.py`. It reads `scripts/pricing.json`: Microsoft Learn rates and US list prices with the date checked and a source URL for each. If the date is more than three months old, re-check the sources (Microsoft Learn MCP tools when available) and update the file first.
2. **Never fill a price Microsoft does not publish.** `pricing.json` holds the US list prices Microsoft publishes on its pricing pages: the Copilot Studio capacity pack ($200 per month) and Microsoft 365 Copilot ($30 per user per month, paid yearly). The prepurchase plan and negotiated prices come from the customer's quote, passed with `--price key=value`; a quote always overrides a list price. The Microsoft Copilot harness and Work IQ have no published unit rates: use a figure from Microsoft's estimators, supplied by the customer, and label it.

Practical habits credited to Holger Imbery (see `../../references/community-credits.md`): link pay-as-you-go as a backup to packs, remember test chat is free and capacity does not roll over, and cross-check with Microsoft's [agent usage estimator](https://microsoft.github.io/copilot-studio-estimator/).

For Power Apps, Power Automate, Dataverse capacity and Power Pages, use the `power-platform-architect` plugin and add its total as a separate line.

## Steps

1. **Collect inputs** from the assessment (A2, B4, D1 to D3) and the agent design's credit driver list:
   - per agent: harness, interactive or autonomous, channel (Microsoft 365 or external), runs or conversations per month, and per run the count of each feature (classic answers, generative answers, agent actions, tenant graph grounding, agent flow actions, prompt tool responses, reasoning tokens, content pages, computer use steps, voice minutes and tier);
   - the share of interactive runs by Microsoft 365 Copilot licensed users acting as themselves;
   - owned packs, other workloads drawing on the same pool (Copilot Cowork, other agents, Work IQ);
   - Cloud PC hours for computer use;
   - groups where a Microsoft 365 Copilot license might be compared with metered use.
   Unknowns become open items. Run with a labelled assumption only if the user agrees. Sampling ten real requests beats guessing per-run counts.
2. **Write a scenario file.** `python3 scripts/calc_copilot_credits.py --example` prints the format.
3. **Run it:** `python3 scripts/calc_copilot_credits.py scenario.json`, adding `--price copilot_studio_pack=<quote>` or `--price m365_copilot=<quote>` when you have quotes, and `--json` for machine-readable output.
4. **Apply the rules the calculator cannot see** (from `../../references/licensing-facts.md`) and state each result:
   - Copilot Chat users without the license: does the agent use SharePoint, connectors, embedded files or Dataverse? Then usage-based billing must be on, and email, people or Teams knowledge will not work at all for them.
   - Government cloud: usage-based billing is not supported in GCC and GCC High.
   - Agent flows outside **When an agent calls the flow**, and every autonomous trigger: billed at the standard rate.
   - Microsoft Copilot harness: billing starts while building and testing; budget for build and evaluation, not only production. Before makers start, give each environment a credit allocation and clear **Draw from the available capacity in my tenant** where the allocation should be a cap (an environment group rule can enforce it), decide the billing model, and provide a governed place to learn and test ([manage costs for the Microsoft Copilot harness](https://learn.microsoft.com/power-platform/admin/manage-usage-github-copilot-harness)). Daniel Christian's checklist for the new Copilot Studio experience makes the same points and adds a Center of Excellence review before agents grow (credited in `../../references/community-credits.md`).
   - Evaluations and AI review steps in pipelines consume credits.
   - Bring-your-own-model (including Foundry models) bills separately.
   - Shared pool: capacity allocated to Power Platform environments reduces what Cowork and Work IQ can use; spending policies limit, they do not reserve.
   - Enforcement: at 125 percent of prepaid capacity agents can be denied; agent flow enforcement blocks new flow runs only.
5. **Recommend a purchase model** in plain terms: pay-as-you-go while usage is unknown; packs once monthly use is steady and the quote beats $0.01 per credit; prepurchase plan when the customer commits for a year (quote needed); and always a pay-as-you-go overflow for agents that must not stop. Recommend monthly agent limits and alerts.
6. **Save** the scenario file and the output next to the assessment (`estimates/`), and update section D.

## Output format

1. One sentence: billable credits per month, the pay-as-you-go monthly and annual figure, and that it is an estimate.
2. The calculator's tables.
3. **Choices that drive the number:** the two or three features that dominate (often autonomous runs, tenant graph grounding or computer use), and design changes that would lower them.
4. **Rules checked**, each with its result.
5. **Check before sharing:** the calculator's flags, every assumption, every missing quote. If any agent is excluded, say the total is incomplete.
6. **Sources:** "Rates and list prices from Microsoft Learn, checked on <date>", with the URLs from `pricing.json`, and the [Copilot Studio Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2320995) and [Copilot Credits Guide](https://go.microsoft.com/fwlink/?linkid=2368800) for contract terms.

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."

## When it is ambiguous

Contract terms decide edge cases (fair use limits on the license inclusion, voice channel licensing, Dynamics 365 entitlements that include Copilot Studio capacity). Say what Learn states, link the guide, and record an open item for the licensing partner. Do not resolve it with a guess.
