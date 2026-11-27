---
name: licensing-estimate
description: "Estimate and explain Dynamics 365 Field Service licensing: Field Service versus Field Service Contractor versus attach licenses per user group, the Resource Scheduling Optimization add-in per optimized resource, Copilot Credits for the Scheduling Operations Agent and other agents, Azure costs for Connected Field Service, and a license-only comparison with a Power Apps custom build. Uses a bundled calculator over Microsoft published prices with the date checked, and marks every line Microsoft does not price as needing the customer's quote; it never guesses. Applies the rules a calculator cannot see (no Team Members app for Field Service, contractors as B2B guests, integration users, managed environments, Dataverse MCP charges, multiplexing). WHEN: how much does Field Service cost, Field Service licensing, contractor license, RSO price, Resource Scheduling Optimization cost, Scheduling Operations Agent cost, Copilot Credits for Field Service, Field Service vs Power Apps cost, attach license, license the dispatchers."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Field Service licensing estimate

Turn the design into an estimate the customer can check. Two rules come before anything else:

1. **Never quote a price from memory.** Run `scripts/calc_licensing.py`. It reads `scripts/pricing.json`, which holds US list prices from Microsoft's pricing pages and Learn with the date checked and a source URL for each. If the date is more than three months old, re-check the sources and update the file (and `../../references/licensing-facts.md`) first.
2. **Never fill a price Microsoft does not publish.** The attach price, the Copilot Studio capacity pack, negotiated prices and Azure consumption come from the customer's quote or the Azure pricing calculator. Pass them with `--price key=value`. Until then the calculator marks those lines **needs quote** and labels the total incomplete.

Published on 2026-11-27: Field Service $105 per user per month paid yearly, Field Service Contractor $50 per user per month paid yearly, Resource Scheduling Optimization $30 per optimized resource per month paid yearly, Copilot Credits $0.01 each pay-as-you-go, Power Apps Premium $20 per user per month. Run `python3 scripts/calc_licensing.py --prices` for the current table.

## Steps

1. **Collect the inputs** from the assessment (A2, B3, D4, E1, E3) or ask:
   - user groups and who uses the Field Service app: technicians, dispatchers, service managers, back office, contractors; which of them already hold a qualifying Dynamics 365 base license (attach candidates);
   - technicians in Resource Scheduling Optimization scopes;
   - agents: the Scheduling Operations Agent (credits depend on resources per optimization; measure in a pilot), other agents with conversations per month and what each conversation does, and what share comes from Microsoft 365 Copilot licensed users acting interactively;
   - whether Connected Field Service is in scope;
   - whether the customer wants a license-only comparison with a Power Apps custom build.
   Anything unknown becomes an open item. Run with a stated assumption only if the user agrees, and label it.
2. **Write a scenario file.** `python3 scripts/calc_licensing.py --example` prints the format. License values: `field_service`, `field_service_contractor`, `field_service_attach`.
3. **Run it:** `python3 scripts/calc_licensing.py scenario.json`, adding `--price d365_field_service_attach=<quote>`, `--price copilot_studio_pack=<quote>` or `--price azure_consumption=<estimate>` when you have them, and `--json` for machine-readable output.
4. **Apply the rules** in `../../references/licensing-facts.md` and state each result:
   - Field Service has no Team Members app: every technician and dispatcher using the app needs Field Service or Field Service Contractor. Check people who only raise requests (call center, customers on a portal) against the Licensing Guide instead of assuming.
   - Contractors: is the Contractor subset enough for their tasks? Are they B2B guests, and is guest sign-in in the mobile app planned?
   - Resource Scheduling Optimization counts optimized resources, not dispatchers.
   - Agents: Copilot in Field Service is included; the Scheduling Operations Agent and other agents consume Copilot Credits; prepaid packs are used before pay-as-you-go. Dataverse MCP tool calls from agents built outside Copilot Studio are charged unless the user has qualifying Dynamics 365 Premium or Microsoft 365 Copilot licenses.
   - Integrations: in the Project Operations integration with Finance and Supply Chain Management, only the installing user needs a Project Operations license, but anyone managing project tasks needs one. In the Supply Chain integration, users only need a license for the app they use.
   - Managed environments: Field Service qualifies as a premium license.
   - Multiplexing: routing work through shared accounts or custom apps does not reduce licensing.
   - Retired products: do not price Dynamics 365 Guides or Remote Assist (not available after December 31, 2026).
5. **Present the result** (format below), write it into the assessment under E1, and keep the scenario file next to it so anyone can rerun it.

## Output format

1. One sentence: the monthly and annual total of priced lines, that it is an estimate, and whether it is incomplete.
2. The calculator's table, including the **Price status** column.
3. **Choices that drive the number:** full versus Contractor versus attach per group; Resource Scheduling Optimization scope; packs versus pay-as-you-go for credits.
4. **Rules checked** with results.
5. **Needs a quote:** every line marked needs quote, and who supplies it (licensing partner, Microsoft account team, Azure owner).
6. **Sources:** "List prices from Microsoft's pricing pages and Microsoft Learn, checked on <date>", with the URLs from the calculator output, and the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544) for contract terms.

Always add: "List prices exclude enterprise agreements, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."

## When licensing is ambiguous

Use rights for custom apps over Field Service tables, multiplexing, government clouds and attach eligibility are decided by the Licensing Guide and the contract, not by Learn. Say what Learn states, link the guide, and record an open item for the licensing partner. Do not resolve it with a guess. For a focused second pass, hand the scenario to the `licensing-analyst` agent.
