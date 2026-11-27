---
name: estimate-licensing
description: "Estimate licensing for each solution option across the Microsoft stack: seats (Microsoft 365 and Copilot bundles, Dynamics 365, Business Central, Power Apps, Power Automate, Power BI), capacity (Dataverse, Fabric), Copilot Credits for agents (with the Microsoft 365 Copilot inclusion and autonomous runs), and pay-as-you-go meters. Uses a bundled calculator over Microsoft Learn list prices, takes the customer's quote for every product whose list price Learn does not publish, marks estimates incomplete until quotes arrive, and prices every option, not only the recommended one. WHEN: how much will each option cost, licensing estimate, total cost of licenses, Copilot cost, Dynamics 365 licensing, Business Central licensing, Copilot Credits, compare options by cost, budget for the board, what do we need to buy."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Estimate licensing across the stack

Every option in `select-solution` gets a licensing estimate the board can check. Two rules:

1. **Never quote from memory.** Use `scripts/estimate.py`, which reads `scripts/pricing.json` (US list prices from Microsoft Learn, with the date checked and a source URL per SKU). If the date is more than three months old, re-check the sources and update the file first.
2. **Never fill a price Learn does not publish.** Learn has no list price for Microsoft 365 E3, E5 or Microsoft 365 Copilot for enterprise, most Dynamics 365 apps, Business Central, Power BI Pro or Premium Per User, Fabric capacity, or Azure services. Use the customer's quote (`--price sku=value`). Until then the option shows "needs quotes" and its total covers known lines only. Say this plainly in anything you share. Dynamics 365 Field Service and Project Operations are the exceptions: their list prices come from Microsoft's official pricing pages and are in `pricing.json`.

For a detailed Power Platform estimate (per user versus pay-as-you-go by user group, Dataverse capacity), hand over to the `power-platform-architect` plugin's `estimate-licensing`. For Fabric capacity sizing, to `fabric-powerbi-architect`. For Azure consumption, to Microsoft's `azure-cost` plugin. Bring their results back as lines.

## Steps

1. Read the options from `select-solution` and the estate map. Count only what is **new**: seats or capacity the customer does not already own. Record reused entitlements separately; they are part of the value story.
2. For each option, list lines (SKU and quantity) and agents (conversations per month and what a typical conversation does). `python3 scripts/estimate.py --example` shows the format; `--list` shows every SKU and whether Learn publishes its price.
3. Run `python3 scripts/estimate.py options.json`, adding `--price sku=value` for each quoted price.
4. Check the rules the calculator cannot see, in `../../references/licensing-notes.md`:
   - Microsoft 365 Copilot users acting interactively are not charged Copilot Credits for Copilot Studio agents; autonomous runs are.
   - Work IQ and Dynamics 365 MCP tools consume Copilot Credits unless a license includes them.
   - Dynamics 365 Enterprise licenses can cover Power Platform use in managed environments; Pro licenses only within the licensed app.
   - Business Central readers can use Microsoft 365 access instead of Team Member licenses.
   - Power BI viewers need Pro or Premium Per User below Fabric F64.
   - Managed environments require premium licenses for every active user from February 2027.
   - Bundles with a 300-user cap (Microsoft 365 Business with Copilot) do not fit larger organizations.
5. Write the results into the assessment (Track D2) and keep the options file next to it so anyone can rerun the numbers.

## Output

1. One line per option: known monthly and annual list-price total, and whether it is complete.
2. The calculator's tables.
3. **What drives the difference** between options, in plain words.
4. **Reused entitlements** from the estate map, with what they would cost if bought new where Learn publishes a price.
5. **Missing prices** and who can supply them (licensing partner, Microsoft account team).
6. **Rules checked** with results.
7. **Sources** with the date checked, and links to the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544) and the [Power Platform Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2085130).

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."
