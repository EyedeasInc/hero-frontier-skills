---
name: payroll-and-integrations
description: "Design integrations around Dynamics 365 Human Resources on the finance and operations infrastructure: third party payroll through the payroll integration API (PayIntV virtual entities on the Dataverse Web API, payroll data sync batch job, ready to pay, change tracking), payroll results back to Finance, Dataverse virtual tables versus dual-write, Power Platform extensions, Project Operations leave and resource integration, recruiting systems and Integration for LinkedIn, Teams leave app, Microsoft Entra ID provisioning, Copilot Studio agents and the Dynamics 365 ERP MCP server, and the integrations that the infrastructure merge broke. Produces an integration inventory with direction, pattern, identity, frequency, data classification and owner. WHEN: payroll integration, integrate Human Resources with ADP or Dayforce or another payroll provider, payroll integration API, Human Resources virtual tables, dual-write for HR, HR data in Dataverse, integrate HR with Finance, HR integration architecture, connect an agent to Human Resources, ERP MCP for HR, integrations after the HR infrastructure merge."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Payroll and integrations

Human Resources is rarely alone: pay is calculated by a provider, money posts in Finance, identities live in Microsoft Entra ID, and people work in Teams. Design each integration so the right system owns each piece of data, sensitive fields travel only where they must, and someone is told when it fails.

Ground every pattern in `../../references/product-facts.md` and Microsoft Learn. Use the Microsoft Learn MCP tools to confirm entity names and prerequisites before you put them in a brief.

## Patterns available

| Pattern | Use it for | Watch for |
|---|---|---|
| **Payroll integration API** | Third party payroll providers that pull worker, position, address, fixed compensation and variable compensation data and pick up changes for later pay runs. Built on Dataverse virtual tables (`PayIntV` entities) through the Dataverse Web API with change tracking. | Four setup steps in order: schedule the payroll data sync batch job; make the payroll entities **Visible** with **Change tracking** on; register an app; add it as a Dataverse application user (**Basic User**, **Finance and operations basic user**) and as a Microsoft Entra application in finance and operations. Some providers only pick up employees marked **Ready to pay**. Bank and identification data travel here: classify and restrict. ([Payroll integration API](https://learn.microsoft.com/dynamics365/human-resources/hr-admin-integration-payroll-api-introduction)) |
| **Provider specific integration** | Ceridian Dayforce new customers use the API based integration; the older V1 integration is for existing V1 customers only. | Provider connector apps get tenant consent and their own roles; review what they can read. ([Dayforce API integration](https://learn.microsoft.com/dynamics365/human-resources/hr-admin-payroll-api-integration-dayforce)) |
| **Finance and operations virtual tables** (`mserp_`) | Power Apps, Power Pages, flows and agents that read and write Human Resources data with its business logic, without copying data. | One Dataverse environment per finance and operations environment; data stays in the operations database; filter by current user needs plug-ins; update the virtual table data source after copying production to a sandbox. ([Enable virtual entities](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/power-platform/enable-virtual-entities), [HR virtual tables](https://learn.microsoft.com/dynamics365/human-resources/hr-admin-integration-common-data-service-virtual-entities)) |
| **Dual-write** | Data that must exist in Dataverse to run Dataverse business logic, and Microsoft integrations that require it (leave to Project Operations time entry; workers, skills and certificates to bookable resources). | Copies personal data into Dataverse: Dataverse security and retention now apply too. Microsoft's guidance is virtual tables unless duplication is needed. ([Customer migration FAQ](https://learn.microsoft.com/dynamics365/human-resources/customer-migration), [Leave to Project Operations](https://learn.microsoft.com/dynamics365/human-resources/leave-time-integration)) |
| **Data management (DMF) and OData entities** | Migration, bulk loads, scheduled file exchanges with providers that cannot use the API. | Entities changed during the merge; confirm fields exist. Files with personal data need encryption and retention rules. |
| **Dynamics 365 ERP MCP server** | Agents that read data, operate forms or call AI tool classes in Human Resources. | Security role of the agent identity scopes everything it sees; assign **System agent** (licensing exemption only) plus least privilege roles; add the client in **Allowed MCP Clients**; some admin forms are excluded; the static server retired October 1, 2026. ([ERP MCP](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp)) |
| **Teams app for leave** | Leave requests and approvals in Teams. | Flows run under system administrator connections; approvals expire after 28 days; do not customize the app. ([Teams leave app](https://learn.microsoft.com/dynamics365/human-resources/hr-app)) |
| **Recruiting add-on and Integration for LinkedIn** | Job ads, candidates, careers site, agency submissions, posting to LinkedIn. | Careers site anonymous user roles in Human Resources; LinkedIn contract and company page administrator needed; candidate consent. ([Integration for LinkedIn](https://learn.microsoft.com/dynamics365/human-resources/hr-linkedin-recruiter-connect)) |

## Integrations the merge changed

If the customer came from the standalone infrastructure, check each of these and record its status:

- The standalone Dataverse integration (HCM Common native tables) is deprecated: move to virtual tables, or dual-write only where duplication is needed.
- The native integration template from standalone Human Resources to Finance must be replaced by a custom integration.
- External integrations must point to the new finance and operations endpoint.
- Batch jobs must be reconfigured; BYOD and data lake export configurations move but need checking; documents stay mapped.
- Integrations built on the Dataverse Web API (ATS API, payroll API, virtual tables) keep working against the same Dataverse environment.

## Method

1. **Inventory** every integration from the assessment (D1 to D4, B2, C3) in the table below.
2. **Pick the system of record** per data domain (workers, positions, compensation, leave, recruiting, learning, pay results). Exactly one owner per field.
3. **Choose the pattern** from the table above, preferring Microsoft documented patterns over custom code.
4. **Classify the data** each integration carries (public, internal, confidential, sensitive personal data) and send any sensitive flow to `security-and-privacy`.
5. **Identity:** which app registration or user each integration runs as, its roles in finance and operations and Dataverse, secret or certificate rotation, and who owns it.
6. **Failure handling:** retries, who is told, how payroll cutoff is protected (for example a ready to pay review before each cutoff).
7. **Shared decisions with Finance:** how payroll journals post to the general ledger, dimensions on positions, legal entities. Write them into the shared decision brief in `build-handoff` for the Finance and Operations architect.

## Integration inventory

| ID | Integration | Direction | Pattern | Data and classification | Frequency and latency | Runs as | Failure handling | Owner | Learn source |
|---|---|---|---|---|---|---|---|---|---|

## Rules

- Never design a payroll integration that pulls everything "just in case". List the fields the provider needs and nothing else.
- Never put tenant, environment or provider identifiers in the design; use `https://contoso.operations.dynamics.com` and `<envUrl>` placeholders.
- If an integration depends on a preview feature, say so and record the risk.
