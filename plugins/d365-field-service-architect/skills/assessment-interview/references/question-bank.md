# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Outcome, sponsor and service model

| Ask | Probe | Decides |
|---|---|---|
| What outcome makes this worth doing, in one sentence? | Which number moves: first-time fix rate, travel time, SLA breaches, invoice lag? What is it today? | Success measures (F3) |
| What kinds of work do you do in the field? | Break-fix, preventive maintenance, installation, inspections, project-based work? Share of each? | Agreements, incident types, Project Operations need |
| Who sponsors this and who signs off the design? | Who can say no late in the project? | Decision owners |

## A2. Personas and counts

| Ask | Probe | Decides |
|---|---|---|
| How many dispatchers, technicians, service managers and back office staff? | Headcount or monthly active? Seasonal peaks? | License counts |
| Do contractors or partner companies do any of the work? | Do they sign in to your systems today, and with which accounts? | Contractor licenses, B2B guests, portal |
| Who creates work orders today: a call center, customers, sales, systems? | Do those people need the Field Service app or only to raise a request? | Which users need Field Service licenses |
| Which Dynamics 365 or Power Platform licenses do these people already hold? | Customer Service, Sales, Project Operations, Power Apps Premium? | Base versus attach, existing environments |

## A3. Current process and pain

| Ask | Probe | Decides |
|---|---|---|
| Walk me through one job from request to invoice. | Where does it wait, and for whom? | What to fix first |
| How often does a technician arrive without the right part or skill? | How do you know today? | Incident types, characteristics, truck stock |
| What happens when a job runs over or a technician calls in sick? | Who reschedules, and how long does it take? | Scheduling approach |

## B1. Work order sources and lifecycle

| Ask | Probe | Decides |
|---|---|---|
| Where do jobs come from: cases, agreements, sales orders, IoT alerts, a customer portal? | Volumes per month per source? | Work order creation design, Customer Service, Power Pages |
| Which statuses matter to you between new and closed? | Who needs to see each change? | Work order and booking status design |
| Must a supervisor review or sign off completed work? | Customer signature on site? | Service tasks, inspections, service reports |

## B2. Incident types, service tasks, inspections

| Ask | Probe | Decides |
|---|---|---|
| What are your ten most common jobs? | For each: typical duration, parts, skills, checklist? | Incident types as playbooks |
| Do you have written procedures or safety checklists? | Paper, PDF, or nothing? Must they be signed? | Service tasks, inspections, Copilot inspection templates (preview) |
| How many distinct job types exist on paper versus in practice? | How many are actually used in a year? | Keeping the incident type list small |

## B3. Scheduling

| Ask | Probe | Decides |
|---|---|---|
| How many jobs per day, per territory, and how many technicians? | How many change on the day? | Schedule board versus Resource Scheduling Optimization versus Scheduling Operations Agent |
| What decides who gets a job: skills, territory, preferred technician, customer time window? | Are skills and certifications recorded anywhere? | Characteristics, territories, preferences |
| Do any jobs need several people, equipment or multiple days? | How often? | Requirement groups, multiday requirements (not supported by the Scheduling Operations Agent preview) |
| Would you let the system schedule automatically overnight or intraday? | Who must approve the result? | Optimization schedules, review before apply |

## C1. Devices and connectivity

| Ask | Probe | Decides |
|---|---|---|
| Which devices do technicians use: iOS, Android, Windows? Company or personal? | Shared devices across shifts? | Mobile app platform, Intune policies |
| Where is there no signal: basements, rural areas, plants, abroad? | How long can a technician be offline? | Offline-first profile, sync intervals |
| Are data plans limited? | Would Wi-Fi only sync for large downloads be acceptable? | Sync settings, image sizes |

## C2. Offline work

| Ask | Probe | Decides |
|---|---|---|
| What must a technician be able to do with no signal? | Update status, record time, use parts, capture photos, take signatures, read manuals? | Offline profile tables and scripts |
| Which steps run automation today that must happen on the device? | Can they wait until the next sync? | Offline JavaScript versus cloud flows |
| When a dispatcher and a technician change the same job, whose change should win? | How often does it happen? | Conflict detection setting |

