---
name: licensing-estimate
description: "Estimate Dynamics 365 Customer Service and Contact Center licensing per seat group: Customer Service Professional, Enterprise or Premium, Contact Center, Contact Center Digital or Voice, Team Members, Copilot Credits for Copilot Studio self service agents, Customer Assist Agent and Customer Service agents, Azure Communication Services telephony, a Power Pages support site, and a comparison with a custom Power Apps build. Uses a bundled calculator over Microsoft published list prices, checks license fit against restricted tables, and says a customer quote is needed wherever Microsoft publishes no price. WHEN: how much will Customer Service cost, Contact Center licensing, Professional or Enterprise cost, Copilot Credits for our chatbot, voice channel cost, license estimate for a contact center, compare with Power Apps, check this Dynamics 365 quote."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Customer Service licensing estimate

Turn the chosen shape (from `solution-fit`) into a licensing estimate the customer can check. Two rules come first:

1. **Never quote a price from memory.** Run `scripts/calc_licensing.py`. It reads `scripts/pricing.json`, which holds US list prices from Microsoft's Dynamics 365 pricing pages and Microsoft Learn, with the date checked and a source URL for each. If the date is more than three months old, re-check the sources and update the file first (and `../../references/product-facts.md` with it).
2. **Never fill a price Microsoft does not publish.** These need the customer's quote, passed with `--price key=value`: the Contact Center discount price when bought with Customer Service Enterprise, Copilot Studio capacity packs, Team Members, Azure Communication Services telephony, and any negotiated price. `pricing.json` also holds Customer Service Enterprise as quote needed so it stays identical to the other plugins in this marketplace; pass the customer's quote or the current figure from the [pricing page](https://www.microsoft.com/dynamics-365/products/customer-service/pricing), and say which one you used. Lines without a price stay out of the total and are listed under "Quote needed".

## Steps

1. **Collect the inputs** from the assessment (A2, B1, B5, C1, C3) or ask for them:
   - seat groups: named users per group, the base license (`d365_customer_service_professional`, `d365_customer_service_enterprise`, `d365_customer_service_premium`, `d365_team_members`, `power_apps_premium`), the channel license if any (`d365_contact_center`, `d365_contact_center_digital`, `d365_contact_center_voice`, `d365_contact_center_with_cs_enterprise`), and what the group needs to do (`work_cases_of_others`, `sla`, `entitlements`, `knowledge_authoring`, `routing_rules`, `copilot`, `teams_integration`, `create_own_cases`);
   - self service agents built in Copilot Studio: conversations per month and what a typical conversation does (classic answers, generative answers, agent actions, tenant graph grounding, agent flow actions, reasoning tokens, content pages);
   - Customer Assist Agent (Customer Conversation harness): conversations per month and an estimate of credits per conversation from Microsoft's Copilot Credits estimator, since Microsoft publishes ranges by modality rather than fixed rates;
   - Customer Service agents (Case Management Agent, Customer Intent Agent, Customer Knowledge Management Agent, Quality Evaluation Agent): an estimate of credits per month from Microsoft's estimator or a pilot;
   - voice: whether it is in scope (telephony is a quote line);
   - portal: sites, signed-in and anonymous monthly active users;
   - a custom build comparison if anyone proposed one.
   Anything the customer does not know goes into the assessment as an open item. Run the estimate with a labelled assumption only if the user agrees.
2. **Write a scenario file.** `python3 scripts/calc_licensing.py --example` prints the format; `--keys` lists every price key and whether `pricing.json` holds a figure.
3. **Run it:** `python3 scripts/calc_licensing.py scenario.json --price d365_customer_service_enterprise=<quote> --price d365_contact_center_with_cs_enterprise=<quote>` (add `--json` for machine-readable output).
4. **Read the License fit section.** It lists needs the chosen license cannot meet (restricted tables, Professional exclusions, representative work by users without a Customer Service license, custom builds on restricted tables). Fix the design or record the gap; do not ship an estimate with an unresolved fit finding.
5. **Apply the rules the calculator cannot see** (from `product-facts.md`):
   - Customer Service Premium and Contact Center seats for the same users may overlap; confirm channel rights in the Licensing Guide.
   - Premium includes base Copilot Credit capacity of an amount the pricing page does not state; subtract it once the agreement confirms it.
   - Customer Service agents and self service agents stop when Copilot Credit quota is depleted; link pay-as-you-go to the environment for agents that must not stop.
   - Microsoft 365 Copilot in the app needs Dynamics 365 Enterprise or Premium for Dataverse grounding, and a Microsoft 365 Copilot license for Work IQ.
   - Digital messaging capacity is bought through Copilot Studio per the Contact Center pricing page; ask the licensing partner what applies to the expected message volume.
   - Power Pages: compare pay-as-you-go with capacity packs using `pp-licensing` in the `powerpages-non-spa-site` plugin.
   - Power Platform pieces outside Customer Service (other apps, flows, Dataverse capacity, managed environments) are priced with `estimate-licensing` in `power-platform-architect`.
6. **Present the result** in the format below, and write it into the assessment under C3 with the scenario file beside it so anyone can rerun it.

## Output format

1. One sentence: the monthly and annual total of priced lines, that it is an estimate, and whether quote lines are still missing.
2. The calculator's table.
3. **Choices that drive the number:** base license per seat group and why; channel license; prepaid versus pay-as-you-go credits.
4. **License fit:** each finding and what was done about it.
5. **Quote needed:** each line with who supplies the figure (licensing partner, Microsoft account team, Azure owner).
6. **Sources:** "List prices from Microsoft's Dynamics 365 pricing pages and Microsoft Learn, checked on <date>", the URLs from `pricing.json`, and the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/p/?LinkId=866544) for contract terms.

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts, and Microsoft states its pricing pages are for information only. Confirm with your Microsoft licensing partner before you budget."

## When licensing is ambiguous

Attach and discount rules, government clouds, shift workers, and rights between Premium and Contact Center are contract questions. Say what Learn and the pricing pages state, link the Licensing Guide, and record an open item for the licensing partner. Do not resolve it with a guess. The `licensing-analyst` agent can run a second pass.
