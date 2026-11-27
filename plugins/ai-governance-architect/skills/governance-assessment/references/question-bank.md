# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Sponsor, accountable roles and risk appetite

| Ask | Probe | Decides |
|---|---|---|
| Who is accountable for AI governance, by name? | Who can stop an agent going to production, and who can overrule them? | Accountability model (load-bearing 1) |
| Who holds the **AI Administrator** role today, and who holds **Global Administrator**? | Only those roles can approve agent requests and assign owners in the Microsoft 365 admin center. Is that the right group? | Admin operating model |
| How much risk will you accept for speed: may employees build and share agents freely? | What happened the last time a maker tool spread without control? | Zoned governance, sharing settings |
| Is there an AI council or review board? | How often does it meet, and what does it approve? | Responsible AI process (E2) |

## A2. Regulations and policies in force

| Ask | Probe | Decides |
|---|---|---|
| Which laws and standards apply: EU AI Act, ISO/IEC 42001, GDPR, HIPAA, sector rules? | Who in legal or compliance interprets them for AI? | Constraints, Compliance Manager templates |
| Do you have an AI use policy employees have signed? | Does it name approved tools, and what it says about third-party AI sites? | Policy pack baseline |
| Are there data residency or data movement restrictions? | Do any agents use features that move data across geographies? | Copilot Studio data movement settings, ADR |
| Are there records or legal hold obligations for chat and AI interactions? | Who is the records manager? | Retention and eDiscovery (D2) |

## A3. What success looks like

| Ask | Probe | Decides |
|---|---|---|
| In twelve months, what would prove governance is working? | Which number: agents with owners, incidents, rollout coverage, time to approve an agent? | Success measures |
| What would make you pause the Copilot or agent rollout? | Who decides to pause? | Rollout gates |

## B1. AI apps, Copilot and agents in use

| Ask | Probe | Decides |
|---|---|---|
| Which AI tools are in use: Microsoft 365 Copilot, Copilot Chat, Agent Builder, Copilot Studio, Foundry, SharePoint agents, Power Platform AI, others? | How do you know? Is there an export from the registry or the Power Platform inventory? | Inventory baseline |
| How many agents exist, roughly, per platform? | Have you looked at **Agents** > **All agents** > **Registry**? | Scale of the program |
| Are any agents autonomous (triggered, acting without a user present)? | What can they change, and in which systems? | Identity model, threat protection |
| Do agents use MCP servers, plugins or connectors to external systems? | Who approved those tools? | Tools governance |

## B2. Who builds and who owns

| Ask | Probe | Decides |
|---|---|---|
| Who builds agents: IT, pro developers, business makers, partners, everyone? | Is there a different path for each? | Zones and approval flow |
| Does every agent have an owner and a business sponsor? | What happens when the owner leaves? | Ownerless agent process, sponsors |
| How does an agent get published to the whole organization today? | Who approves, and how long does it take? | Request and approval flow |

## B3. Third-party and shadow AI

| Ask | Probe | Decides |
|---|---|---|
| Do you run agents on Amazon Bedrock, Google Vertex AI, n8n or other platforms? | Should they appear in one registry? | Registry sync, Agent ID integration |
| Do employees use public AI sites (ChatGPT, Gemini, DeepSeek) with work data? | Do you have evidence (Defender for Cloud Apps, DSPM for AI)? | Endpoint DLP, browser controls, policy |
| Do you have ChatGPT Enterprise, Claude Enterprise or other enterprise AI apps? | Should Purview see those interactions (pay-as-you-go)? | Purview collection policies, cost |

## B4. Licenses held today

| Ask | Probe | Decides |
|---|---|---|
| Which Microsoft 365 suites do users hold: E3, E5, Business Premium, E7? | For how many users each? | Eligible base for Agent 365 |
| How many Microsoft 365 Copilot licenses, and for whom? | Do Copilot users also need DLP that blocks labeled files (E5 class)? | DLP options, SAM inclusion |
| Do you hold Agent 365 or a trial? | Who would need it by role: owners, sponsors, admins, users of managed agents? | Licensing posture (load-bearing 5) |
| Entra ID P1 or P2? Entra Suite? Purview Suite? Defender Suite? | Any Security Copilot SCUs? | Conditional Access, risk policies |

## C1. Identity model for agents

