---
name: estimate-licensing
description: "Estimate licensing for an AI governance program from Microsoft published prices only: Microsoft Agent 365 per user by role group (owners, makers, sponsors, admins, users of managed agents), Microsoft 365 E7 versus E5 plus Microsoft 365 Copilot plus Agent 365 (with the customer's quoted E5 price and the $30 Microsoft 365 Copilot list price, which a quote overrides), Copilot Credits pay-as-you-go, and metered items (Purview pay-as-you-go for non-Microsoft 365 AI, Defender for AI Services, Security Copilot SCUs) as quote needed. Checks the rules a calculator cannot guess: per user not per agent, eligible base, Entra ID P1 for Conditional Access for agents, core versus premium capabilities, the July 1, 2026 Defender change, Restricted SharePoint Search retirement. WHEN: Agent 365 cost, Agent 365 licensing, E7 versus E5, how much does AI governance cost, who needs an Agent 365 license, licensing for agent security, DSPM for AI licensing, Purview pay-as-you-go for AI, Defender for AI cost."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Estimate AI governance licensing

Read `../../references/licensing-facts.md` first. Use the calculator; never quote a price from memory. Microsoft publishes Agent 365, Microsoft 365 E7 and Microsoft 365 Copilot ($30 per user per month, paid yearly) prices; most other figures (E5, Entra ID P1 and P2, metered Azure services) need the customer's quote.

## Steps

1. **Collect inputs** from the assessment (B4 licenses held, A1 roles, B1 agents): user groups by role, how many already hold Agent 365 or E7, whether each group has an eligible base, whether Conditional Access for agents is in scope and Entra ID P1 is confirmed, the Copilot Credit volume if Copilot Studio agents are in scope, and which metered services are planned.
2. **Do not decide who is licensed.** For each role group, record the customer's decision (`license_agent_365`: true, false, or null for undecided). Microsoft recommends licenses for users who interact with, own, manage or sponsor managed agents, and Entra requires one per user for Entra security features on agents; present that, then let the customer decide.
3. **Run the calculator**:

   ```bash
   python3 scripts/calc_licensing.py --example > scenario.json   # edit with real inputs
   python3 scripts/calc_licensing.py scenario.json
   python3 scripts/calc_licensing.py scenario.json --price m365_e5=NN   # add --price m365_copilot=NN only to override the list price with a quote
   python3 scripts/calc_licensing.py --prices                     # keys, prices, sources
   ```

   Pass quoted prices with `--price`; the output marks them "customer quote".
4. **Check `checkedOn`** in `scripts/pricing.json`. Older than 90 days: say so at the top and re-check the sources.
5. **Walk the rules** in `licensing-facts.md` and state for this scenario whether each applies.
6. **Present** monthly and annual known totals, clearly marked partial when items need a quote, plus the quote-needed list, flags and notes.

## Explain these clearly

- Agents do not need their own licenses at general availability; users do. Do not multiply by agent count.
- Many controls are core (registry, admin actions, tools control, audit and eDiscovery of agent interactions). Premium capabilities (third-party insights, Agent Map, management rules, policy templates, DLP and labels for agents, Conditional Access for agents, Defender agent protection) need Agent 365. Map the customer's requirements to that split before discussing totals.
- Since July 1, 2026, Defender agent security for Copilot Studio and Foundry agents needs Agent 365; the old Defender for Cloud Apps or Defender for Cloud licenses no longer cover it.
- DLP that blocks labeled files from Copilot needs E5 class licensing; prompt DLP is available to all Copilot users.
- Oversharing features in SharePoint Advanced Management come with Microsoft 365 Copilot licenses.

## Output

The calculator table, rule checks, quote-needed list and sources, ending with: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget." Do not give contractual advice; point to the Product Terms and the customer's licensing partner for edge cases.
