# Decision trees across the Microsoft stack

Rules of thumb for `select-solution`. Each branch names the deciding question, the usual answer, and the Microsoft Learn page to check before you commit. Where a Hero product architect exists, hand over for depth; where none exists yet, use Microsoft Learn and Microsoft's MCP servers directly and say so.

Work in this order: **name the kind of problem, then the outcome, then the behavior the solution needs, then the platform.** Choosing a product first and the outcome later is the most common way a pilot fails in its second quarter. The "outcomes, then behaviors, then platforms" order and the three kinds of AI problem below are paraphrased from the Microsoft AI Decision Framework (microsoft/Microsoft-AI-Decision-Framework, MIT).

## 0. What kind of problem is it?

| If people mean | It is usually | First stop |
|---|---|---|
| "Help our people get through meetings, mail and documents" | AI for people's own work | Microsoft 365 Copilot and its agents; adoption and governance, not a build |
| "Make our product or process smarter, answer customers, act on records" | AI as part of what the organization delivers | Business applications (Dynamics 365, Power Platform), Copilot Studio or Microsoft Foundry |
| "Build software faster, or let a team without developers get an app" | AI for building software | GitHub Copilot for engineering teams; Power Platform with AI skills for makers |

Getting this wrong imports the wrong budget, governance and skills. Confirm it with the sponsor before going further.

## 1. Should this be an agent at all?

Microsoft's [AI agent adoption strategy](https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/technology-solutions-plan-strategy) separates three cases:

- **Fixed, predictable steps** (route an invoice by vendor code): traditional automation, Power Automate or workflows. No reasoning needed.
- **Answers from organizational knowledge** (an HR policy assistant): retrieval-augmented generation in Microsoft 365 Copilot, Copilot Studio or Foundry.
- **Reasoning and deciding or coordinating actions**: an agent, with human approval for higher-risk actions.

Then: **does a prebuilt agent already do it?** Microsoft 365 Copilot agents, Dynamics 365 agents, Fabric data agents, GitHub Copilot agents. Prefer prebuilt when it meets the need; build only when it does not.

## 2. Where should a custom agent be built?

