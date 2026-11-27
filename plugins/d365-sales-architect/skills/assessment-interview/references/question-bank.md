# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Business outcome, sponsor and sales motion

| Ask | Probe | Decides |
|---|---|---|
| What would make this CRM project worth it, in one sentence? | Which number moves (win rate, cycle time, forecast accuracy, seller hours), and what is it today? | Success measures (E3) |
| Who sponsors it and who signs off the design? | Who can say no late: sales leadership, finance, IT, the works council? | Decision owners |
| How do you sell: direct B2B, through partners, inside sales, field sales, transactional orders? | How long is a typical deal, and how many people touch it? | Process depth, Professional versus Enterprise |
| Why now? | Is a current CRM contract ending, a system retiring, a reorganization coming? | Deadline and constraints |

## A2. Personas and seats

| Ask | Probe | Decides |
|---|---|---|
| Who will use it: sellers, managers, sales operations, sales support, executives, partners? | For each group, do they create and update records, or mostly read? | License per persona (Sales, Team Members, Power Apps) |
| How many people in each group? | Named users, not monthly active: Dynamics 365 Sales is licensed per user. | Seat counts |
| Which Microsoft licenses do they hold today? | Microsoft 365 E3 or E5, Microsoft 365 Copilot, Teams Phone, any Dynamics 365 or Power Apps? | New cost versus existing, Sales agent data access |
| Do people outside the company need access? | Partners registering deals, distributors? | Power Pages or partner apps (hand to `power-platform-architect`) |

## A3. Current CRM and pain

| Ask | Probe | Decides |
|---|---|---|
| What do sellers use today to track deals? | Salesforce, another Dynamics organization, spreadsheets, nothing? | Migration scope (C3) |
| Where does it hurt most? | Data entry, forecast calls, lost hand-offs from marketing, quotes taking days? | Priorities and AI fit |
| How good is the data? | Duplicates, missing close dates or values, inactive accounts? | Migration effort; premium forecasting needs clean closed history |

## B1. Lead to opportunity

| Ask | Probe | Decides |
|---|---|---|
| Where do leads come from? | Web forms, events, marketing journeys, partners, purchased lists, LinkedIn? | Lead capture and integration (D3, D4) |
| Who qualifies a lead, and against what criteria? | Is there a scoring model today? Who decides it is sales ready? | Qualification design, Sales Qualification Agent fit |
| How are leads routed to sellers? | By territory, product, round robin, capacity? | Assignment rules, territories |
| Do some deals skip the lead stage? | Existing customers, renewals? | Business process flow design |

## B2. Opportunity to quote to order

| Ask | Probe | Decides |
|---|---|---|
| Do sellers quote products from a catalog, or write in services? | How many products, price lists, currencies? | Product catalog, price lists |
| Who approves discounts, and at what thresholds? | Does an approval need finance or legal? | Approval flows (`power-automate`) |
| Where do orders and invoices live after the deal is won? | Business Central, Supply Chain Management, another ERP? Who is the price master? | System of record for orders and prices (C1, D2) |
| Do quotes go out as documents? | Templates, e-signature, revisions? | Document generation and integration |

## B3. Forecasting, quotas and pipeline reviews

| Ask | Probe | Decides |
|---|---|---|
| How do you forecast today, and how often? | Monthly or quarterly, by manager, territory or product? | Forecast template (org chart, territory, product, custom rollup) |
| Do sellers submit their own numbers, with categories like Committed and Best case? | Do managers adjust them? | Forecast categories and adjustments |
| Do you want an AI prediction next to the human forecast? | Do you have more than a handful of closed opportunities with values and dates? | Premium forecasting (Sales Premium; region limits) |
| Are opportunities split across sellers or products? | Do you need revenue split by team member? | Custom rollup entity |

## B4. Seller productivity

| Ask | Probe | Decides |
|---|---|---|
| Do sellers follow a cadence of calls and emails? | How many records a month would sit in a sequence? | Sales accelerator; Enterprise capacity versus Premium |
| Do sellers call from Teams, and should calls be recorded and analysed? | Consent rules in your countries? Teams Phone in place? | Conversation intelligence, Teams Phone |
| Who knows whom matters for your deals? | Would insights from Exchange email help? | Relationship analytics (Premium for Exchange data) |
| Do sellers work on phones in the field? | Offline needs? | Dynamics 365 Sales mobile app versus the legacy mobile app |

