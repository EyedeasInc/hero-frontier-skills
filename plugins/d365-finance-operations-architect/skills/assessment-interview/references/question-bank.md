# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Outcome, sponsor and deadline

| Ask | Probe | Decides |
|---|---|---|
| What outcome would make this ERP project worth doing, in one sentence? | How will you measure it, and what is the number today (days to close, inventory accuracy, order cycle time)? | Success measures (E3) |
| Who sponsors this and who signs off the design? | Who owns finance, who owns operations, and who can stop the project late? | Decision owners |
| Is there a hard date? | Contract end of the current ERP, AX 2012 support, a fiscal year start, an audit? | Cutover window, phasing |

## A2. Organization

| Ask | Probe | Decides |
|---|---|---|
| Which legal entities, countries and currencies are in scope? | Any country with localization or e-invoicing requirements? | Legal entity design, regulatory features, product fit |
| Do entities trade with each other? | Intercompany sales, shared services, centralized payments? | Intercompany setup, consolidation |
| One chart of accounts or several? | Which financial dimensions does management reporting need? | Financial structure (load-bearing) |
| Fiscal calendars and period close today? | How many days, which steps are manual? | Close design, agents such as account reconciliation |

## A3. Users and personas

| Ask | Probe | Decides |
|---|---|---|
| How many people per role (accountants, buyers, planners, warehouse workers, store staff, approvers, project managers)? | Source of each count, and how many only read or approve? | Base, attach, Team Members, Operations - Activity |
| Which people need more than one app (Finance and Supply Chain, Project Operations and Finance)? | Which tasks cross the line? | Attach licenses |
| Who works on a warehouse floor, shop floor or in a store? | Devices, offline needs, shared devices? | Warehouse Management mobile app, Store Commerce, device licensing |
| Do partners, customers or auditors need access? | Read only? Through a portal or directly? | Multiplexing risk, external access design |

## B1. Processes in scope

| Ask | Probe | Decides |
|---|---|---|
| Which end-to-end processes are in scope? | Record to report, procure to pay, order to cash, plan to produce, warehouse, project to cash, retail? | Apps and modules |
| Do you manufacture? Which modes (discrete, process, lean)? | Bills of materials, routes, batch and serial tracking? | Supply Chain Management fit |
| Do you run projects for customers? | Time and expense, project billing, revenue recognition, resources? | Project Operations deployment type |
| Do you sell through stores or e-commerce? | POS, offline stores, call center, B2B portal? | Commerce scope |

## B2. Fit

| Ask | Probe | Decides |
|---|---|---|
| Which steps are unique to your business and give you an edge? | Which steps exist only because of the old system? | Customization boundary |
| Which reports or documents are mandatory (statutory, customer, regulator)? | Format, frequency, language? | Electronic reporting, extensions |
| Where do you expect the standard product not to fit? | Have you seen the standard process demonstrated? | Fit gap list, ISV solutions |

## B3. Size signals

| Ask | Probe | Decides |
|---|---|---|
| Transactions per day for orders, invoices, journal lines, warehouse moves? | Peaks at month end, season, promotions? | Compute (PPR), batch design, integration pattern |
| Number of items, customers, vendors, sites and warehouses? | Expected growth in three years? | Product fit, data migration volume |
| How many companies and users in three years? | Acquisitions planned? | Licensing and capacity headroom |

## C1. Existing systems and licenses

| Ask | Probe | Decides |
|---|---|---|
| What runs finance and operations today? | AX 2012 (which release), another ERP, spreadsheets? | Upgrade path versus new implementation |
| Do you already have a finance and operations tenant or a Lifecycle Services project? | Which environments, which version, any Commerce? | Admin center migration plan |
| Which Dynamics 365, Dataverse and Microsoft 365 Copilot licenses do you own? | Any Sales, Customer Service, Field Service, Power Apps Premium? | Dual-write, capacity pool, agent billing |
| Who is your licensing partner, and when is the contract anniversary? | Has user license validation reached your tenant? | License timing, open items |

