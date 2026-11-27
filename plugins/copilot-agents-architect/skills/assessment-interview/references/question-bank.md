# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Outcome, sponsor and the work to change

| Ask | Probe | Decides |
|---|---|---|
| What work should be faster, cheaper or better, in one sentence? | How is it measured today, and what number would make this worth it? | Success measures (E3), ROI |
| Who sponsors this and who signs off the design and the budget? | Who pays the monthly credit bill, IT or the business unit? | Decision and budget owners |
| Is the goal broad Copilot adoption, one agent, or a portfolio of agents? | Which comes first if you can fund only one? | Scope, `adoption-plan` versus design skills |
| What happens if nothing is built? | Is there a date driven by a contract, a license renewal or a retiring system? | Priority |

## A2. Users, personas and licenses

| Ask | Probe | Decides |
|---|---|---|
| Who uses it: employees, frontline staff, partners, customers? | Do any sign in from outside your tenant, or anonymously? | Copilot Chat versus Copilot Studio external channel |
| How many people in each group, and how many are active in a month? | Seasonal peaks? Shift workers? | Volumes, license versus pay-as-you-go |
| Which hold Microsoft 365 Copilot today, and which only Copilot Chat? | Is more Microsoft 365 Copilot licensing planned, and for whom? | Which capabilities work, who is billed |
| Is usage-based billing (pay-as-you-go) set up in the Microsoft 365 admin center or Power Platform admin center? | Is there an Azure subscription and a billing policy owner? | Whether Copilot Chat users can use grounded agents |
| Are you in a commercial, GCC, GCC High or DoD cloud? | | Usage-based billing and tenant-data agents are not available in government clouds |

## A3. Current process and what good looks like

| Ask | Probe | Decides |
|---|---|---|
| Walk me through the work today, step by step. | Where does it wait, and for whom? | Whether an agent, a flow or Copilot as is fits |
| Which steps need judgment, and which follow fixed rules? | Which steps must never be improvised? | Topics or workflows versus reasoning; harness |
| What does a perfect answer or outcome look like? Give two real examples. | What is a bad answer that would cause harm? | Evaluation set, acceptance checks |
| Have people already tried Copilot Chat or Researcher for this? | What did it get wrong? | Whether a lower rung already works |

## B1. What the agent must do

| Ask | Probe | Decides |
|---|---|---|
| Should it answer questions, take actions, or complete a process end to end? | Which actions write to a system of record? | Rung and harness |
| Is the conversation structured (collect fields, route) or open (research, summarize)? | Must some answers be word for word? | Topics, classic answers, generative orchestration |
| Does it need to create or edit documents, or reason over large files? | How large, and how many per run? | Microsoft Copilot harness candidate |
| Could an existing Microsoft or partner agent do this? | Has anyone checked the Agent Store? | Prebuilt agent |

## B2. Where people meet it

| Ask | Probe | Decides |
|---|---|---|
| Where should people reach it: Copilot Chat, Teams, SharePoint, Word, Outlook, a website, phone? | Is it one channel or several? | Declarative agent versus Copilot Studio channels |
| Does it need to work in a Teams channel or meeting for a group? | | Custom engine agent candidate |
| Must it run outside Microsoft 365 (customer website, mobile app, telephony)? | Signed in or anonymous? | Copilot Studio or Customer Conversation harness |
| Should other agents or tools call it (MCP, A2A)? | | Publishing channels (some preview) |

## B3. Systems it must act on

| Ask | Probe | Decides |
|---|---|---|
| Which systems must it read from or write to? | Is there an API, a Power Platform connector, an MCP server? | Tools, API or MCP plugin, connector |
| Is there a system with no API that people operate through screens? | How often, and how stable are the screens? | Computer use (credits per step, Cloud PC cost) |
| Should a fixed process run as a flow rather than agent reasoning? | Does it need approvals or audit of each step? | Agent flows or workflows |
| Are there agents already built elsewhere (Foundry, another vendor)? | Do they speak A2A? | Connected agents, multi-agent design |

## B4. Autonomy, triggers and approvals

| Ask | Probe | Decides |
|---|---|---|
| Should it ever act without a person asking, for example on a new email, record or schedule? | What volume of events per day? | Event triggers; always billed |
| Whose identity does it act under: the user, the maker, its own account? | Who is accountable for what it does? | Authentication, governance hand off |
| Which actions need a person to approve first? | What is the cost of a wrong action? | Human-in-the-loop steps |
| What must happen when it cannot complete the task? | Escalate to whom, by what channel? | Fallback and escalation design |