## C1. Data domains and system of record

| Ask | Probe | Decides |
|---|---|---|
| Which system masters accounts and contacts? | Does the ERP create customers too? | Integration direction, duplicate rules |
| Which system masters products and prices? | Can sellers change prices? | Price master, dual-write or Business Central integration |
| Do you need more than the standard account, contact, lead and opportunity data? | What custom data does the business track? | Custom tables and columns (extend, do not duplicate) |

## C2. Organization structure, territories and visibility

| Ask | Probe | Decides |
|---|---|---|
| Who may see whose accounts and deals? | By region, division, team, owner only? | Business units, security roles |
| Do people work across divisions or regions? | A regional manager over several units, a shared inside sales team? | Matrix (modernized business units) versus hierarchical |
| Do managers need to see everything their reports see? | How deep is the reporting line? | Hierarchy security |
| Are some fields sensitive (margins, commission)? | Who may see them? | Column (field) security |

## C3. Migration

| Ask | Probe | Decides |
|---|---|---|
| How much history do you need to bring? | Open deals only, or closed history for forecasting models? | Migration scope, premium forecasting readiness |
| How many accounts, contacts, opportunities and activities? | Attachments? | Dataverse capacity, migration tooling |

## D1. Microsoft 365

| Ask | Probe | Decides |
|---|---|---|
| Is email on Exchange Online? | Any on-premises mailboxes? | Server-side synchronization, Dynamics 365 App for Outlook |
| Do sellers live in Outlook and Teams? | Would they rather work there than in the CRM? | Sales agent, Teams integration |
| Is Teams Phone in place, with Calling Plans or Direct Routing? | Numbers assigned to sellers? | Teams dialer and conversation intelligence |

## D2. ERP and order management

| Ask | Probe | Decides |
|---|---|---|
| Which ERP runs orders, inventory and invoices? | Business Central, Supply Chain Management, other? | Standard integration (Business Central) or dual-write (finance and operations apps), or custom |
| Should sellers see stock and credit status? | Real time or daily? | Integration pattern and latency |

## D3. Marketing and customer data

| Ask | Probe | Decides |
|---|---|---|
| Which marketing tool runs campaigns and forms? | Customer Insights Journeys, another platform? Any outbound marketing still in use? | Lead hand-off, consent ownership |
| Who owns consent and opt-outs? | Email and text message? | Consent sync design |
| Do you unify customer data across systems? | Customer Insights Data, a data warehouse? | Customer Card add-in, timeline integration |

## D4. LinkedIn Sales Navigator

| Ask | Probe | Decides |
|---|---|---|
| Do sellers use LinkedIn Sales Navigator today? | Which edition? | Advanced Plus or Relationship Sales needed for the integration |

## D5. Copilot and agents

| Ask | Probe | Decides |
|---|---|---|
| Which sellers have Microsoft 365 Copilot? | Plans to add more? | Sales agent data access (CRM only versus CRM plus Microsoft Graph) |
| Would you let an agent research and email leads on its own? | Who reviews what it sends, and in which countries? | Sales Qualification Agent mode, consent, Copilot Credits |
| Who will own the Copilot Credit budget? | Is pay-as-you-go through Azure acceptable? | Billing model |
| Do data policies block connectors today? | Dataverse, Copilot Studio, Direct Line channels? | Prerequisites for Copilot and the sales agents |

## E1 to E3. Platform and delivery

| Ask | Probe | Decides |
|---|---|---|
| What is the budget per seller, and does it include AI? | Is a list price estimate enough, or do you need a quote? | Licensing estimate |
| Which region and compliance rules apply? | Government cloud, France or India (premium forecasting is not available there)? | Region and feature availability |
| Who builds and supports it: your team, a partner, both? | Who owns admin after go-live? | ALM and support model |
| How will you know it worked six months after go-live? | Adoption measures? | Success measures |
