---
name: licensing-estimate
description: "Estimate and explain Dynamics 365 Business Central online licensing: Essentials, Premium, Team Member and Device licenses, the free External Accountant allowance, Microsoft 365 read access in Teams, the Premium experience rule per company, Additional Environment Add-ons, database capacity (80 GB default plus per-license accruals) and capacity add-ons, Copilot Credits for the Sales Order Agent, Payables Agent and Expense Agent, and the Power Platform and Power BI lines around Business Central. Uses a bundled calculator over published Microsoft figures so every number is reproducible, separates Learn prices from the informational list prices on Microsoft's pricing page, and asks for the CSP quote where Microsoft publishes no price. WHEN: how much will Business Central cost, Business Central licensing, Essentials or Premium, how many Team Members, device license, do we need more environments, will we run out of storage, database capacity, agent cost, Sales Order Agent credits, Payables Agent cost, license estimate for a quote."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Estimate Business Central licensing

Turn the user and solution design into a licensing estimate the customer and the CSP partner can check. Three rules come before anything else:

1. **Never quote a price from memory.** Run `scripts/calc_bc_licensing.py`. It reads `scripts/pricing.json`, which records the date checked and a source URL for every figure. If the date is more than three months old, re-check the sources (use the Microsoft Learn MCP tools when available) and update the file first.
2. **Keep three kinds of price apart.** Learn prices (Copilot Credits pay-as-you-go, Power Apps Premium, Power Automate Premium) are used directly. Business Central Essentials ($80), Premium ($110) and Team Member ($8) per user per month, paid yearly, and the Copilot Studio capacity pack ($200) are US list prices from Microsoft's pricing pages; the calculator uses them, and Microsoft calls the Business Central figures informational, so label them as list prices and say the CSP quote overrides them. Everything else (Device, Additional Environment Add-on, database capacity, Power BI Pro, and the negotiated user prices) comes from the customer's CSP quote with `--price sku=value`.
3. **Business Central is sold only through CSP partners.** The quote from the partner is the price. Say so in every estimate.

## Steps

1. **Collect the inputs** from the assessment (sections B2, B3, C2, C3, C4, D1, D2) or ask for them:
   - users by license: Premium, Essentials, Team Member, Device (concurrent shared devices, not people), External Accountants, Microsoft 365 readers in Teams;
   - companies and their **Experience** (Essentials or Premium) and how many Essentials users need each one;
   - environments: production and sandbox counts with the reason for each;
   - expected database size in GB (from the source system, or from the admin center **Capacity** page for an existing tenant);
   - agents: Sales Order Agent requests per month and share with sales attachments; Payables Agent invoices per month and lines per invoice; Expense Agent receipts and approval policy expenses;
   - Power Apps, Power Automate and Power BI users around Business Central.
   Anything the customer does not know goes into the assessment as an open item. Run the estimate with a stated assumption only if the user agrees, and label it.
2. **Write a scenario file.** `python3 scripts/calc_bc_licensing.py --example` prints the format.
3. **Run it:** `python3 scripts/calc_bc_licensing.py scenario.json`, adding `--price business_central_premium=<quote>` and the other quoted SKUs when you have them, and `--json` for machine-readable output.
4. **Apply the rules** in `../../references/licensing-facts.md` that the calculator cannot know, and state the result of each:
   - **Premium experience per company.** If a company runs Manufacturing or Service Management, every full user of that company needs Premium; Essentials users cannot sign in to it.
   - **Team Member scope.** Team Members read, approve and update select information. If the role posts documents or journals, it needs Essentials or Premium. The Dynamics 365 Licensing Guide defines the exact scope; cite it, do not paraphrase it as a list of permitted pages.
   - **Device licenses** count concurrent shared devices, and job queue tasks run by device users occupy a device license while they run.
   - **Microsoft 365 readers** see records shared in Teams only, never the web client.
   - **Power BI readers** of Business Central data need a paid Business Central license as well as Power BI rights.
   - **Integrations and agents** use API limits per user; spreading load across users or Microsoft Entra applications must stay within licensing. Record an open item for the licensing partner when an integration user design is unclear.
   - **Power Platform.** The Business Central connector is Premium; Business Central licenses carry some Power Apps and Power Automate use rights whose scope the Power Platform Licensing Guide defines. For apps and flows beyond that, use `estimate-licensing` in the `power-platform-architect` plugin and add its total as a line.
   - **Agent capacity.** Prepaid Copilot Credits are consumed first and are shared with other Microsoft services on the tenant. Allocate capacity to the Power Platform environment linked to the Business Central environment if agents must not starve other workloads. When credits run out, agents stop processing and later work through the backlog, which can burn renewed credits quickly.
5. **Present the result** (format below) and write it into the assessment under D2, with the scenario file next to it so anyone can rerun it.

To check what users hold today in an existing tenant, the **User Details** page (from **Users**, **User Identifier Overview**) lists each user's licenses; Yun Zhu describes it (credited in `../../references/community-credits.md`).

## Output format

1. One sentence: the monthly and annual totals at list and quoted prices, which lines still need the CSP quote, and that it is an estimate, not a quote.
2. The calculator's table.
3. **Choices that drive the number:** edition per company, Team Member versus full users, devices, environments, storage, agent volumes.
4. **Rules checked:** each rule above with its result.
5. **Check before sharing:** the calculator's flags, every price still marked "quote needed", and any input that came from an assumption.
6. **Sources:** "Prices checked on <date>", the Learn URLs from `pricing.json`, Microsoft's Business Central pricing page with its informational caveat, and the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544) for contract terms.

Always add: "Business Central is bought through a CSP partner. List and pricing page figures exclude partner pricing, promotions, nonprofit, education, government and negotiated terms. Confirm with your CSP partner before you budget."

## When licensing is ambiguous

Multiplexing through integration users, Team Member scope for a specific role, Power Platform use rights and cross-tenant scenarios depend on contract terms that Learn summarizes but does not decide. Say what Learn states, link the Licensing Guide, and record an open item for the CSP partner or Microsoft account team. Do not resolve it with a guess.
