# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Business outcome and sponsor

| Ask | Probe | Decides |
|---|---|---|
| What outcome would make this ERP project worth doing, in one sentence? | How will you measure it (days to close, order to cash time, stock accuracy), and what is the number today? | Success measures (E3) |
| Who sponsors this and who signs off the design? | Who can stop the project late, for example the auditor or the group CFO? | Decision owners |
| What happens if you stay on the current system? | Is there a support end date, contract renewal or audit finding that sets the deadline? | Priority and constraints |

## A2. Current systems

| Ask | Probe | Decides |
|---|---|---|
| Which system runs finance and operations today, and which version? | Dynamics GP, NAV, Business Central on-premises, QuickBooks, another ERP, spreadsheets? | Migration path (D3) |
| What does the current system do well that people will fight to keep? | Is it a real requirement or a habit of the old tool? | Fit gaps |
| What sits around it: add-ons, custom code, reports, integrations? | Who owns that code and is it documented? | Extension and integration scope |

## A3. Legal entities, countries, currencies

| Ask | Probe | Decides |
|---|---|---|
| How many legal entities, in which countries, and which currencies? | Is any country outside Microsoft's localized list, needing a partner localization app? | Environment topology, `solution-fit` |
| Do entities trade with each other? | Intercompany invoices, shared items, central purchasing? | Intercompany design, companies per environment |
| How do you consolidate, and how fast must the group close? | Consolidation in Business Central, in a separate tool, or in reporting only? | Consolidation design, possible Finance and Operations fit |
| Are more entities or countries coming in the next three years? | Acquisitions, new markets? | Growth headroom, `solution-fit` |

## B1. Processes in scope

| Ask | Probe | Decides |
|---|---|---|
| Which processes must go live on day one? | Finance only, or sales, purchasing, inventory, warehouse? | Scope and phasing |
| Do you manufacture, assemble or run a service department? | Production orders, routings, capacity planning, service contracts? | Premium license and experience |
| How is the warehouse run? | Bins, directed put-away and pick, scanners, third-party logistics? | Warehouse setup, Device licenses, integration |
| Do you bill projects or time? | Project budgets, WIP, resource planning? | Projects module fit |
| Are there industry rules (lot or serial tracking, expiry, regulatory reporting)? | Who audits it? | Standard fit versus AppSource versus custom |

## B2. Users and roles

| Ask | Probe | Decides |
|---|---|---|
| Who posts transactions, and in which companies? | Do any of them work in a company that needs Manufacturing or Service? | Essentials versus Premium |
| Who only approves, reads, or updates a few fields? | Approvals, time sheets, expense reports? | Team Member |
| Are there shared terminals (shop floor, warehouse, point of sale)? | How many people sign in at the same time on each? | Device licenses |
| Do outside accountants or auditors need access? | Up to three External Accountant licenses come with Essentials or Premium | External Accountant |
| Who only needs to see records shared in Teams? | Do they have a supported Microsoft 365 license? | Microsoft 365 read access |

## B3. Volumes

| Ask | Probe | Decides |
|---|---|---|
| How many sales and purchase documents per day, and lines per document? | Peak season, month end? | Fit, posting design, API limits |
| How many items, customers and vendors? | Variants, units of measure, price lists? | Data migration effort |
| How many external calls per day (ecommerce, EDI, banks)? | Bursts? Single integration user or several? | Per-user API limits, integration design |
| How much history must stay queryable, and where? | Years of ledger entries, documents, attachments? | Database capacity, migration scope |

## C1. Gaps and extensions

| Ask | Probe | Decides |
|---|---|---|
| For each gap, have you checked standard Business Central and AppSource? | Is there a certified app with a support contract? | AppSource versus per-tenant extension |
| Who will own custom code after go-live? | Partner, internal developers, nobody named? | Extension ownership, update risk |
| Are there ISV apps you already rely on? | Do they exist for Business Central online, and who is the publisher? | App dependencies |

## C2. Integrations

