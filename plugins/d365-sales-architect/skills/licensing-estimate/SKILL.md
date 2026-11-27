---
name: licensing-estimate
description: "Estimate and explain Dynamics 365 Sales licensing for a design: Sales Professional, Enterprise, Premium and Relationship Sales seats per persona, Team Members and Power Apps for light users, LinkedIn Sales Navigator, Copilot Credits for the Sales Qualification Agent, Sales MCP tools and custom agents, included credits, and a side-by-side cost of a custom Power Apps build. Uses a bundled calculator with Microsoft Learn prices and the labelled US list prices from Microsoft's Sales pricing page (a customer quote always overrides them), and says quote needed everywhere else. Checks the rules that change the bill: one app per license, Enterprise monthly capacity for sequences and scoring, Team Members limits, restricted tables, Sales agent data access, in-context Power Automate. WHEN: how much will Dynamics 365 Sales cost, Sales licensing estimate, Professional vs Enterprise cost, is Sales Premium worth it, Team Members or Power Apps for support staff, Copilot Credits for sales agents, cost of Sales vs custom Power Apps, check a Dynamics 365 quote."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Estimate Dynamics 365 Sales licensing

Turn the persona table from `solution-fit` into an estimate the customer can check. Three rules come first:

1. **Never quote a price from memory.** Run `scripts/calc_sales_licensing.py`. It reads `scripts/pricing.json`, which records the date checked and a source for each figure. If the date is more than three months old, re-check the sources first.
2. **Sales seats use US list prices from Microsoft's Sales pricing page.** `pricing.json` holds Sales Professional ($65), Sales Enterprise ($105) and Sales Premium ($150) per user per month, paid yearly. Microsoft Learn does not publish them, and the pricing page says they may not reflect the actual list price in every currency, country or region, so label them as US list prices in the output and say the customer's quote overrides them. The customer's quote always wins: pass it with `--price key=value`.
3. **Never fill a price nobody published.** Team Members, Relationship Sales, LinkedIn Sales Navigator, Customer Insights and Teams Phone come from the customer's quote. Microsoft 365 Copilot ($30 per user per month) and the Copilot Studio capacity pack ($200 per month) use US list prices from Microsoft's pricing pages until a quote overrides them. If you do not have them, the estimate says so and the total is marked incomplete.

## Steps

1. **Collect the inputs** from the assessment (A2, B3, B4, D4, D5, E1) or ask:
   - per persona: named users, proposed license, how many hold Microsoft 365 Copilot, and needs (forecasting, sequences, predictive scoring, conversation intelligence, relationship insights from Exchange, Sales agent access, LinkedIn, goal management, writing sales records);
   - volumes: sequence-connected records and predictively scored records per month;
   - agents: runs per month and what a run does (generative answers, agent actions, Text and generative AI tools responses, agent flow actions, reasoning tokens), and the share of interactive use by Microsoft 365 Copilot users;
   - whether to compare with a custom Power Apps build.
   Anything unknown becomes an open item in the assessment. Run with a labelled assumption only if the user agrees.
2. **Write a scenario file.** `python3 scripts/calc_sales_licensing.py --example` prints the format and the allowed license and need keys.
3. **Run it:** `python3 scripts/calc_sales_licensing.py scenario.json`, adding `--price d365_sales_enterprise=<quote>` and similar for each quoted line, and `--json` for machine-readable output.
4. **Apply the rules the calculator cannot know** (see `../../references/sales-licensing-facts.md`) and state each result:
   - Do any Power Apps or Team Members users actually create and update opportunities, quotes or goals? They need a Sales license.
   - Do flows run outside the Sales app's context (for example ERP sync jobs unrelated to Sales data sources)? They need standalone Power Automate licensing.
   - Will plug-ins or real-time workflows be added to tables used by Power Apps-licensed apps? That changes those users' license needs.
   - Is anyone using a pooled account or integration user to avoid seats? That is multiplexing and does not reduce licensing; point to the Licensing Guide.
   - Agents: autonomous runs (the Sales Qualification Agent working leads, event-triggered agents) are billed even for Microsoft 365 Copilot users. Included credits do not carry over and must be allocated to the Sales environment.
   - Agent credit counts per run are assumptions until measured. Recommend a pilot with the consumption report in the Power Platform admin center before committing a budget; credit spend for knowledge work is hard to forecast (a point Jukka Niiranen makes about the move to consumption billing, credited in `../../references/community-credits.md`).
5. **Present the result** and write it into the assessment under E1, with the scenario file beside it so anyone can rerun it.

## Output format

1. One sentence: the monthly and annual total of priced lines, whether it is complete, and that it is an estimate.
2. The calculator's table.
3. **Choices that drive the number:** license per persona and why, agents and credits, custom build comparison if run.
4. **Licensing rules checked:** the calculator's checks plus the rules in step 4.
5. **Check before sharing:** missing prices and who supplies them, assumptions, the US list price label on Sales seats.
6. **Sources:** "Prices checked on <date>" with the URLs from `pricing.json`, and the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544) for terms.

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."

## When licensing is ambiguous

Some questions depend on contract terms that Learn only summarizes: whether the Enterprise monthly capacity is per tenant, what Team Members may update, custom apps used by Dynamics 365 users, Relationship Sales editions. Say what Learn states, link the Licensing Guide, and record an open item for the licensing partner or Microsoft account team. Do not resolve it with a guess.
