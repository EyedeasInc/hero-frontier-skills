# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Outcome, sponsor and business model

| Ask | Probe | Decides |
|---|---|---|
| What outcome makes this worth doing? | Margin visibility, utilization, days from work to invoice, forecast accuracy? Today's number? | Success measures |
| What kinds of projects do you run? | Billable services, fixed price delivery, internal or capital projects, project-based field work, engineer to order? | Deployment type, investment projects, Field Service integration |
| Do projects consume stocked inventory or production orders? | How much of project cost is materials from your own stock? | Integrated with ERP versus manufacturing scenarios |

## A2. Legal entities, countries, currencies

| Ask | Probe | Decides |
|---|---|---|
| How many legal entities and countries deliver or bill projects? | Do resources work across entities? | Intercompany, dual-write company scope |
| Which currencies do you quote, cost and invoice in? | Exchange rate source? | Price lists per currency, ERP tax and rates engine |

## A3. Finance and ERP landscape

| Ask | Probe | Decides |
|---|---|---|
| Which system posts revenue, calculates sales tax and issues final invoices today? | Is it changing in the next two years? | Core versus integrated with ERP |
| Do you run Dynamics 365 Finance, Supply Chain Management or Business Central? | Do you use Project management and accounting today? | Integrated deployment, move to the modern architecture, Business Central option |
| Who owns revenue recognition and project accounting? | IFRS 15 or ASC 606 policies? | Finance requirement |

## A4. Personas and counts

| Ask | Probe | Decides |
|---|---|---|
| How many project managers, resource managers, salespeople doing project quotes, project accountants? | Monthly active or headcount? | Full Project Operations licenses |
| How many people only enter time, expenses and approvals? | Do any also need to see project financials? | Team Members versus full |
| Do subcontractors or partners record time in your system? | Contacts or users? | Subcontracting, licensing |

## B1. Opportunity to quote

| Ask | Probe | Decides |
|---|---|---|
| How do you go from an opportunity to a signed quote? | Estimates from a WBS or from role hours? Who approves? | Quote design, Dynamics 365 Sales use |
| Do you revise quotes often after sending them? | Who keeps the history? | Quote revisions |

## B2. Contract types and billing methods

| Ask | Probe | Decides |
|---|---|---|
| Which contract types do you sell: time and material, fixed price, milestones, retainers or advances? | Share of revenue for each? | Contract line billing methods |
| Do customers cap time and material work? | Hard cap or warning? | Not-to-exceed limits |
| Do several customers ever fund one project? | Split by percentage? | Multicustomer contracts |

## B3. Pricing and costing

| Ask | Probe | Decides |
|---|---|---|
| What decides a bill rate and a cost rate today: role, resource, organizational unit, location, overtime? | How many distinct rates? | Pricing dimensions |
| Amount based or markup based pricing? | Transfer pricing between units? | Amount or markup dimensions |
| How often do rates change, and are customer specific rates common? | Date effectivity? | Price list design (no overlapping dates) |

## C1. Planning and WBS

| Ask | Probe | Decides |
|---|---|---|
| How big is your largest project in tasks and people? | Any above 3,000 tasks or 1,000 resources? | Project for the web engine versus external scheduling |
| What do project managers use today: Project Online, Project desktop, Planner, spreadsheets? | Project Online retired September 30, 2026; what happened to its data? | Migration, Planner premium |
| Waterfall, agile or both? | Boards, sprints? | Planning views |

## C2. Resourcing

| Ask | Probe | Decides |
|---|---|---|
| Who assigns people to projects: project managers, a central resourcing team, or both? | Can project managers book directly? | Central versus hybrid mode |
| Do you plan with roles before you know names? | When are names confirmed? | Generic resources and requests |
| Do you record skills and proficiency? | Who keeps them current? | Skills matching |
| Do the same people also do field service or support work? | Shared calendars? | Universal Resource Scheduling across apps |

## C3. Field or service work on projects

| Ask | Probe | Decides |
|---|---|---|
| Do technicians perform work orders that are billed through projects? | Field Service in use or planned? | Field Service and Project Operations integration |

## D1. Time entry and approvals

| Ask | Probe | Decides |
|---|---|---|
| How often do people submit time, and how late is it today? | Weekly, daily? Mobile? | Time entry, Time Entry Agent, mobile app |
| Who approves time and expenses? | Project approver versus line manager for non-project time? | Approval design, Approvals Agent |

## D2. Expenses and materials

| Ask | Probe | Decides |
|---|---|---|
| How are project expenses captured and reimbursed today? | Receipt capture, policies, credit card feeds? | Core basic expenses versus Finance expense management, Expense Agent |
| Do projects consume materials? | From stock or purchased for the project? | Material usage, procurement |

## D3. Invoicing, tax, revenue recognition, intercompany

| Ask | Probe | Decides |
|---|---|---|
| How many invoices per month, and how long from period end to invoice? | Who reviews before sending? | Proforma process, billing hub |
| Where is sales tax calculated? | Multiple jurisdictions? | ERP choice |
| Do you recognize revenue over time on fixed price projects? | Which method? | Finance requirement |
| Do resources from one entity work on projects of another? | How is that charged? | Intercompany |

## E1. Licenses and Dynamics 365 estate

| Ask | Probe | Decides |
|---|---|---|
| Which Dynamics 365, Microsoft 365, Project or Planner licenses do you hold? | Counts and renewal dates? | Licensing baseline, attach |
| Is there an existing Dataverse environment with Sales, Customer Service or Field Service? | Same environment? | Environment design |

## E2. Environments, regions, ALM

| Ask | Probe | Decides |
|---|---|---|
| Which region must the data stay in? | Is Project Operations available there? | Region |
| Who configures and supports: a partner, internal IT? | Release cadence? | ALM |

## E3. AI and agents

| Ask | Probe | Decides |
|---|---|---|
| Where would AI help most: building WBS, time capture, approvals, receipts? | Are production-ready previews acceptable? | Copilot features, agents |
| Do users hold Microsoft 365 Copilot licenses? | Will agents run autonomously? | Copilot Credit cost |

## E4. Reporting

| Ask | Probe | Decides |
|---|---|---|
| Which project reports do executives and PMs read? | Utilization, backlog, WIP, margin? | Hand to `fabric-powerbi-architect` |

## F. Delivery and data migration

| Ask | Probe | Decides |
|---|---|---|
| Which projects will still be open at go-live? | Migrate open projects with actuals, or finish them in the old system? | Migration scope |
| What is the deadline and what drives it? | Fiscal year, system retirement? | Phasing |
| What could stop this project? | Rate data quality, finance readiness, resource data? | Risks |
