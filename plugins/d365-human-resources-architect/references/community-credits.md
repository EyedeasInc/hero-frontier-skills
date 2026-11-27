# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and says so.

## Community authors and open source

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, probe, record, save; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions. Adapted for Human Resources in `assessment-interview`. | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Parag Chapre | Person | Microsoft MVP, Dynamics 365 Finance and Operations, Human Resources and Power Platform, as stated in his author bio | Treating Human Resources as the hub for recruiting, onboarding and employee experience, and checking each new capability (offer management, agency recruiting, LinkedIn posting, benefits changes, leave to Project Operations sync) in Feature management before designing on it; enabling the primary position option on the hire worker flow (a preview feature at the time, version dependent). Forward-looking items are used only where Microsoft Learn confirms them. | ["Dynamics 365 Human Resources In 2026"](https://www.paragchapre.com/dynamics-365-human-resources-in-2026/), May 15, 2026; ["Setting Primary Positions In Dynamics 365 Human Resources"](https://www.paragchapre.com/setting-primary-positions-in-d365-human-resources/), December 18, 2023 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Nour Othman | Person |  | Jobs as templates for positions; one active worker per position at a time while one worker can hold several positions; position active windows; locking position descriptions to the job; reporting lines on positions driving managers, workflow routing and checklist tasks. Used in `process-design`. | ["Positions in Dynamics 365 HR"](https://www.nourothman.com/post/positions-in-dynamics-365-hr), D365 HR with Nour, August 10, 2024 | No license stated (paraphrased, linked) | 2026-11-27 |
| André Arnaud de Calavon | Person |  | Private location security: private addresses and contact details share tables with business ones, so an extensible data security policy restricts records marked private to selected roles; part of a privacy design, not optional. Separately, how license requirements follow security roles in finance and operations apps and why license assignment lags role assignment. Used in `security-and-privacy` and `licensing-estimate`. | ["About the private location security in Finance & Operations and Human Resources"](https://dynamicspedia.com/2020/07/about-the-private-location-security-in-finance-operations-and-human-resources/), July 19, 2020; ["Introducing Dynamics 365 F&O License Automation"](https://dynamicspedia.com/2026/01/introducing-dynamics-365-fo-license-automation/), January 23, 2026 | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Structure shared with the `power-platform-architect` plugin in this repository: decision log, calculator over a dated `pricing.json`, ADR template, build briefs and reviewer agents. | [`power-platform-architect`](../../power-platform-architect) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): `Dataverse-skills` (dataverse, including dv-connect and erp-xpp), `power-platform-skills` (model-apps, canvas-apps, power-automate, power-pages), `skills-for-copilot-studio`, the Dynamics 365 ERP MCP server and the Microsoft Learn MCP server. All plugins are MIT licensed.

## Microsoft Learn (authoritative)

Product state and dates
- Human Resources customer migration FAQ: https://learn.microsoft.com/dynamics365/human-resources/customer-migration
- Customer migration: https://learn.microsoft.com/dynamics365/human-resources/hr-cust-migration
- Customer merge overview: https://learn.microsoft.com/dynamics365/human-resources/hr-customer-merge
- Customer merge FAQ: https://learn.microsoft.com/dynamics365/human-resources/customer-merge
- TechTalk, infrastructure merge: https://learn.microsoft.com/dynamics365/guidance/techtalks/human-resources-infrastructure-merge
- Removed or deprecated features: https://learn.microsoft.com/dynamics365/human-resources/get-started/removed-deprecated-features-hr
- What's new in 10.0.25 (licensed as an independent application): https://learn.microsoft.com/dynamics365/human-resources/get-started/hr-whats-new-changed-10-0-25
- US payroll tax update deprecation FAQ: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-tax-deprecate-faq

Functional areas
- Human Resources home: https://learn.microsoft.com/dynamics365/human-resources/welcome
- Leave and absence: https://learn.microsoft.com/dynamics365/human-resources/hr-leave-and-absence-overview
- Leave and absence types: https://learn.microsoft.com/dynamics365/human-resources/hr-leave-and-absence-types
- Leave and absence plans: https://learn.microsoft.com/dynamics365/human-resources/hr-leave-and-absence-plans
- Benefits management: https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-management-overview
- Compensation plans: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview
- Ready to pay: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-payroll
- Performance management: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-performance-management-overview
- Employee self service: https://learn.microsoft.com/dynamics365/human-resources/hr-employee-manager-self-service-overview
- Manager self service: https://learn.microsoft.com/dynamics365/human-resources/mss-overview
- Hire to retire business process areas: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-areas
- Hire to retire overview: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-overview
- Manage compensation and benefits: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-benefits-payroll
- Manage performance and growth: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-performance-growth
- Manage time and attendance: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-time-attendance-overview

Recruiting, LinkedIn, Microsoft 365 and agents
- Recruitment: https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview
- Set up the HR Recruiting app: https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-setup
- Careers site: https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-career
- Agency management: https://learn.microsoft.com/dynamics365/human-resources/agency-management
- Preboarding setup (preview): https://learn.microsoft.com/dynamics365/human-resources/hr-preboarding-setup
- HR recruiting app licensing: https://learn.microsoft.com/dynamics365/human-resources/recruit-license
- Integration for LinkedIn: https://learn.microsoft.com/dynamics365/human-resources/hr-linkedin-recruiter-connect
- Teams app for leave: https://learn.microsoft.com/dynamics365/human-resources/hr-app
- Employee self service leave summary: https://learn.microsoft.com/dynamics365/human-resources/ess-workspace-summary
- Responsible AI FAQs for Human Resources: https://learn.microsoft.com/dynamics365/human-resources/transpar-note-hr
- Onboarding agent (preview): https://learn.microsoft.com/dynamics365/human-resources/hr-onboarding-agent-overview
- Employee Self-Service agent prerequisites: https://learn.microsoft.com/copilot/employee-self-service/prerequisites
- Modernize HR support with a multi-agent solution: https://learn.microsoft.com/power-platform/architecture/reference-architectures/modernize-hr-support
- Dynamics 365 ERP MCP server: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp

Integration
- Payroll integration API: https://learn.microsoft.com/dynamics365/human-resources/hr-admin-integration-payroll-api-introduction
- API based payroll integration with Dayforce: https://learn.microsoft.com/dynamics365/human-resources/hr-admin-payroll-api-integration-dayforce
- Human Resources virtual tables: https://learn.microsoft.com/dynamics365/human-resources/hr-admin-integration-common-data-service-virtual-entities
- Enable finance and operations virtual entities: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/power-platform/enable-virtual-entities
- ALM for virtual entities: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/power-platform/application-lifecycle-management
- Leave integration with Project Operations: https://learn.microsoft.com/dynamics365/human-resources/leave-time-integration
- Human resources to bookable resource integration: https://learn.microsoft.com/dynamics365/human-resources/hr-admin-integration-hr-rm

Licensing, privacy and security
- Human Resources pricing (Microsoft): https://www.microsoft.com/en-us/dynamics-365/products/human-resources/pricing
- Stay compliant with user licensing requirements: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/stay-compliant-user-license-requirement
- Team Members license: https://learn.microsoft.com/dynamics365/get-started/team-members-license
- Dynamics 365 Licensing Guide: https://go.microsoft.com/fwlink/?LinkId=866544&clcid=0x409
- Respond to requests for personal data in Human Resources: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/privacy/respond-dsr-request-talent
- Privacy overview: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/privacy/privacy-guide
- Manage access to sensitive data: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/privacy/privacy-auditing-sensitive-data

*Not a Microsoft product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
