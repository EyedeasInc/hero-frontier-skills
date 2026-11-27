---
name: licensing-estimate
description: "Estimate and explain Dynamics 365 Human Resources licensing: full Human Resources licenses for HR roles, Human Resources Self Service for employees and managers, attach licenses for users who already hold a qualifying Dynamics 365 base license, Team Members, the Recruiting add-on extras (Power Automate, Power Pages for the careers site, LinkedIn contracts), and Copilot Credits for HR agents and Dynamics 365 ERP MCP tool calls. Uses a bundled calculator over Microsoft's published prices so every figure is reproducible, says which lines need a customer quote, and checks the rules a calculator cannot see (security roles decide the license, base then attach, System Administrator exemption, System agent role, preview agents). WHEN: how much does Dynamics 365 Human Resources cost, HR licensing, self service license, do employees need a license, Team Members or HR self service, Human Resources attach to Finance, recruiting add-on license, HR agent cost, Copilot Credits for HR, license estimate for HR."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Estimate Human Resources licensing

Turn the personas and roles in the assessment into a licensing estimate the customer can check. Two rules come first:

1. **Never quote a price from memory.** Run `scripts/calc_hr_licensing.py`. It reads `scripts/pricing.json`, which holds US prices from Microsoft's official pricing page and Microsoft Learn with the date checked and a source URL for each. If the date is more than three months old, re-check the sources and update the file first.
2. **Never fill a price Microsoft does not publish.** Attach licenses, Team Members, Copilot Studio capacity packs, extra sandboxes and capacity, LinkedIn contracts and payroll provider fees come from quotes. Pass them with `--price key=value`. Without them, the estimate says it is incomplete and lists each missing quote.

Published on checkedOn: Dynamics 365 Human Resources $135.00 user/month and Dynamics 365 Human Resources Self Service $4.00 user/month, both paid yearly ([pricing page](https://www.microsoft.com/en-us/dynamics-365/products/human-resources/pricing)). Microsoft notes web prices are informational and vary by country and currency.

## Steps

1. **Collect the inputs** from the assessment (A2, C1, C2, C3, B2) or ask:
   - HR teams and the roles they will hold (HR manager, HR assistant, compensation, benefits, payroll, recruiting);
   - employees and managers who use self service only, and how (browser, Teams leave app);
   - users who already hold Dynamics 365 Finance or another qualifying base license and also need Human Resources roles;
   - recruiting: whether the Recruiting add-on and careers site are in scope, how many flow owners, whether careers site traffic exceeds the included Power Pages rights;
   - agents: conversations per month and what each does (answers, actions), share of interactive use by Microsoft 365 Copilot licensed users, and ERP MCP tool calls from non Copilot Studio clients;
   - system administrators (exempt).
   Unknowns become open items. Run with a labelled assumption only if the user agrees.
2. **Write a scenario file.** `python3 scripts/calc_hr_licensing.py --example` prints the format. License values per group: `hr_full`, `hr_self_service`, `hr_attach`, `team_members`.
3. **Run it:** `python3 scripts/calc_hr_licensing.py scenario.json`, adding quotes such as `--price d365_human_resources_attach=<quote>` or `--price d365_team_members=<quote>`, and `--json` for machine output.
4. **Apply the rules** in `../../references/licensing-facts.md` and state each result:
   - **Roles decide the license.** Map each persona to the security roles it will hold, then check the license requirement in the **Assign roles to user** dialog and the **User security governance** workspace in a sandbox. Custom roles can trigger more than one app license.
   - **Base then attach.** Attach licenses only for users who hold a qualifying base license; confirm eligibility in the Licensing Guide.
   - **Self service versus full.** Employees and managers who only use self service must not hold HR administrator roles.
   - **Human Resources is its own app,** even when it shares the Finance environment.
   - **Recruiting add-on:** at least Self Service licenses; a Power Automate license to run the Recruiting and Careers flows with the Self Service license; Power Apps and Power Pages beyond the included limited rights; LinkedIn contracts from LinkedIn.
   - **Agents:** the Onboarding agent (preview) needs Copilot Studio; the Employee Self-Service agent needs Microsoft 365 Copilot or Copilot Studio capacity; the Microsoft 365 Copilot share applies only to interactive use under the user's own identity.
   - **ERP MCP server:** agent action billing in Copilot Studio; 0.1 Copilot Credit per tool call in other clients; the premium exemption does not cover Human Resources. Agent identities with the **System agent** role need no user license; the people chatting still do.
   - **System Administrator** is exempt, and is not a way to license HR staff.
   - **Custom Power Apps over HR virtual tables:** check the Licensing Guide for use rights; otherwise price with `power-platform-architect`.
5. **Present the result** (format below) and save it in the assessment under C1 with the scenario file next to it.

For a focused second pass, or to check a partner's quote line by line, use the `hr-licensing-analyst` agent.

## Output format

1. One sentence: the monthly and annual total of published prices, that it is an estimate, and, if quotes are missing, that the total is a floor.
2. The calculator table.
3. **Quotes needed,** with who supplies each (Microsoft licensing partner, LinkedIn, payroll provider).
4. **Choices that drive the number:** license per persona and why; agents pay-as-you-go versus packs.
5. **Rules checked,** each with its result.
6. **Sources:** "Prices checked on <date>" with the URLs from `pricing.json`, and the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544&clcid=0x409) for contract terms.

Always add: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."

## When licensing is ambiguous

Attach eligibility, Team Members use rights for HR scenarios, multiplexing through integrations or agents, and government clouds depend on contract terms. Say what Learn states, link the Licensing Guide, and record an open item for the licensing partner. Do not resolve it with a guess.

Community note: André Arnaud de Calavon describes how license requirements follow role assignments in finance and operations apps and why license assignment in the Microsoft 365 admin center lags role changes; plan a monthly reconciliation (credited in `../../references/community-credits.md`).
