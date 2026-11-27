---
name: licensing-estimate
description: "Estimate and explain Dynamics 365 Project Operations licensing: full Project Operations versus Team Members versus attach per user group, Finance and Supply Chain Management users for integrated deployments, Business Central users when it is the ERP, Copilot Credits for the Time Entry, Approvals and Expense agents and other agents, and a license-only comparison with a Power Apps custom build. Uses a bundled calculator over Microsoft published prices with the date checked, and marks every line Microsoft does not price as needing the customer's quote; it never guesses. Applies the rules a calculator cannot see (Team Member app scope, approvers, Project schedule API users, no Project desktop client, Field Service integration users, Dataverse MCP charges, multiplexing). WHEN: how much does Project Operations cost, Project Operations licensing, Team Members for time entry, who needs a full license, Finance licenses for project accountants, Copilot Credits for Project Operations agents, Project Operations vs Power Apps cost, attach license."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Project Operations licensing estimate

Turn the design into an estimate the customer can check. Two rules come first:

1. **Never quote a price from memory.** Run `scripts/calc_licensing.py`. It reads `scripts/pricing.json`, which holds US list prices from Microsoft's pricing pages and Learn with the date checked and a source URL for each. If the date is more than three months old, re-check and update the file and `../../references/licensing-facts.md` first.
2. **Never fill a price Microsoft does not publish.** Team Members, attach licenses and negotiated prices come from the customer's quote. Finance and Supply Chain Management ($210 each) and Business Central Essentials ($80) and Premium ($110) use the US list prices from Microsoft's pricing pages in `pricing.json`; label them as list prices and say the customer's quote overrides them. Pass them with `--price key=value`; until then the calculator marks those lines **needs quote** and labels the total incomplete.

Published on 2026-11-27: Project Operations $135 per user per month paid yearly, Copilot Credits $0.01 each pay-as-you-go, Power Apps Premium $20 per user per month. Run `python3 scripts/calc_licensing.py --prices` for the current table.

## Steps

1. **Collect the inputs** from the assessment (A3, A4, D1 to D3, E1, E3) or ask:
   - deployment type (`core`, `integrated_with_erp`, `manufacturing`) from `deployment-fit`;
   - user groups: project managers, resource managers, salespeople on project quotes, project accountants (in Dataverse or in Finance), approvers, people who only enter time and expenses, subcontractors;
   - who already holds a qualifying Dynamics 365 base license (attach candidates);
   - agents in scope and expected usage; share of Microsoft 365 Copilot licensed interactive use;
   - whether a license-only custom build comparison is wanted.
2. **Write a scenario file.** `python3 scripts/calc_licensing.py --example` prints the format. License values: `project_operations`, `project_operations_attach`, `team_members`, `finance`, `supply_chain`, `business_central_essentials`, `business_central_premium`.
3. **Run it:** `python3 scripts/calc_licensing.py scenario.json`, with `--price d365_team_members=<quote>`, `--price d365_finance=<quote>` and others when you have them, and `--json` for machine-readable output.
4. **Apply the rules** in `../../references/licensing-facts.md` and state each result:
   - Team Members cover the Project Operations Team Member app (time, expenses in Core, material usage, approvals); anyone managing projects, resources, quotes, contracts or invoices needs full Project Operations.
   - Approvers: confirm the license for each approver persona in the Licensing Guide; approval rights come from the **Project Approver** flag and role.
   - Integrations that edit the WBS through Project schedule APIs need a user with a Microsoft Project license.
   - The Project Operations license does not include the Project desktop client.
   - Integrated deployments: Finance users (project accountants, expense administrators) need Finance licenses.
   - Agents: the license does not include Copilot Credits; previews are production-ready previews under supplemental terms. Dataverse MCP calls from agents built outside Copilot Studio are charged unless the user has qualifying Dynamics 365 Premium or Microsoft 365 Copilot licenses.
   - Field Service integration: if Project Operations is only the integration layer, only the installing user needs a Project Operations license.
   - Multiplexing does not reduce licensing.
5. **Present the result** (format below), write it into the assessment under E1, and keep the scenario file next to it.

## Output format

1. One sentence: monthly and annual total of priced lines, that it is an estimate, and whether it is incomplete.
2. The calculator table with the **Price status** column.
3. **Choices that drive the number:** full versus Team Members versus attach per group; Finance users; agents.
4. **Rules checked** with results.
5. **Needs a quote:** each line and who supplies it.
6. **Sources:** "List prices from Microsoft's pricing pages and Microsoft Learn, checked on <date>", the URLs from the calculator output, and the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544).

Always add: "List prices exclude enterprise agreements, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."

## When licensing is ambiguous

Approver licensing, attach eligibility, custom apps over Project Operations tables, multiplexing and government clouds are decided by the Licensing Guide and the contract. Say what Learn states, link the guide, record an open item for the licensing partner, and hand a focused second pass to the `licensing-analyst` agent.
