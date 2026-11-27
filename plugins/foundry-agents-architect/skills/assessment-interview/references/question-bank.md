# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A0. Platform fit

| Ask | Probe | Decides |
|---|---|---|
| Who will build the agent and who supports it after launch? | Professional developers with Python or .NET, makers, a partner? | Foundry versus Copilot Studio |
| Where do users meet it: Teams, Microsoft 365 Copilot, a website, an app, a phone line, an API? | Is a custom user interface or API required? | Channel and runtime |
| Do standard connectors reach every system it must use? | Which systems need custom code, private network access or fine control? | Pro-code need |
| Do you need control of the model, grounding, evaluation pipeline or deployment target? | Is any of that a regulatory or contractual requirement? | Foundry need |

## A1. Outcome and sponsor

| Ask | Probe | Decides |
|---|---|---|
| What outcome makes this worth doing, in one sentence? | How is it measured today, and what number would count as success? | Success measures |
| Who sponsors it and who signs off the design and the risk? | Who can stop it late in the project? | Decision owners |
| What happens if the agent gives a wrong answer or takes a wrong action? | Who is harmed and how badly? | Risk tier, oversight |

## A2. Users, channels and volumes

| Ask | Probe | Decides |
|---|---|---|
| Who uses it: employees, partners, customers, the public? | Do they sign in, and with which identity provider? | Auth model, guardrail strictness |
| How many conversations or requests a month, and at what peak? | Seasonal or event peaks? Batch jobs? | Deployment type, quota, cost |
| What latency is acceptable for a response? | Is streaming acceptable? Voice? | Model size, provisioned versus standard |
| Which languages? | Any non-English safety requirements? | Model choice, Prompt Shields evaluation |

## A3. Task and success definition

| Ask | Probe | Decides |
|---|---|---|
| Walk me through one real task end to end. | Where does a person decide, and on what evidence? | Agent scope |
| What does a correct answer or completed task look like? | Can you give 20 real examples with expected results? | Evaluation dataset |
| What must it never do? | Topics, actions, data it must not reveal? | Guardrails, prohibited actions taxonomy |

## B1. Tasks and model needs

| Ask | Probe | Decides |
|---|---|---|
| Is the work mostly short answers, multistep reasoning, code, extraction to JSON, or classification? | How hard is the hardest 10 percent? | LLM, small model, reasoning model, model router |
| Does it read images, scanned documents, audio or video? | Does it generate images or video? | Multimodal models, Content Understanding, Speech |
| Must outputs follow a schema? | Who consumes the output downstream? | Structured outputs |
| Are there approved model providers or banned ones? | Data-processing terms per provider? | Model subset, catalog filter |

## B2. Knowledge and data sources

| Ask | Probe | Decides |
|---|---|---|
| Which sources must answers come from: SharePoint, Blob, databases, Fabric, the web? | Who owns each, and how fresh must it be? | Knowledge sources, indexed versus remote |
| Must users only see content they already have access to? | Are permissions in Entra ID, SharePoint ACLs, sensitivity labels? | Permission trimming |
| How much content, in what formats? | Tables, charts, handwriting, scans? | Content Understanding, enrichment |
| Is any data in Fabric or Power BI? | Who owns the semantic model? | Fabric IQ, handoff to fabric-powerbi-architect |

## B3. Actions, tools and systems

| Ask | Probe | Decides |
|---|---|---|
| Which actions does the agent take: read, create, update, send, pay, delete? | Which are irreversible? | Tool design, approvals |
| Which systems expose APIs, OpenAPI specs or MCP servers already? | Who runs those servers and can change their tools? | MCP, OpenAPI, functions, toolbox |
| Does it call other agents, inside or outside Foundry? | Over A2A? Owned by another team? | A2A tool, workflows |
| Must it remember users across sessions? | What may and may not be remembered, for how long? | Memory (preview), TTL, scope |

## B4. Autonomy and human oversight

| Ask | Probe | Decides |
|---|---|---|
| Does it run when a person asks, on a schedule, or on an event? | Who is accountable for an autonomous run? | Routines, oversight mode |
| Which actions need a human approval every time? | Who approves, and within what time? | require_approval, workflow human-in-the-loop |
| How does a person take over or stop it? | What is the kill switch? | Operations runbook |

