---
name: estimate-licensing
description: "Estimate and explain Power Platform licensing and capacity for a solution: Power Apps Premium versus pay-as-you-go per user group, Power Automate Premium, Process and Hosted Process, Copilot Studio Copilot Credits (packs versus pay-as-you-go, Microsoft 365 Copilot inclusion), Dataverse database, file and log capacity, and the rules that change the bill (Microsoft 365 seeded rights, in-context flows, owner versus runner license, managed environments, multiplexing, deprecated plans). Uses a bundled calculator over Microsoft Learn list prices so every figure is reproducible, and refuses to invent prices Learn does not publish. WHEN: how much will this cost, Power Apps licensing, Power Automate licensing, Copilot Studio cost, Copilot Credits estimate, do users need premium licenses, per user or pay-as-you-go, Dataverse capacity, will we run out of storage, license this flow, managed environment licensing."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Estimate Power Platform licensing

Turn the solution design into a licensing estimate the customer can check. Two rules come before anything else:

1. **Never quote a price from memory.** Run `scripts/calc_licensing.py`. It reads `scripts/pricing.json`, which holds US list prices from Microsoft Learn with the date checked and a source URL for each. If the date is more than three months old, re-check the sources (use the Microsoft Learn MCP tools if available) and update the file first.
2. **Never fill a price Learn does not publish.** Dataverse capacity add-on prices and any negotiated price come from the customer's quote. The Copilot Studio capacity pack uses its US list price ($200 per month) from Microsoft's pricing page until a quote overrides it. Pass them with `--price key=value`. If you do not have them, the estimate says so.

For Power Pages sites, use the `pp-licensing` skill in the `power-pages-architect` plugin, which has a dedicated calculator, and add its result as a line.

## Steps

1. **Collect the inputs** from the assessment file (sections A2, B3, B4, C1, C3) or ask for them:
   - user groups: how many people need access, how many are active in a month, how many apps each uses, how many already hold Power Apps Premium or a qualifying Dynamics 365 license;
   - automation: makers or owners who need Power Automate Premium, unattended bots, business-critical flows that should carry a Process license;
   - agents: conversations per month and what a typical conversation does (classic answers, generative answers, actions, tenant graph grounding, agent flow actions, reasoning tokens), and what share of usage comes from Microsoft 365 Copilot licensed users acting interactively;
   - Dataverse: expected database, file and log GB, and the tenant default capacity from the Power Platform admin center.
   Anything the customer does not know goes into the assessment as an open item. Run the estimate with a stated assumption only if the user agrees, and label it.
2. **Write a scenario file.** `python3 scripts/calc_licensing.py --example` prints the format.
3. **Run it:** `python3 scripts/calc_licensing.py scenario.json` (add `--price copilot_studio_pack=<quote>` when you have a quote, `--json` for machine-readable output).
4. **Apply the rules** in `../../references/licensing-facts.md` that the calculator cannot know. Check each one and state the result:
   - Do any users rely only on Microsoft 365 seeded rights while the design uses Dataverse, premium or custom connectors? They need premium licensing.
   - Are there flows that run outside the app's context (scheduled jobs, data quality, integrations)? They need Power Automate Premium for the owner or a Process license.
   - Are there instant flows with premium connectors? Every runner needs a license, or the flow needs a Process license.
   - Will the target environments be managed environments? Every active user then needs a qualifying premium license, even for standard apps; unlicensed users are blocked from opening apps from February 2027.
   - Does the design route many people through one account, connection or intermediate app? That is multiplexing and does not reduce licensing.
   - Does the design rely on Power Apps per app (end of sale to new customers in some channels since January 2, 2026), Dataverse for Teams (deprecated) or unmanaged developer environments (suspended from December 15, 2026)? Replace them.
   - Agents: interactive use by Microsoft 365 Copilot licensed users under their own identity is included; autonomous runs are billed. Reasoning models add a token meter on every model call. Prepaid capacity is enforced at 125 percent; link a pay-as-you-go plan as overflow for agents that must not stop.
5. **Present the result** (format below) and write it into the assessment file under C3, with the scenario file next to it so anyone can rerun it.

## Output format

1. One sentence: the monthly and annual list-price total, and that it is an estimate.
2. The calculator's table.
3. **Choices that drive the number:** for each user group, why per user or pay-as-you-go; for agents, packs versus pay-as-you-go; for capacity, accruals versus need.
4. **Rules checked:** each rule above with its result.
5. **Check before sharing:** the calculator's flags, plus any price that came from an assumption or is missing.
6. **Sources:** "List prices from Microsoft Learn, checked on <date>", with the Learn URLs from `pricing.json`, and a pointer to the [Power Platform Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2085130) for contract terms.

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."

## When licensing is ambiguous

Licensing questions often depend on contract terms that Learn summarizes but does not decide (for example multiplexing edge cases, Dynamics 365 use rights for custom apps, or government clouds). Say what Learn states, link the Licensing Guide section, and record an open item for the customer's licensing partner or Microsoft account team. Do not resolve it with a guess.
