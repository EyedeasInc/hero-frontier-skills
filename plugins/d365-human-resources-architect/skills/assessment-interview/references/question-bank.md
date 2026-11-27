# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Outcome and sponsor

| Ask | Probe | Decides |
|---|---|---|
| What outcome would make this worth doing, in one sentence? | How is it measured today (time to hire, HR tickets, payroll errors, audit findings)? | Success measures (E4) |
| Who sponsors this and who signs off the design? | Does the works council, data protection officer or payroll owner have a veto? | Decision owners |
| What forces the timing? | Contract end of the current HR or payroll system, an audit, a merger, a legacy environment? | Deadline and phasing |

## A2. Workforce

| Ask | Probe | Decides |
|---|---|---|
| How many people, in which countries and legal entities? | Employees, contractors, seasonal and union workers counted separately? | Legal entities, licensing, payroll per country |
| Who works at a desk, who on the shop floor, who in the field? | Shared devices, no corporate email, kiosks? | Self service channel (web, Teams, mobile) |
| How much does headcount change in a year? | Hires, leavers, transfers per month; peaks? | Recruiting and onboarding volume |

## A3. Current systems

| Ask | Probe | Decides |
|---|---|---|
| Which systems hold HR, payroll, time, recruiting and learning data today? | Which contracts end when, and who owns them? | Scope, coexistence, migration |
| Do you run any Dynamics 365 finance and operations apps today? | Finance, Supply Chain, Project Operations; the Human Resources module; a legacy standalone Human Resources environment? | Product shape and environment topology |
| Is HR built in Power Apps, SharePoint or spreadsheets today? | Who maintains it, and what breaks? | Custom build versus Human Resources (`solution-fit`) |

## B1. Organization, jobs and positions

| Ask | Probe | Decides |
|---|---|---|
| Do you manage positions, or only people and managers? | Budgeted positions, vacancies, one worker in several positions? | Position management design |
| How are reporting lines defined? | Do workflows route by position hierarchy or by department? | Hierarchy and workflow routing |
| Which financial dimensions must HR carry? | Cost center, department, project? Who owns them in Finance? | Shared decision with Finance |

## B2. Recruit and onboard

| Ask | Probe | Decides |
|---|---|---|
| How do you recruit today, and with which tools? | LinkedIn contracts, agencies, an existing applicant tracking system? | Recruiting add-on or external system |
| What must be ready on day one for a new hire? | Accounts, equipment, payroll record, contracts, training? | Onboarding checklists, agents, integrations |
| Who approves an offer and a hire? | Delegation, budgets, position availability? | Workflow design |

## B3. Leave and absence

| Ask | Probe | Decides |
|---|---|---|
| Which leave types and plans exist per country and union? | Accrual frequency, carry forward, tiers by service, buy and sell leave? | Leave plan configuration |
| Who approves leave and who sees the reason? | Sickness or family leave reasons as sensitive data? | Workflow, absence manager role, privacy |
| Does leave feed payroll, time tracking or projects? | Project Operations time entry, a time and attendance system? | Integrations |

## B4. Benefits and compensation

| Ask | Probe | Decides |
|---|---|---|
| Which benefits do you administer, and who decides eligibility? | Open enrollment, life events, carriers and files to providers? | Benefits management scope |
| How are pay and merit increases decided? | Fixed and variable plans, grids, budgets, approval chain? | Compensation management design |
| Where is pay calculated today? | Provider per country, frequency, cutoff dates? | Payroll integration (D1) |

## B5. Performance, skills and learning

| Ask | Probe | Decides |
|---|---|---|
| How do goals and reviews work today? | Cycle, calibration, who sees ratings? | Performance configuration, privacy |
| Do other systems need worker skills or certificates? | Field Service or Project Operations scheduling? | Skills design, dual-write |
| Where does learning happen? | An LMS, Viva Learning, compliance training records? | Learning scope or integration |

## B6. Offboarding

