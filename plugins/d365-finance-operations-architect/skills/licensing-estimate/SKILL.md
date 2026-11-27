---
name: licensing-estimate
description: "Estimate and explain Dynamics 365 finance and operations licensing: one base license per user plus attach licenses (Finance, Supply Chain Management, Commerce, Project Operations), Premium editions, Team Members and Operations - Activity for light users, Commerce tenant add-ons, Power Platform Requests and the AOS compute they buy in unified environments, operations database capacity, and Copilot Credits for agents on the Dynamics 365 ERP MCP server. Uses a bundled calculator with the US list prices from Microsoft's product pricing pages (Finance, Supply Chain Management, Commerce, Premium editions, Project Operations), labelled as informational and always overridden by the customer's quote; attach, Team Members, Operations - Activity and capacity add-on prices come only from the quote. Checks the rules a calculator cannot see (security roles drive the license, custom roles, multiplexing, validation in production, System agent role). WHEN: how much will Dynamics 365 Finance cost, base and attach licenses, do warehouse workers need a full license, Team Members or Activity, Premium or standard, PPR and AOS capacity, operations storage, ERP MCP Copilot Credits, license validation, check a Dynamics 365 quote."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Finance and operations licensing estimate

Turn the persona list into an estimate the customer can check. Three rules come first:

1. **Never quote a price from memory.** Run `scripts/calc_fo_licensing.py`. It reads `scripts/pricing.json`, which records the date checked and a source URL for every figure. If the date is more than three months old, re-check the sources and update the file first.
2. **Base licenses use the pricing page list prices; the quote overrides them.** Learn publishes no finance and operations list prices, but Microsoft's product pricing pages show US figures for Finance ($210), Finance Premium ($300), Supply Chain Management ($210), Supply Chain Management Premium ($300), Commerce ($210), the Commerce add-ons and Project Operations ($135), and `pricing.json` holds them. The calculator uses them by default and marks those lines "pricing page reference": say they are informational US list prices and that the customer's quote, passed with `--price key=value`, overrides them. Nothing is published for attach licenses, Team Members, Operations - Activity, PPR packs or capacity add-ons: those stay "price from quote" and the total stays incomplete until the quote arrives.
3. **Roles decide the license.** The license a user needs follows from the security roles assigned, not from what they do. An estimate built on personas is only as good as the role design behind it.

The facts and sources are in `../../references/licensing-facts.md`.

## Steps

1. **Collect the inputs** from the assessment (A3, B1, C1, D5) or ask for them:
   - personas with user counts and the source of each count;
   - the apps each persona needs (`finance`, `supply_chain`, `commerce`, `project_operations`), and whether a Premium edition is wanted;
   - who is light: approvers, requesters and readers (`team_members`), warehouse and shop floor workers or other activity roles (`operations_activity`);
   - licenses already owned (`already_licensed` per persona);
   - Commerce e-commerce or headless add-ons;
   - capacity: expected operations database GB, the tenant default from the Power Platform admin center, PPR add-on packs;
   - agents: tool calls per month to the Dynamics 365 ERP MCP server, the client (Copilot Studio or other), the share of use by Premium users and by Microsoft 365 Copilot users under their own identity.
   Unknowns go into the assessment as open items. Run with a labelled assumption only if the user agrees.
2. **Write a scenario file.** `python3 scripts/calc_fo_licensing.py --example` prints the format. Set `"base"` on a persona when the licensing partner has confirmed which app is the base.
3. **Run it:** `python3 scripts/calc_fo_licensing.py scenario.json --price d365_finance=NNN --price d365_supply_chain_attach=NNN` with figures from the quote. Add `--use-pricing-page` only for an early order of magnitude, and say so. `--json` gives machine-readable output.
4. **Check the rules** the calculator cannot know, and state the result of each:
   - Custom security roles: run **System administration** > **Security** > **Security governance** > **License usage summary** and the **Role license matrix** in the Power Platform admin center. Which privileges are **Not Entitled** for the intended license? Could a role change avoid an attach license?
   - Light users: does any Team Members or Operations - Activity persona hold a write privilege outside that tier?
   - Validation: per-user license validation applies to production sign-in; check when it reaches the customer's tenant with their licensing partner.
   - Multiplexing: a portal, Power App, integration or shared account that exposes finance and operations data to people without a license does not reduce licensing. Map the data flows first (credit: Alex Meyer, see community credits).
   - Agents: agent identities need no user license when assigned the **System agent** role and built in Copilot Studio or connected through the ERP MCP server; people who chat with an agent need their own license.
   - Capacity: Dataverse and Operations database capacity are one pool; sandboxes and copies draw from it. Migrated LCS slots are not returned.
   - Minimum purchase: Learn's elastic compute example labels 20 user licenses as the minimum; confirm in the Licensing Guide.
5. **Present the result** and write it into the assessment under A3 and C1, with the scenario file next to it so anyone can rerun it.

## What the calculator computes

| Output | Rule | Source |
|---|---|---|
| Base and attach per persona | One base per user (the highest value app; by quoted price, else by edition rank), attach for every further app | [Stay compliant](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement) |
| Power Platform Requests | 500,000 per tenant + 5,000 per assigned user license + 50,000 per add-on pack; shown with base licenses only and with all user licenses, because Learn doesn't list which licenses accrue | [Elastic compute](https://learn.microsoft.com/power-platform/admin/unified-experience/elastic-compute) |
| AOS ceiling | floor(PPR / 650,000), at least 2 and at most 80 per sandbox or production environment; UDE has 1 | Same |
| Operations database accrual | 4 GB per base user license, plus the tenant default you enter | [Storage capacity](https://learn.microsoft.com/power-platform/admin/finance-operations-storage-capacity) |
| ERP MCP Copilot Credits | Copilot Studio: Agent Action (5 credits) per tool call, Microsoft 365 Copilot share excluded. Other clients: 0.1 credits per tool call, Premium share exempt, plus the client's token charges. Pay-as-you-go $0.01 per credit | [MCP licensing](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp#licensing), [meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) |

## Output format

1. One sentence: the monthly and annual total of priced lines, whether it is complete, and that it is an estimate.
2. The calculator's tables.
3. **Choices that drive the number:** base choice per multi-app persona, light license candidates, Premium versus standard, agent client choice.
4. **Rules checked:** each rule above with its result.
5. **Check before sharing:** the calculator's flags, every quote-needed price, and every pricing page reference figure.
6. **Sources:** "Checked on <date>", the Learn and pricing page URLs from `pricing.json`, and the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544) for contract terms.

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Reference figures from Microsoft's pricing pages are informational. Confirm with your Microsoft licensing partner before you budget."

For Power Apps, Power Automate, Copilot Studio features beyond MCP tool calls, and Dataverse capacity, run the `estimate-licensing` skill in the `power-platform-architect` plugin and add its total as a line.

## When licensing is ambiguous

Qualifying base offers, minimums, device licenses, government clouds and multiplexing edge cases depend on the Licensing Guide and the customer's agreement. Say what Learn states, link the Licensing Guide, and record an open item for the licensing partner. Do not resolve it with a guess.
