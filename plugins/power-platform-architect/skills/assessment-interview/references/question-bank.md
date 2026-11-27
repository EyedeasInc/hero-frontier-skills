# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Business outcome and sponsor

| Ask | Probe | Decides |
|---|---|---|
| What outcome would make this worth doing, in one sentence? | How will you measure it, and what is the number today? | Success measures (E3) |
| Who sponsors this and who signs off the design? | Who can say no late in the project? | Decision owners |
| What happens if nothing is built? | Is there a deadline driven by a contract, audit or system retirement? | Priority and constraints |

## A2. Users and personas

| Ask | Probe | Decides |
|---|---|---|
| Who uses it: employees, partners, customers, the public? | Do any of them sign in with accounts outside your tenant? | Power Pages versus Power Apps; guest access |
| How many people in each group, and how often? | Monthly active, not headcount. Seasonal peaks? | Per user versus pay-as-you-go; capacity |
| Where do they work: desk, field, shop floor, phone, offline? | What happens to the process when there is no signal? | Model-driven, canvas, code or native mobile |
| Which Microsoft licenses do they already hold? | Microsoft 365 only, or any Power Apps, Dynamics 365 or Microsoft 365 Copilot licenses? | Whether premium licensing is new cost |

## A3. Current process and pain

| Ask | Probe | Decides |
|---|---|---|
| Walk me through the process today, step by step. | Where does it wait, and for whom? | What to automate first |
| What is the exception path when an approver is away or a request is rejected? | Who handles it today and how do they know? | Flow design, escalation |
| Is "the same as today" the target, or just the current way? | Which steps exist only because of the old tool? | Scope and simplification |
| Do you have event logs from the systems involved? | Could process mining show the real paths? | Whether to start with `process-intelligence` |

## B1. Data

| Ask | Probe | Decides |
|---|---|---|
| Where does each kind of data live today? | Who owns it, and who may change it? | System of record per domain |
| Is this data captured for the first time, or pulled from somewhere else? | If pulled, how fresh must it be? | Dataverse tables, virtual tables, connectors |
| How many rows, files and attachments per year? | Any images, video or large documents? | Dataverse database and file capacity |
| Is any of it personal, financial, health or otherwise regulated? | Which countries do the people and the data sit in? | Security model, region, DLP |
| Do you need row-level or column-level restrictions? | By business unit, team, region, record owner? | Dataverse security design |

## B2. Interfaces

| Ask | Probe | Decides |
|---|---|---|
| What does each persona need to see and do? | Lists of records, a guided form, a dashboard, a conversation? | App surface per persona |
| Does any group need a public or partner website? | Signed in or anonymous? How many per month? | Power Pages and its licensing |
| Would a conversational agent help, and where would people reach it? | Teams, Microsoft 365 Copilot, a website, a phone line? | Copilot Studio harness and channel |
| Is there a design system or brand the app must follow? | Pixel-level control or standard look acceptable? | Canvas versus model-driven versus code app |

## B3. Automation and integration

| Ask | Probe | Decides |
|---|---|---|
| What starts each automated step: a record change, a schedule, a person, an email? | What volume per day, and what latency is acceptable? | Trigger type, licensing context, limits |
| Which systems must the solution read from or write to? | Is there an API? If not, is the system on premises? | Connectors, custom connectors, gateway, RPA |
| Must any automation run without a person signed in? | Does it act on behalf of the business rather than a user? | Process license, service principal |
| What happens when an integration fails? | Who is told, and how is it retried? | Error handling, monitoring |

## B4. AI use

| Ask | Probe | Decides |
|---|---|---|
| Where would AI save the most time: answering questions, reading documents, classifying, drafting? | What does a wrong answer cost? | Agent versus prompt versus none |
| What knowledge should the agent use? | SharePoint, Dataverse, websites, files? Who keeps it current? | Knowledge sources, grounding |
| Should the agent take actions, or only answer? | Which actions need a person to approve? | Tools, human in the loop |
| Do the users have Microsoft 365 Copilot licenses? | Will the agent run under their identity or autonomously? | Copilot Credit cost |

## C1. Existing licenses and estate

| Ask | Probe | Decides |
|---|---|---|
| What Microsoft 365, Power Platform, Dynamics 365 and Azure subscriptions do you have? | How many of each, and when do they renew? | Licensing baseline |
| Is there an existing Power Platform estate? | How many environments, apps, flows and makers? Who owns the default environment? | Environment and governance starting point |
| Do you have an Azure subscription you can bill pay-as-you-go to? | Who approves Azure spend? | Pay-as-you-go option |

## C2. Environments and regions

| Ask | Probe | Decides |
|---|---|---|
| One tenant or several (subsidiaries, test tenant)? | Will solutions move between tenants? | ALM tooling (pipelines do not cross tenants) |
| Which region must the data stay in? | Any regulator or contract that requires it? | Environment region |
| Who may create environments today? | Is environment routing on? | Environment strategy |

## C3. Volumes

| Ask | Probe | Decides |
|---|---|---|
| Monthly active users per app or site? | Peak month versus average? | License count or meter estimate |
| Flow runs and actions per day? | Any loops over large lists? | Power Automate limits, Process license |
| Agent conversations per month, and how many turns each? | Generative answers, actions, tenant graph grounding? | Copilot Credit estimate |

## D1. Security and compliance

| Ask | Probe | Decides |
|---|---|---|
| Which standards apply (for example ISO 27001, SOC 2, HIPAA, GDPR)? | Who confirms the control mapping? | Compliance design, to validate with specialists |
| Do you already have data policies (DLP) in Power Platform? | Tenant level or per environment? Which connectors are blocked? | Connector choices |
| Do you use customer managed keys, Lockbox or IP firewall? | Required, or nice to have? | Managed environment features |

## D2. ALM and team

| Ask | Probe | Decides |
|---|---|---|
| Who builds: makers, pro developers, a partner? | Who supports it after go-live? | App surface, ALM tooling |
| Do you use Azure DevOps or GitHub today? | Are there branch policies and release approvals? | Pipelines versus Build Tools versus GitHub Actions |
| How often will you release? | Is there a change advisory board? | Pipeline gates, delegated deployment |

## D3. Governance

| Ask | Probe | Decides |
|---|---|---|
| Is there a CoE or platform team? | How many hours a week do they have? | Governance operating model |
| What may makers do in the default environment? | Have you reviewed what already runs there? | Default environment policy |
| How do you find and retire apps and flows nobody owns? | Do you use the admin center Inventory and Actions pages? | Governance tooling |

## E. Delivery

| Ask | Probe | Decides |
|---|---|---|
| What is the deadline, and what drives it? | What is the smallest release that delivers value? | Phasing |
| What could stop this project? | Skills, budget, data quality, a dependency on another team? | Risk register |
| How will you know it worked, three months after go-live? | Who reports it? | Success measures |