| Ask | Probe | Decides |
|---|---|---|
| What has to happen when someone leaves? | Access removal, equipment, final pay, exit interview? | Offboarding checklist, integrations |
| How long must former employee data be kept, and by whose rule? | Legal retention per country, litigation holds? | Retention design (E2) |

## C1. Self service personas

| Ask | Probe | Decides |
|---|---|---|
| Which employees and managers use self service, and for what? | Leave only, or personal data, benefits, learning, payslips? | License per persona |
| Where should they do it? | Browser, Teams, a mobile device, Microsoft 365 Copilot? | Channel and agents |

## C2. HR roles and access

| Ask | Probe | Decides |
|---|---|---|
| Which HR teams exist, and what may each change? | HR business partners per region, payroll, compensation, recruiting, shared services? | Security roles, licenses |
| Who may see salary, health, bank and identification data? | Managers of managers, HR by country, auditors? | Privacy and security model |

## C3. Microsoft 365, Teams and agents

| Ask | Probe | Decides |
|---|---|---|
| Do employees use Teams and Outlook every day? | Frontline staff without mailboxes? | Teams leave app, notifications |
| Do people hold Microsoft 365 Copilot licenses? | Which groups? | Agent billing |
| Would an HR agent help, and what may it do? | Answer policy questions only, or act on HR records? | Agent scope, ERP MCP, privacy |

## D1. Payroll

| Ask | Probe | Decides |
|---|---|---|
| Which payroll provider per country? | Contract dates, a provider that already integrates with Human Resources? | Payroll integration pattern |
| Which data must flow to payroll and back? | Employee, position, address, fixed and variable compensation, bank, benefits deductions, results back to Finance? | Integration scope |
| How fresh must pay data be at cutoff? | Who fixes an employee not ready to pay? | Ready to pay, data quality process |

## D2. Finance and other systems

| Ask | Probe | Decides |
|---|---|---|
| How should payroll results reach the general ledger? | Journal import from the provider, dimensions? | Shared decision with Finance |
| Which other systems need worker data? | Identity (Microsoft Entra ID provisioning), IT service desk, badge access, Project Operations? | Integration list |

## D3. Dataverse, Power Platform and reporting

| Ask | Probe | Decides |
|---|---|---|
| Is the finance and operations environment linked to a Dataverse environment? | Which one, and who administers it? | Virtual tables, agents, Teams app |
| Which reports must HR, leaders and auditors see? | Headcount, turnover, leave liability, pay equity? | Analytics design, `fabric-powerbi-architect` |

## D4. Data migration and history

| Ask | Probe | Decides |
|---|---|---|
| How much history must come across? | Active workers only, or leavers and past compensation? | Migration scope, retention |
| Who cleans the data before migration? | Duplicate persons, missing positions? | Migration plan |

## E1. Finance and operations estate

| Ask | Probe | Decides |
|---|---|---|
| Is there an LCS project and production environment already? | Which region, which version, which update cadence? | Environment topology |
| Should HR share the Finance environment or have its own? | Who decides with the Finance and Operations architect? | Load-bearing decision 2 |

## E2. Privacy, regulation and retention

| Ask | Probe | Decides |
|---|---|---|
| Which privacy laws apply, and who is the data protection officer? | Works council agreements, data residency? | Privacy constraints |
| Is any data special category (health, union membership, ethnicity, disability)? | Where is it stored and who sees it? | Security design |
| How are data subject requests handled today? | Who answers within the legal deadline? | DSR process |

## E3. ALM and support

| Ask | Probe | Decides |
|---|---|---|
| Who configures and who supports after go-live? | Partner, internal HRIS team? | ALM, roles, training |
| Who extends the product (X++ or Power Platform)? | Release cadence with One Version updates? | ALM tooling |

## E4. Delivery

| Ask | Probe | Decides |
|---|---|---|
| What is the deadline and what drives it? | Smallest first release (core HR and leave first, recruiting later)? | Phasing |
| What could stop this project? | Payroll provider readiness, data quality, works council approval? | Risk register |