## C2. Environments and regions

| Ask | Probe | Decides |
|---|---|---|
| Which Azure region or geography must data stay in? | Any regulator or customer contract that says so? | Environment region |
| How many sandboxes do you expect (build, test, UAT, training, data migration, performance)? | Which ones need production-like data? | Capacity, copy strategy |
| Do you need more than one production environment? | Why: geography, regulation, separate businesses? | Topology (load-bearing) |

## C3. Release cadence

| Ask | Probe | Decides |
|---|---|---|
| When can the business absorb a service update? | Blackout periods (year end, peak season)? | Update window, pause plan |
| Who will regression test each update? | Automated tests today? | Test tooling, team |

## D1. Extensions and ISV solutions

| Ask | Probe | Decides |
|---|---|---|
| Which ISV solutions are you considering or running? | Their supported versions and update cadence? | Package plan, update risk |
| What existing customizations must survive (from AX 2012 or the current system)? | Business reason for each? | Extension backlog |
| Who will write X++? | In-house developers, partner, ISV? Windows workstations available? | Team, `erp-xpp` handoff |

## D2. Integrations

| Ask | Probe | Decides |
|---|---|---|
| List each system that exchanges data with the ERP. | Direction, volume per day, latency needed, who owns the system? | Pattern per flow |
| Do you use Dynamics 365 Sales, Customer Service or Field Service? | Which records must be the same in both (customers, products, orders)? | Dual-write versus virtual tables |
| Do you have an integration platform today? | Azure Integration Services, BizTalk, another middleware? | Middleware choice |
| What happens when an integration fails? | Who is alerted, how is it replayed? | Monitoring, error handling |

## D3. Data migration

| Ask | Probe | Decides |
|---|---|---|
| Which master data and open transactions move? | Customers, vendors, items, open orders, on hand, open balances? | Migration scope |
| How much history moves, if any? | Can history stay in a reporting store instead? | Volume, archive strategy |
| How long can the business stop at cutover? | Weekend, long weekend, period end? | Cutover plan (load-bearing) |
| Who owns data cleansing? | Named business owners per domain? | Open items, risks |

## D4. Reporting and analytics

| Ask | Probe | Decides |
|---|---|---|
| Which reports are operational and which analytical? | Do you use Export to Data Lake or BYOD today? | Fabric link, Synapse Link, deprecations |
| Who builds reports? | Power BI skills in house? | Handoff to `fabric-powerbi-architect` |

## D5. AI and agents

| Ask | Probe | Decides |
|---|---|---|
| Which tasks would you hand to an agent first? | Reconciliation, supplier follow up, expense, time entry, collections? | Prebuilt agents versus custom agents |
| Who would supervise the agent and approve its actions? | What may it never do alone? | Security role for the agent identity |
| Which agent clients do you use? | Copilot Studio, Microsoft 365 Copilot, Foundry, GitHub Copilot? | Allowed MCP clients, credit billing |

## E1. Security and compliance

| Ask | Probe | Decides |
|---|---|---|
| Do you have segregation of duties rules? | Who audits them? | Security role design |
| Are standard roles acceptable, or will you build custom roles? | Who will maintain them? | License impact |
| Audit requirements for changes and data access? | Retention periods? | Logging, Application Insights, archive |

## E2. Team

| Ask | Probe | Decides |
|---|---|---|
| Who implements (partner, in house) and who supports after go-live? | Is there a Microsoft FastTrack engagement? | Delivery model |
| Who owns ALM and releases? | Azure DevOps today? | Pipelines |

## E3. Constraints, risks and success

| Ask | Probe | Decides |
|---|---|---|
| Budget range and phasing? | Is a phased go-live by entity or process acceptable? | Phasing |
| What worries you most? | Previous ERP project experience? | Risk register |
| How will we know it worked six months after go-live? | Who measures? | Success measures |
