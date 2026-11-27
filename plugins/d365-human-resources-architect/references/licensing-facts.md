# Licensing facts for Dynamics 365 Human Resources

Checked on 2026-11-27. Prices live in `../skills/licensing-estimate/scripts/pricing.json`; this file holds the rules. Contract terms are decided by the [Microsoft Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544&clcid=0x409) and the customer's agreement, not by this file.

## Published prices (US, from Microsoft's official pricing page)

| License | Price | Source |
|---|---|---|
| Dynamics 365 Human Resources | $135.00 user/month, paid yearly | [Human Resources pricing](https://www.microsoft.com/en-us/dynamics-365/products/human-resources/pricing) |
| Dynamics 365 Human Resources Self Service | $4.00 user/month, paid yearly; employee and manager self service | [Human Resources pricing](https://www.microsoft.com/en-us/dynamics-365/products/human-resources/pricing) |

Microsoft says these prices are informational and may differ by currency, country and region; the checkout or quote price wins.

## Prices that need a customer quote

Microsoft publishes no list price on Learn or the Human Resources pricing page for these. The calculator leaves them empty until you pass the quote with `--price`.

- Dynamics 365 Human Resources as an attach license to a qualifying Dynamics 365 base license (for example a user who already has Dynamics 365 Finance).
- Dynamics 365 Team Members.
- Copilot Studio capacity packs.
- Additional finance and operations sandbox environments, operations database or file capacity beyond what the subscription includes.
- LinkedIn Recruiter or LinkedIn job posting contracts (bought from LinkedIn, not Microsoft).
- Third party payroll provider fees.

## Rules that catch people out

1. **Roles decide the license.** In finance and operations apps, every securable object carries a license requirement, so the security roles a user holds decide which license they need. Check the **Assign roles to user** dialog and the **User security governance** workspace before you count licenses. A custom role can require licenses for more than one app. ([Stay compliant](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement))
2. **Base then attach.** Assign the base license first, then the attach license marked **Attach to Qualifying Dynamics 365 Base Offer**. Attach eligibility and price come from the Licensing Guide and the quote. ([Stay compliant](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement))
3. **Human Resources is its own app.** Sharing the finance and operations infrastructure, or merging into the Finance environment, does not make Human Resources part of the Finance license. ([10.0.25 release notes](https://learn.microsoft.com/dynamics365/human-resources/get-started/hr-whats-new-changed-10-0-25))
4. **Self service users are not HR users.** Employees and managers who only use self service fit the Human Resources Self Service license or Team Members, depending on the roles and the Licensing Guide. Do not license every employee with the full Human Resources license, and do not give self service users HR administrator roles.
5. **Recruiting add-on.** At least the Human Resources Self Service license is required to install and use the Recruiting solutions. Running the Recruiting solution and Careers module with the self service license also needs a Power Automate license. Limited Power Apps and Power Pages use rights are included; heavier use needs separate Power Apps or Power Pages licenses. Teams and Outlook licenses are needed for notifications. ([HR recruiting app licensing](https://learn.microsoft.com/dynamics365/human-resources/recruit-license))
6. **Agents.** The Onboarding agent (preview) needs a Copilot Studio license. The Employee Self-Service agent needs Microsoft 365 Copilot for users or Copilot Studio capacity, and uses agent flows. ([Onboarding agent prerequisites](https://learn.microsoft.com/dynamics365/human-resources/hr-onboarding-agent-prerequisites), [Employee Self-Service prerequisites](https://learn.microsoft.com/copilot/employee-self-service/prerequisites))
7. **ERP MCP server billing.** In Copilot Studio each tool call bills as an agent action on the Copilot Studio rate card. In other agent clients, Microsoft bills 0.1 Copilot Credit per tool call plus the client's own model costs. The premium exemption applies only to Finance Premium and Supply Chain Management Premium, not to Human Resources. Interactive use by a Microsoft 365 Copilot licensed user under their own identity is included. ([ERP MCP licensing](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp#licensing))
8. **Agent identities.** An agent identity assigned the **System agent** role does not need a finance and operations user license when it is built in Copilot Studio or uses the ERP MCP servers. People chatting with the agent still need their own Human Resources license for the data they reach. ([ERP MCP agent licenses](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp#agent-licenses))
9. **System administrators** are exempt from license requirements; that exemption is not a way to give HR staff access. ([Stay compliant](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement))
10. **Disable leavers.** Disable users who leave or stop using the apps so they stop counting. ([Stay compliant](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement))
11. **Custom Power Apps over HR data.** Power Apps over virtual tables uses premium capabilities (Dataverse). Check whether the users' Dynamics 365 licenses give the needed use rights in the Licensing Guide before counting Power Apps licenses; when they do not, price them with the `power-platform-architect` calculator.
12. **Multiple projects or production environments on one tenant need more licenses.** ([Stay compliant, related information](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement))

## Copilot Credit rates used by the calculator

The calculator reuses the Copilot Studio rates that the `power-platform-architect` plugin checked on the same date ([billing rates](https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management)): classic answer 1, generative answer 2, agent action 5, tenant graph grounding 10, agent flow actions 13 per 100. Pay-as-you-go is $0.01 per Copilot Credit ([pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters)).
