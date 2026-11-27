---
name: security-and-privacy
description: "Design security roles and HR data privacy for Dynamics 365 Human Resources on finance and operations: role, duty and privilege design per HR team and self service persona, separation of duties, private location security for personal addresses and contacts, hidden leave balances, sensitive data logging, data subject requests with the Person search report, retention of former employee data, and the exposure created when HR data reaches Dataverse virtual tables, dual-write, Power Pages careers sites, Teams, payroll providers and agents (Copilot Studio, Employee Self-Service agent, Dynamics 365 ERP MCP server). Produces a data classification, an access matrix, a privacy risk list and the controls for each, with Microsoft Learn sources. WHEN: HR security roles, who can see salaries, protect employee personal data, GDPR for Dynamics 365 Human Resources, data subject request for an employee, HR data privacy review, sensitive HR data, security for HR agents, can an agent read HR data, separation of duties in HR, careers site security."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# HR security and privacy

HR data is the most sensitive data most companies hold: salaries, bank accounts, identification numbers, health and family leave reasons, performance ratings, disciplinary notes. The customer is the data controller; for Human Resources, Microsoft acts as a processor ([DSR guidance](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/privacy/respond-dsr-request-talent)). This skill designs who sees what, where data travels, and how the customer meets its obligations. It does not give legal advice: legal bases, retention periods and works council requirements come from the customer's data protection officer and counsel, recorded as constraints with sources.

## Inputs

Assessment sections C1, C2, C3, D1 to D3 and E2; the integration inventory from `payroll-and-integrations`; the process design.

## Method

1. **Classify the data** with `assets/hr-data-classification.md`: for each HR data domain, the classification (internal, confidential, sensitive personal data or special category), the legal basis and retention owner (customer supplied), and every place the data lives or travels (Human Resources, Dataverse, payroll provider, Teams, agents, reports, files).
2. **Design roles from duties, not people.** Start from Microsoft's standard roles (for example **Human resource manager**, **Human resource assistant**, employee and manager self service roles, absence manager) and add custom roles only for real separation needs (payroll, compensation, regional HR). For each role record the duties, the sensitive data it reaches, and its license impact (roles decide licenses: check the **Assign roles to user** dialog and **User security governance**). Note documented specifics, such as preboarding needing **Human resource assistant** rather than **Human resource manager** alone.
3. **Separate duties** that must not combine (for example changing bank details and approving payroll exports; creating workers and approving compensation). Use the finance and operations separation of duties rules and temporary roles where the business needs them.
4. **Restrict personal contact data.** Private addresses and contact details share tables with business ones, so private location security (an extensible data security policy) limits records marked private to the roles you select. Practitioner guidance from André Arnaud de Calavon (credited); confirm the setup on Learn in the target version.
5. **Hide what self service should not show.** For leave types whose balance should be private, **Hide leave balance** shows a dash to employees and also zeroes `BalanceAvailable` and `TotalThisYear` in the `EssLeaveBalanceEntity` entity for integrations; tell integration owners.
6. **Log sensitive access.** Use the **User log** with the sensitive data identifier to show which roles reach sensitive data, with separate retention for those entries ([manage access to sensitive data](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/privacy/privacy-auditing-sensitive-data)). Decide database logging for high-risk tables with the performance owner.
7. **Every place HR data leaves Human Resources is a new boundary.** Review each one:
   - **Virtual tables:** Dataverse users reach finance and operations data through the integration identity and roles; restrict which entities are **Visible**, and filter per user where needed. Update the data source after copying production to a sandbox so sandboxes do not read production personal data.
   - **Dual-write:** personal data now lives in Dataverse too; Dataverse security roles, auditing and retention must match.
   - **Careers site:** the anonymous portal user in Human Resources holds **Dataverse Virtual entity anonymous user** and **Portal authenticated user for Recruitment**; run the Power Pages security review (`power-pages` `/security-review`) and limit table permissions. Agencies see only their own records; candidate consent is recorded.
   - **Payroll provider:** only the fields payroll needs; app registration with least privilege; secret rotation; data processing agreement with the provider (customer's legal team).
   - **Teams leave app:** flows run under a system administrator connection; approvals go to Teams and Outlook, so leave reasons may appear in notifications. Decide what the request shows.
   - **Agents:** an agent sees exactly what its identity's roles allow. Prefer the signed-in employee's identity so existing permissions and audit apply (Microsoft's HR multi-agent reference architecture). For autonomous agents on the ERP MCP server, assign **System agent** (licensing only, no permissions) plus a narrow custom role; never a broad HR role. Exclude special category data from agent knowledge sources. Copilot features in Human Resources can be turned off in Feature management.
   - **Reports and Fabric:** sensitive columns masked or excluded; row-level security by legal entity or region.
8. **Data subject requests.** Process: identify the person and role, record the request date, validate with counsel, locate data with the **Person search report** (extend it for custom entities and for data in Dataverse, providers and files), then view, correct, export, restrict or erase where the product and the law allow. Current workers cannot be deleted for legal reasons; names can be updated ([privacy overview](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/privacy/privacy-guide)).
9. **Retention of former employees and candidates:** a rule per domain and country from the customer, and how it is executed (archiving, anonymization, deletion) in Human Resources and in every downstream copy.

## Output

Write `<customer>-hr-security-privacy.md`:

1. Data classification table (from the asset).
2. Access matrix: role, persona, data domains (read or change), sensitive data, license impact.
3. Separation of duties rules.
4. Boundary review: each place HR data leaves Human Resources, the risk, the control, the owner.
5. DSR process and retention rules, with the customer's sources.
6. Privacy risks ordered by severity, each with a Learn source, and open items for the data protection officer.

Offer the `hr-architecture-reviewer` agent for an independent check, and `architecture-decision-record` for the security model and any decision to copy HR data outside Human Resources.

## Rules

- Never put real employee data in examples, test plans or prompts. Use synthetic data in sandboxes and say so.
- Never assume a legal basis, retention period or works council outcome. Record it as a constraint with a source or as an open item.
- Least privilege for every integration and agent identity; the System Administrator role is never an integration identity.