## C3. Device management and security

| Ask | Probe | Decides |
|---|---|---|
| Do you manage devices with Intune or another tool? | App protection, wipe on loss? | Intune design, licensing |
| What may a technician see about customers and assets? | Field-level restrictions? | Security roles, field security profiles |
| What happens when a technician leaves or a device is returned? | Who resets the app? | Leaver checklist |

## D1. Assets and preventive maintenance

| Ask | Probe | Decides |
|---|---|---|
| Do you track equipment at customer sites? | Where is that list today, and who keeps it current? | Customer assets, asset hierarchy |
| Which assets need recurring maintenance, and on what basis: time, usage, condition? | Contract-driven or regulation-driven? | Agreements, IoT |

## D2. Inventory, purchasing, returns

| Ask | Probe | Decides |
|---|---|---|
| Do technicians carry stock in vans? | Do you count it today? Who replenishes? | Warehouses, transfers, adjustments |
| Which system is the inventory system of record? | Finance and Supply Chain Management, Business Central, another ERP, none? | Inventory in Field Service versus ERP |
| How do you buy parts for a specific job and handle returns? | Purchase approval rules? Returns to vendor? | Purchase orders, RMA and RTV (none of which work offline) |

## D3. Pricing, billing and ERP

| Ask | Probe | Decides |
|---|---|---|
| How do you price work: price lists, agreements, fixed fees, time and material? | Minimum charges, rounding, not-to-exceed limits? | Price lists, Field Service price list items |
| Which system issues the invoice and posts to the ledger? | Is any work billed against projects? | Project Operations integration, ERP integration |
| Do you already run Dynamics 365 Finance, Supply Chain Management or Business Central? | Do you use the Field Service integration with finance and operations today? | Migration before February 28, 2027 |

## D4. Connected devices and IoT

| Ask | Probe | Decides |
|---|---|---|
| Do any assets send telemetry today? | Through which platform: Azure IoT Hub, IoT Central, a vendor cloud? | Connected Field Service with IoT Hub |
| What should happen when a device reports a fault? | Alert only, case, automatic work order? | IoT alert rules |

## E1. Licenses and Dynamics 365 estate

| Ask | Probe | Decides |
|---|---|---|
| Which Dynamics 365, Power Platform and Microsoft 365 subscriptions do you hold? | Counts and renewal dates? | Base versus attach, budget timing |
| Is there an existing Dataverse environment with Customer Service or Sales? | Same environment or separate? | Environment design |

## E2. Environments, regions, ALM

| Ask | Probe | Decides |
|---|---|---|
| Which region must the data stay in? | Any regulator or contract? | Environment region, preview feature availability |
| Who configures and who supports after go-live: a partner, internal IT, makers? | How often will you release? | ALM, sandbox on the release channel |

## E3. AI and agents

| Ask | Probe | Decides |
|---|---|---|
| Where would AI save the most time: summaries, status updates by voice, inspections, scheduling? | What does a wrong answer cost? | Copilot features, agents |
| Are preview features acceptable in production? | Who signs off? | Scheduling Operations Agent, Service Agent |
| Do users hold Microsoft 365 Copilot licenses? | Will agents run autonomously? | Copilot Credit cost |

## E4. Reporting

| Ask | Probe | Decides |
|---|---|---|
| Which reports do you run today, and who reads them? | Daily, weekly, monthly? | Hand to `fabric-powerbi-architect`; deprecated Field Service reports are not an option |

## F. Delivery

| Ask | Probe | Decides |
|---|---|---|
| What is the deadline and what drives it? | Contract renewal, system retirement, season? | Phasing |
| What could stop this project? | Data quality of assets and parts, device rollout, union rules, a dependency on ERP work? | Risk register |
| How will you know it worked three months after go-live? | Who reports it? | Success measures |