## C1. Azure estate, subscriptions and regions

| Ask | Probe | Decides |
|---|---|---|
| Which subscriptions and landing zone will host it? | Is there an Azure AI landing zone or policy set already? | Resource placement |
| Which regions are allowed? | Are the models and Agent Service features you need in them? | Region, deployment type |
| Existing Azure OpenAI, AI Search or AI Services resources to reuse? | Classic hubs or projects to migrate? | Migration path |

## C2. Data residency and networking

| Ask | Probe | Decides |
|---|---|---|
| Must prompts and responses stay in a country, the EU or the US? | Is processing location or storage at rest the requirement? | Global, Data Zone or Standard |
| Must the endpoint be private? Must agent egress be private? | Do you control IP ranges, or is the space overlapping? | Private endpoint, BYO VNet, managed VNet |
| Do agents call on-premises or private systems? | Through which network path? | VNet injection, DNS |

## C3. Identity and access

| Ask | Probe | Decides |
|---|---|---|
| Will apps call Foundry with managed identity or keys? | Can local key auth be disabled? | Keyless design |
| Do tools act as the agent or on behalf of the signed-in user? | Which downstream APIs support OBO? | Agent identity, OAuth passthrough |
| Who may create agents, who may only call them? | Separate dev and prod access? | Foundry roles, Agent Consumer |

## C4. Volumes, latency and availability

| Ask | Probe | Decides |
|---|---|---|
| Tokens per request and requests per minute at peak? | From a prototype or a guess? | TPM quota, PTU sizing |
| Availability target and regional failover need? | What happens during a regional outage? | Multi-region design |
| Is latency variance a problem? | Any real-time or voice scenario? | Provisioned throughput |

## D1. Responsible AI risks and harms

| Ask | Probe | Decides |
|---|---|---|
| What harm could the agent cause to a user, a customer or the company? | Who reviews content risk? | Guardrail settings, red teaming |
| Does it read untrusted content: emails, web pages, uploaded files, MCP tool results? | Can that content steer actions? | Indirect attack controls |
| Does it handle personal, health or financial data? | Must it be redacted? | PII control, sensitive data leakage testing |

## D2. Evaluation and acceptance

| Ask | Probe | Decides |
|---|---|---|
| Who decides the agent is good enough to ship? | Against which thresholds? | Release gate |
| Do you have ground-truth answers? | Who writes and refreshes them? | Dataset strategy |
| How will regressions be caught after each change? | In CI, in production, both? | Continuous evaluation |

## D3. Observability and audit

| Ask | Probe | Decides |
|---|---|---|
| What must be logged for audit: prompts, tool calls, approvals? | Retention period, who can read it? | Tracing, Application Insights, protected tables |
| Who watches production and who is on call? | Alerts on what? | Monitoring dashboard, alerts |

## D4. Governance owner

| Ask | Probe | Decides |
|---|---|---|
| Who owns AI policy and risk acceptance? | Is there an AI governance board or architect? | Handoff to an AI governance architect by role |
| Are agents registered in an inventory? | Entra Agent Registry, Foundry Control Plane? | Fleet governance |

## E1. Team, skills and frameworks

| Ask | Probe | Decides |
|---|---|---|
| Which languages and frameworks does the team use? | Agent Framework, LangGraph, Semantic Kernel or AutoGen today? | Hosted agent framework, migration |
| Who owns the infrastructure: platform team or app team? | Bicep, Terraform, azd? | IaC and CI/CD |

## E2. CI/CD and environments

| Ask | Probe | Decides |
|---|---|---|
| How many environments: dev, test, prod? Separate subscriptions? | Who approves production? | Promotion path |
| GitHub Actions or Azure DevOps? | OIDC federated credentials allowed? | Pipeline design |

## E3. Budget, constraints, risks

| Ask | Probe | Decides |
|---|---|---|
| Is there a monthly budget or cost cap? | Hard block or alert? | Cost controls, model router mode |
| Do you have an enterprise agreement or negotiated Azure prices? | Who can run the pricing calculator or get a quote? | cost-estimate inputs |
| What would make this project fail? | Deadline, skills, data quality? | Risk register |