| Deciding question | Points to |
|---|---|
| Users live in Microsoft 365 Copilot or Teams, mostly need grounded answers, built by business users | Agent Builder in Microsoft 365 Copilot (declarative agents) |
| Low code, many channels (Teams, web, phone), topics, actions, connectors, managed platform | Copilot Studio; choose the harness (standard for scripted flows, Microsoft Copilot harness for reasoning-heavy work), see [harnesses overview](https://learn.microsoft.com/microsoft-copilot-studio/harnesses-overview) |
| Pro-code orchestration, custom models, fine control of hosting and evaluation | Microsoft Foundry |
| Direct control of infrastructure beyond managed platforms | Azure infrastructure (containers, GPUs) |

Depth for each answer: Agent Builder, declarative agents and Copilot Studio go to `copilot-agents-architect`; Microsoft Foundry goes to `foundry-agents-architect`; governance for any of them goes to `ai-governance-architect`.

Also weigh who owns and supports it after launch, and whether it will outgrow simple questions and answers (Elliot Margot, PnP blog, May 21, 2026, credited in `community-credits.md`). An organization can run more than one platform; avoid adding platforms without a reason.

Billing differs: Copilot Studio meters Copilot Credits (with inclusions for Microsoft 365 Copilot licensed users acting interactively), Work IQ API use is usage-based and shares Copilot Credits, Foundry bills Azure consumption. Price every option with `estimate-licensing`; build the business case with `roi-and-tco`. For which context layer each agent needs (Work IQ, Fabric IQ, Foundry IQ, Web IQ), use `microsoft-iq-strategy`.

### 2a. Extend Microsoft 365 Copilot or build a custom agent?

Microsoft separates two ways to build for Microsoft 365 Copilot ([Compare declarative and custom engine agents](https://learn.microsoft.com/plugins/agents-overview); [Declarative agent architecture](https://learn.microsoft.com/plugins/declarative-agent-architecture)):

| Deciding question | Extend (declarative agent on Copilot's orchestrator and models) | Build (custom engine agent: your orchestrator and models) |
|---|---|---|
| Where do users work? | Inside Microsoft 365 apps (Copilot Chat, Teams, SharePoint, Outlook) | Also outside Microsoft 365, or in group settings such as a Teams channel or meeting |
| What does it mostly do? | Retrieve and summarize, assisted actions through API or MCP plugins, document help | Complex workflows with exact business rules, multiple system integrations, durable processes with ordering, retries and transactions |
| Who starts the interaction? | The user | The user or the agent (proactive and autonomous triggers) |
| Models | Copilot's models | Your choice, including small, fine-tuned or industry models |
| Compliance and responsible AI | Inherits Microsoft 365 security, compliance and responsible AI controls | You own them |
| Tooling | Agent Builder (low code), Work IQ Dev Tools for supported pro-code scenarios | Copilot Studio (low code) or Microsoft 365 Agents SDK, Teams SDK, Microsoft Foundry and Agent Framework (pro code) |
| Hosting cost | None beyond Copilot licensing and any metered actions | Your hosting, models and orchestration |

Before either: Microsoft says you don't need a new agent when an existing Microsoft experience or approved agent already meets the outcome ([Declarative agents](https://learn.microsoft.com/plugins/overview-declarative-agent)). A declarative agent can still be the conversational front end while a service owns a durable process. The CAF decision tree points Microsoft 365 Copilot customers who need domain skills to Microsoft 365 Copilot extensibility first, Copilot Studio to automate business functions, and Foundry for pro-code development ([AI adoption](https://learn.microsoft.com/azure/cloud-adoption-framework/ai/strategy)).

### 2b. One agent or several? Multi-agent patterns across the stack

**Start with one agent.** CAF says to start with a multi-agent system only when the use case crosses security or compliance boundaries, involves multiple teams, or is known to grow; otherwise test a single agent first ([Organizational readiness for AI agents](https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/organizational-readiness)). Microsoft's Foundry reference architecture adds three more signals: requests span distinct expertise, information needs different permission levels, or different steps benefit from different models. Multi-agent designs add coordination complexity and latency ([Baseline Microsoft Foundry chat reference architecture](https://learn.microsoft.com/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat)). Avoid both over-delegation (an agent per small task) and one monolithic agent ([Agent design framework](https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-design-canvas-framework)).

**Choose the coordination style.** Deterministic, workflow-oriented chains for strict ordering, approvals and auditability (Power Automate, Azure Logic Apps, Copilot Studio topics, Agent Framework workflows); LLM-orchestrated delegation for open-ended requests with no fixed path ([Workflow-oriented multi-agent patterns](https://learn.microsoft.com/agents/architecture/multi-agent-workflow-oriented); [Single-agent and multi-agent architectures in contact centers](https://learn.microsoft.com/dynamics365/guidance/resources/contact-center-multi-agent-architecture-design)). The Azure Architecture Center names sequential, concurrent, group chat, handoff and magentic orchestration ([AI agent orchestration patterns](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)).

**Where the pieces run.**

| Platform | How agents call agents | Notes |
|---|---|---|
| Microsoft 365 Copilot | Users reach declarative and custom engine agents in Copilot; custom engine agents support agent-to-agent communication | Prebuilt Microsoft 365 agents first |
| Copilot Studio | Child agents (inline), connected Copilot Studio agents, and external agents: Foundry agents, Fabric data agents, Microsoft 365 Agents SDK agents and any A2A agent ([Add other agents overview](https://learn.microsoft.com/microsoft-copilot-studio/authoring-add-other-agents); [Connected agents overview](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/authoring-add-other-agents)) | Foundry, Fabric and Agents SDK connections are preview on the standard harness; check status before committing. Routing relies on distinct descriptions; follow Microsoft's multi-agent checklist ([Multi-agent orchestration patterns](https://learn.microsoft.com/microsoft-copilot-studio/guidance/multi-agent-patterns)) |
| Microsoft Foundry | A2A tool (A2A protocol v1.0 generally available), MCP tools, hosted agents running Microsoft Agent Framework workflows ([Connect to an A2A agent endpoint](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent)) | Foundry is retiring its visual workflows on December 1, 2026; Microsoft recommends Agent Framework, Azure Logic Apps or direct A2A instead ([Build a workflow in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/workflow)). The classic Connected Agents tool isn't available in the new Foundry Agent Service |
| Dynamics 365 and Fabric | Prebuilt agents and Fabric data agents act as specialist agents behind a Copilot Studio or Foundry orchestrator | Business data stays governed in its system |

**Open protocols.** Use **A2A** (Agent2Agent) when one agent delegates a task to another agent, including agents on other frameworks or hosted outside Copilot Studio; use **MCP** (Model Context Protocol) when an agent needs tools or resources; use custom connectors or HTTP for plain APIs; use the Activity Protocol for Microsoft 365 Agents SDK agents ([Connect an agent over A2A](https://learn.microsoft.com/microsoft-copilot-studio/add-agent-agent-to-agent)). Work IQ itself exposes A2A, MCP and REST endpoints. Every cross-platform call needs authentication designed per endpoint, least-privilege tool access and an owner for each agent in the chain.

**Governance for multi-agent systems.** Each agent gets its own identity and registry entry; the orchestrator never widens a user's access; audit spans the whole chain; responsible AI review covers the composed behavior, not each agent alone (`validate-architecture`, section 9; depth with `ai-governance-architect`).

## 3. Business applications: which Dynamics 365 or Power Platform?

| Deciding question | Points to | Depth |
|---|---|---|
| Small or mid-sized company that needs finance, sales, purchasing, inventory, projects, light manufacturing and service in one system | **Dynamics 365 Business Central** ([overview](https://learn.microsoft.com/dynamics365/business-central/welcome)) | `d365-business-central-architect`; Microsoft Learn, Business Central MCP, AL MCP |
| Enterprise finance, multi-entity, complex supply chain, manufacturing, warehousing at scale | **Dynamics 365 Finance and Supply Chain Management** | `d365-finance-operations-architect`; Learn, ERP MCP, `dataverse` plugin `erp-sql` and `erp-xpp` |
| Project-based business: estimating, resourcing, time and expense, project billing | **Dynamics 365 Project Operations** (choose the deployment type with the customer's ERP) | `d365-project-operations-architect`; Learn |
| Selling: leads, opportunities, forecasting, sales agents | **Dynamics 365 Sales** | `d365-sales-architect`; Learn, Sales MCP server |
| Service: cases, knowledge, routing, contact center | **Dynamics 365 Customer Service / Contact Center** | `d365-customer-service-architect`; Learn, CX MCP Server for Service |
| Work orders, scheduling, technicians in the field | **Dynamics 365 Field Service** | `d365-field-service-architect`; Learn |
| Hire to retire: workers, leave, benefits, compensation | **Dynamics 365 Human Resources** | `d365-human-resources-architect`; Learn, ERP MCP |
| A process that no Dynamics 365 app models well, or a light layer on top of one | **Power Platform** (custom apps, automation, Power Pages, Copilot Studio) | `power-platform-architect` |

Rules that change the answer:
- **Extend before you build.** If a Dynamics 365 app covers most of the process, extending it in its Dataverse environment beats a parallel custom app. Check the Dynamics 365 license's use rights for custom apps in the [Dynamics 365 Licensing Guide](https://go.microsoft.com/fwlink/?LinkId=866544).
- **Integration pattern is a decision, not a detail.** Microsoft's implementation guide treats Power Platform and Dataverse as the preferred integration platform for Dynamics 365 apps, with finance and operations integrating through data entities and patterns such as dual-write or virtual tables ([choose a platform](https://learn.microsoft.com/dynamics365/guidance/implementation-guide/integrate-other-solutions-choose-platform)).
- **Business Central and Microsoft 365:** people with eligible Microsoft 365 licenses can read Business Central data shared with them in Teams, so not every occasional reader needs a Business Central license ([access with Microsoft 365 licenses](https://learn.microsoft.com/dynamics365/business-central/admin-access-with-m365-license)).

## 4. Integration and custom code

| Need | Points to |
|---|---|
| Business-user automation across SaaS connectors | Power Automate |
| IT-owned, high-volume or enterprise integration (B2B, VNet, long-running) | Azure Logic Apps, Azure Functions, Azure Service Bus ([Logic Apps overview](https://learn.microsoft.com/azure/logic-apps/logic-apps-overview)) |
| A web or mobile front end beyond low code, with pro developers | Power Apps code apps (if staying on Power Platform) or Azure App Service and GitHub |
| Engineering productivity | GitHub Copilot, with `hypervelocity-engineer` for the delivery workflow |

When you choose Azure, validate against an [Azure landing zone](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/) and the [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/).

## 5. Data and reporting

| Need | Points to | Depth |
|---|---|---|
| Reports on one business app's data for its users | Power BI on that app's data | `fabric-powerbi-architect` |
| Analytics across Dynamics 365, Dataverse and other sources without ETL | Link to Microsoft Fabric plus a lakehouse | `fabric-powerbi-architect` |
| Broad report distribution to many viewers | Fabric capacity F64 or larger (free viewers), otherwise Pro or PPU per viewer ([Fabric licenses](https://learn.microsoft.com/fabric/enterprise/licenses)) | `fabric-powerbi-architect` |
| Agents that answer questions over governed Power BI data | Fabric IQ | `fabric-powerbi-architect` |

## 6. For any choice: three questions about the product's lifecycle

Before recommending, check and record:
1. **Lifecycle stage:** generally available, preview or deprecated? Previews are not for production commitments.
2. **Deadlines:** is a migration or end of sale announced (for example Power Apps per app for new customers, Dataverse for Teams, unmanaged developer environments, the CoE Starter Kit)?
3. **Governance path:** which admin center, policy and audit controls apply (Power Platform admin center, Microsoft 365 admin center, Agent 365, Purview, Azure Policy)?

This framing follows the Microsoft AI Decision Framework; the facts come from the product's own Learn pages.
