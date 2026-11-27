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

Also weigh who owns and supports it after launch, and whether it will outgrow simple questions and answers (Elliot Margot, PnP blog, May 21, 2026, credited in `community-credits.md`). An organization can run more than one platform; avoid adding platforms without a reason.

Billing differs: Copilot Studio meters Copilot Credits (with inclusions for Microsoft 365 Copilot licensed users acting interactively), Work IQ API use is usage-based and shares Copilot Credits, Foundry bills Azure consumption. Price every option with `estimate-licensing`.

## 3. Business applications: which Dynamics 365 or Power Platform?

| Deciding question | Points to | Depth |
|---|---|---|
| Small or mid-sized company that needs finance, sales, purchasing, inventory, projects, light manufacturing and service in one system | **Dynamics 365 Business Central** ([overview](https://learn.microsoft.com/dynamics365/business-central/welcome)) | No Hero architect yet: Microsoft Learn, Business Central MCP, AL MCP |
| Enterprise finance, multi-entity, complex supply chain, manufacturing, warehousing at scale | **Dynamics 365 Finance and Supply Chain Management** | No Hero architect yet: Learn, ERP MCP, `dataverse` plugin `erp-sql` and `erp-xpp` |
| Project-based business: estimating, resourcing, time and expense, project billing | **Dynamics 365 Project Operations** (choose the deployment type with the customer's ERP) | No Hero architect yet: Learn |
| Selling: leads, opportunities, forecasting, sales agents | **Dynamics 365 Sales** | No Hero architect yet: Learn, Sales MCP server |
| Service: cases, knowledge, routing, contact center | **Dynamics 365 Customer Service / Contact Center** | No Hero architect yet: Learn, CX MCP Server for Service |
| Work orders, scheduling, technicians in the field | **Dynamics 365 Field Service** | No Hero architect yet: Learn |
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
| Engineering productivity | GitHub Copilot |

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