## C1. Knowledge sources

| Ask | Probe | Decides |
|---|---|---|
| Which content should it answer from? List the sites, libraries, systems. | Who owns each, and when was it last reviewed? | Knowledge sources, owners |
| How fresh must answers be: real time, hourly, daily? | | SharePoint connector versus uploaded files (sync every four to six hours) |
| Is the content clean, current and not contradictory? | Would you trust a new hire who read only this? | Content clean-up before build |
| Is any content labelled confidential or highly confidential, or password protected? | | Indexing limits, governance hand off |
| Is there structured data in Dataverse, SQL or a line-of-business system? | Questions over records or over documents? | Dataverse knowledge, connectors, Work IQ business apps |

## C2. Permissions and oversharing

| Ask | Probe | Decides |
|---|---|---|
| Do today's SharePoint permissions reflect who should see what? | Any "everyone except external users" sites with sensitive content? | Oversharing remediation before rollout |
| Should every user see the same answers, or only what they can access? | | User authentication, permission-trimmed sources |
| Are sensitivity labels and DLP in use? | | Governance hand off |

## C3. Work IQ and connectors

| Ask | Probe | Decides |
|---|---|---|
| Does the agent need context from mail, calendar, Teams, people or files? | For the current user only, or across the org? | Work IQ, Microsoft 365 knowledge capabilities |
| Is content from other systems (ServiceNow, Salesforce, Confluence, Jira) needed? | Indexed copy or real-time? | Synced versus federated Copilot connectors |
| Has Work IQ been enabled in the tenant, and who controls its spending policy? | | Work IQ billing and admin controls |

## D1. Volumes

| Ask | Probe | Decides |
|---|---|---|
| How many conversations per month, and what share from Microsoft 365 Copilot licensed users acting as themselves? | Measured or guessed? | Billable credits |
| What does a typical conversation do: how many answers, actions, flow steps? | Can we sample ten real requests? | Credits per conversation |
| How many autonomous runs per month, and how many steps each? | | Always-billed credits |
| Any computer use runs? How many steps per run? | Standard or premium model? | Credits per step, Cloud PC hours |

## D2. Existing capacity and billing

| Ask | Probe | Decides |
|---|---|---|
| Do you own Copilot Studio capacity packs, a prepurchase plan, or pay-as-you-go? | How much is already consumed by other agents or Cowork? | Shared pool planning |
| Is capacity allocated to specific environments? | | Enforcement per environment |
| Do you have a quote for packs, the prepurchase plan or Microsoft 365 Copilot? | | A quote overrides the list prices in the calculator; the prepurchase plan needs one |

## D3. Budget and cost controls

| Ask | Probe | Decides |
|---|---|---|
| What monthly spend is acceptable for this agent? | Who is alerted when it is exceeded? | Spending policies, monthly agent limits |
| Must the agent keep running if capacity runs out? | | Pay-as-you-go overflow |

## E1. Builders and support

| Ask | Probe | Decides |
|---|---|---|
| Who builds it: a business owner, a maker team, pro developers, a partner? | Who maintains it in a year? | Rung and tooling |
| Who answers when the agent gives a wrong answer? | How do users report it? | Support model, feedback loop |

## E2. Environments and release

| Ask | Probe | Decides |
|---|---|---|
| Do you have development, test and production environments for Copilot Studio? | Managed Environments? Who administers them? | `agent-alm`, hand off to `power-platform-architect` |
| How will changes be tested before users see them? | Is there an evaluation set? | Quality gates |
| Low-code pipelines or Git with code review? | | Pipelines versus code-first ALM |

## E3. Adoption and success

| Ask | Probe | Decides |
|---|---|---|
| Who are the first users, and who are the champions? | Do champions have time allocated? | Pilot and champions plan |
| What training exists today for Copilot? | Prompting skills? | Enablement plan |
| How will you know it worked in 90 days? | Business measure, not license counts | Success measures, Copilot Analytics |

## E4. Governance and security (record, then hand off)

| Ask | Probe | Decides |
|---|---|---|
| Are there regulatory, residency or audit requirements for AI? | Who signs off Responsible AI review? | `ai-governance-architect` hand off |
| Who may publish agents, and who approves them? | | Admin approval flow |
| What data must the agent never use or reveal? | | Knowledge scoping, governance review |