| Ask | Probe | Decides |
|---|---|---|
| Which systems exchange data with the ERP, in which direction? | CRM, ecommerce, banks, EDI, payroll, PIM, shipping? | Integration inventory |
| Do you use or plan Dynamics 365 Sales or another CRM? | Who is the system of record for customers and contacts? | Dataverse synchronization versus virtual tables versus API |
| How fresh must each flow be? | Real time, every 15 minutes, nightly? | Webhooks versus polling versus batch |
| Do you plan Power Apps, Power Automate or Copilot Studio around Business Central? | Who builds them? | Connector licensing, `power-platform-architect`; Copilot Studio agent design, `copilot-agents-architect` |

## C3. Reporting and analytics

| Ask | Probe | Decides |
|---|---|---|
| What reports must exist on day one (statutory, management, operational)? | Who produces them today and how? | Financial reporting, Power BI apps |
| Do you use Power BI or Fabric today? | Pro, Premium Per User, Fabric capacity? | Power BI licensing, Fabric mirroring |
| Do you need data from several companies in one report? | Consolidated KPIs across countries? | Fabric mirroring, semantic model design |

## C4. Copilot and agents

| Ask | Probe | Decides |
|---|---|---|
| Where would AI save the most time: order entry from email, vendor invoices, expenses, summaries? | What does a wrong draft cost? | Which agents, human review |
| How many emails, invoices or expense receipts per month? | Lines per invoice, share with attachments? | Copilot Credit estimate |
| Who supervises agent output and approves before posting? | Named supervisors per company? | Permissions, review design |
| Do you have Copilot Credit capacity or an Azure subscription for pay-as-you-go? | Who approves AI spend? | Billing model |

## D1. Tenant, environments, updates

| Ask | Probe | Decides |
|---|---|---|
| One Microsoft Entra tenant or several? | Subsidiaries on their own tenants? | Environment and licensing scope |
| How many production environments do you need, and why? | One per country, one per business unit, a training environment? | Additional Environment Add-ons |
| When can the system be updated? | Month end, peak season, a low impact window each night? | Update window and scheduling |
| Who receives update and incompatibility notifications? | A named person at the customer and at the partner? | Notification recipients |

## D2. Existing licenses and partner

| Ask | Probe | Decides |
|---|---|---|
| Which Microsoft 365, Dynamics 365, Power Platform and Power BI licenses do you hold? | How many, renewal dates? | Licensing baseline |
| Who is or will be your CSP partner? | Business Central can only be bought through CSP | Quote source |
| Do you have an Azure subscription for pay-as-you-go meters? | Who approves Azure spend? | Agent billing |

## D3. Data migration

| Ask | Probe | Decides |
|---|---|---|
| What is the source system and version, and what database does it run on? | SQL Server 2016 or later with compatibility level 130 or higher? | Cloud migration tool eligibility |
| What must come across: masters, open documents, opening balances, history? | How many years, and does anyone query old history? | Migration scope |
| Who cleans the data before it moves? | Duplicate customers, inactive items, unused accounts? | Data quality plan |
| What is the cut-over plan? | Year end, quarter end, a weekend? | Cut-over date, rehearsals |

## E1. Security and compliance

| Ask | Probe | Decides |
|---|---|---|
| Which audits and standards apply (statutory audit, SOX, GDPR, ISO 27001)? | Who confirms the control mapping? | Segregation of duties, change log |
| How should users be restricted: by company, by role, by field? | Security groups in Microsoft Entra? | Permission sets, security groups |
| Must data stay in a specific region? | Contract or regulator? | Environment country and region |

## E2. Partner, team and support

| Ask | Probe | Decides |
|---|---|---|
| Who implements: a partner, internal team, or both? | Who holds delegated admin and who answers at 2 a.m. at month end? | Support model |
| Is there a developer team, and do they use GitHub or Azure DevOps? | Do they know AL? | ALM tooling, AL-Go |
| How are changes approved after go-live? | Change board, release cadence? | Deployment approvals |

## E3. Constraints, risks, success

| Ask | Probe | Decides |
|---|---|---|
| What is the go-live date and what drives it? | What is the smallest release that delivers value? | Phasing |
| What could stop this project? | Data quality, key person availability, ISV readiness, budget? | Risk register |
| How will you know it worked three months after go-live? | Who reports it? | Success measures |