| Ask | Probe | Decides |
|---|---|---|
| Do agents act on behalf of the signed-in user, as themselves, or both? | Which actions need app-only access? | Delegated versus autonomous identity |
| Should any agent have its own mailbox or Microsoft 365 licenses (agent user account)? | That is a Frontier preview capability today: is preview acceptable? | Agent user accounts |
| Who sponsors each agent identity, and what happens when they leave? | Can sponsorship move to a manager automatically? | Lifecycle workflows |
| Which resources may agents never touch? | How would you prove it to an auditor? | Conditional Access with custom security attributes |

## C2. Data estate and oversharing

| Ask | Probe | Decides |
|---|---|---|
| Have you run a data access governance report or a DSPM for AI data risk assessment? | What did it show about "Everyone except external users" and anyone links? | Oversharing position (load-bearing 4) |
| Which sites hold HR, finance, legal, M&A or executive content? | Who owns them, and are permissions reviewed? | Restricted Content Discovery, Restricted Access Control |
| Do you use Restricted SharePoint Search today? | It is retiring (new enablement blocked from July 31, 2026). What replaces it? | Migration to Restricted Content Discovery |
| Which knowledge sources do agents ground on (SharePoint, Dataverse, public web, files)? | Are any public websites allowed? | Copilot Studio data policies |

## C3. Labels, DLP and retention today

| Ask | Probe | Decides |
|---|---|---|
| Is there a sensitivity label taxonomy, and how much content is labeled? | Auto-labeling? Default labels on sites? | DLP for Copilot design |
| Which labels must Copilot and agents never summarize? | Who decided, and is it written down? | DLP rule per label |
| Which sensitive information types must never appear in prompts? | Have you seen the default Copilot DLP policy in simulation? | Prompt DLP |
| Are retention policies in place for Teams and Copilot interactions? | How long, and why? | Retention design |

## D1. Security operations and threat protection

| Ask | Probe | Decides |
|---|---|---|
| Does the SOC see AI agent alerts today? | Is the **Security for AI Agents** toggle on in Defender? | Threat protection baseline |
| Did anyone rely on Defender for Cloud Apps or Defender for Cloud for agent security before July 1, 2026? | Were real-time protection Block rules redefined in the new policy experience? | Transition gaps |
| Do you run Foundry models (Azure OpenAI) in production? | Is Defender for AI Services enabled on those subscriptions? | Model threat protection |
| Do saved hunting queries use `AIAgentsInfo`? | They must move to `AgentsInfo`. | SOC backlog |

## D2. Monitoring, audit, eDiscovery and records

| Ask | Probe | Decides |
|---|---|---|
| Is Purview Audit on? Who reviews AI activity? | Who may see prompt and response content (Content Explorer Content Viewer)? | Audit design, privacy |
| How long must AI interactions be kept, and for whom? | Any legal holds today? | Retention (load-bearing 6) |
| Do custom agents emit Agent 365 observability telemetry? | Developers must instrument it. Who owns that? | Observability gate |
| Do regulators or customers require Customer Lockbox? | Lockbox does not cover Copilot Studio audit telemetry or Agent 365 governance events. | Constraint, ADR |

## D3. Cost and consumption control

| Ask | Probe | Decides |
|---|---|---|
| Who pays for Copilot Credits and pay-as-you-go meters? | Chargeback by department? | Spending policies |
| Are there caps or alerts on consumption? | What happens when a cap is hit? | Cost management settings |

## E1. Rollout scope and timeline

| Ask | Probe | Decides |
|---|---|---|
| Who gets Copilot or agents first, and when? | Is the date fixed by contract or by enthusiasm? | Rollout waves |
| What must be true before each wave? | Who signs the gate? | Rollout gates |

## E2. Responsible AI process

| Ask | Probe | Decides |
|---|---|---|
| Is there an impact assessment for new AI use cases? | Based on the Microsoft Responsible AI Impact Assessment template or another framework? | Responsible AI review |
| Which uses are sensitive (employment, credit, health, legal, safety)? | Who reviews those? | Sensitive use escalation |
| How do users report a wrong or harmful answer? | Who triages it? | Feedback loop |

## E3. Risks and exceptions

| Ask | Probe | Decides |
|---|---|---|
| Which agents or teams need an exception to policy? | For how long, and who accepts the risk? | Exception register |
| What is the worst thing an agent could do here? | What would detect it, and how fast? | Risk register, threat model |
