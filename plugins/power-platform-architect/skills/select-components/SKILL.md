---
name: select-components
description: "Choose the Power Platform components for a solution and explain the trade-offs: model-driven, canvas, code app or native mobile app; Power Pages for external users; Power Automate cloud flows, desktop flows or agent flows; Dataverse versus SharePoint or another system of record; Copilot Studio agents (standard or Microsoft Copilot harness) versus AI prompts versus Microsoft 365 Copilot; when to step outside Power Platform to Dynamics 365, Azure or Fabric. Produces a composed recommendation per persona and capability, each choice tied to a requirement and a Microsoft Learn source, then names the official Microsoft plugin that builds it. WHEN: which Power Platform component should I use, canvas vs model-driven, code app vs canvas, Power Apps vs Power Pages, Dataverse vs SharePoint, should this be a Copilot Studio agent, prompt or agent, Power Automate or Logic Apps, recommend an architecture, solution design."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Select Power Platform components

Recommend one composed solution. Real solutions combine parts: a place to capture data, a back office to work it, automation between them, maybe an agent for the questions that interrupt everyone, and reporting. Lead with that composition in business terms, then show the reasoning.

Every component you include must serve a named requirement. Do not add parts to look complete.

## Inputs

1. Read the assessment file (`<customer>-pp-assessment.md`) if the `assessment-interview` skill produced one. Use only what it records as decisions or constraints as firm inputs; treat assumptions as assumptions and say so in the recommendation.
2. If there is no assessment, ask at most five questions that change the answer (who uses it and where, where the data lives, external access, offline need, who builds and supports it). If the user cannot answer, state the assumption you are making and mark it in the output. Do not silently guess.

## Decision guide

Apply these in order. Each row is a rule of thumb, not a law; the reason column is what to explain to the customer. Microsoft Learn sources are in `../../references/community-credits.md`.

### Data: system of record

| Situation | Choose | Reason |
|---|---|---|
| Relational business data, security by role or row, auditing, more than simple lists | **Dataverse** | Security roles, business units, row and column security, auditing, solutions for ALM. Needs premium licensing for every user. |
| Simple lists for Microsoft 365 users, low sensitivity, standard connectors only | SharePoint lists | Covered by Microsoft 365 licenses. Weak relational model, delegation limits, permissions at list or item level only. |
| Data already mastered in an ERP, SQL or line-of-business system | Keep it there; use connectors or virtual tables | Avoid a second copy. Plan latency, write-back and API limits. |
| Dynamics 365 is in place | Use its Dataverse environment and tables | Extend before you duplicate. Check Dynamics 365 license use rights for custom apps. |
| Analytics over large history | Link to Microsoft Fabric | Hand to the `fabric-powerbi-architect` plugin. |

### Interface per persona

Start from the job to be done, then pick the app type (field notes in `../../references/field-notes.md` credit Shane Young and Reza Dorrani for this framing).

| Persona and need | Choose | Watch for |
|---|---|---|
| Employees working many related records, process stages, desktop first | **Model-driven app** | Standard look; customization through forms, views, generative pages. Build with `model-apps`. |
| Employees with a focused task, tailored layout, several data sources, tablet or phone | **Canvas app** | Delegation limits with large data; coauthoring workflow with the official plugin. Build with `canvas-apps`. |
| A front end beyond canvas and model-driven, built by developers in a repo | **Code app** | Admin must enable code apps; all users need Power Apps Premium; no Dataverse Git integration yet. Build with `code-apps-preview`. |
| Field work that needs camera, location, barcode or offline | **Native mobile app** (or a model-driven app with mobile offline) | Offline profile design, device testing. Build with `mobile-app`. |
| Customers, partners, citizens, or anyone outside the tenant | **Power Pages** | Authenticated versus anonymous licensing, table permissions, Web API exposure. Build with `power-pages`; estimate with `pp-licensing`. |
| People who live in Teams or Microsoft 365 Copilot and need answers or quick actions | **Copilot Studio agent** in that channel | Harness choice and Copilot Credits, see below. |

### Automation

| Need | Choose | Watch for |
|---|---|---|
| Event, schedule or button driven work across cloud systems | **Power Automate cloud flow** | Owner versus runner license context, action limits per day, connector throttling. |
| Systems with no API, on premises desktop apps | **Desktop flow (RPA)** | Attended needs Power Automate Premium; unattended needs a Process or Hosted Process license per bot. |
| Steps an agent calls deterministically | **Agent flow** in Copilot Studio | Billed in Copilot Credits, not Power Automate licenses. |
| High-volume integration owned by IT, needing VNet, B2B or enterprise integration features | Azure Logic Apps or Azure Functions | Outside Power Platform; hand to the `frontier-engineer` plugin if available. |
| You do not yet know which steps waste the most time | **Process mining** first | `process-intelligence` plugin. |

### AI

| Need | Choose | Watch for |
|---|---|---|
| Classify, extract or draft inside a flow or app, one call at a time | **AI prompt** (AI Builder prompts) | Page and size limits; validate the output; a person approves anything consequential. |
| Answers grounded in company knowledge for employees who have Microsoft 365 Copilot | Agent Builder in Microsoft 365 Copilot or a Copilot Studio agent in that channel | Usage by licensed users under their own identity is included; autonomous runs are not. |
| A conversational agent with topics, actions and channels (Teams, web, phone) | **Copilot Studio** | Standard harness for scripted, predictable flows; Microsoft Copilot harness for reasoning-heavy, multi-step work. Billed in Copilot Credits. Agent design in depth: `copilot-agents-architect`. |
| Custom models, code-first orchestration, fine control over hosting | Microsoft Foundry | Outside Power Platform; Microsoft's split between Copilot Studio (SaaS, low code) and Foundry (PaaS, pro code) is in the Cloud Adoption Framework agent strategy. Design it with `foundry-agents-architect`. |

## Hard checks before you recommend

Run each check and say the result in the output.

1. **Licensing.** Does any chosen part need premium licensing (Dataverse, premium or custom connectors, code apps, managed environments)? Who pays, and is it per user, capacity or pay-as-you-go? Use `estimate-licensing` for the numbers and `../../references/licensing-facts.md` for the rules.
2. **Limits.** Delegation in canvas apps, Power Automate action limits per day, Dataverse API request entitlements, connector throttling. Cite [Power Automate limits](https://learn.microsoft.com/power-automate/limits-and-config) and [request limits](https://learn.microsoft.com/power-platform/admin/api-request-limits-allocations) when they matter.
3. **DLP.** Will the connectors you chose be allowed together in the target environment? If unknown, record an open item for `governance-dlp`.
4. **ALM.** Can every part live in a solution and move through environments? Note anything that cannot (for example code apps and Git integration).
5. **Deprecations.** Do not recommend Dataverse for Teams, unmanaged developer environments, or Power Apps per app for a new customer without confirming availability. See `licensing-facts.md`.

## Output

Write the recommendation into the assessment file under a new heading, or as `<customer>-pp-architecture.md` if there is no assessment. Structure:

1. **Recommended solution** in three to six sentences, in plain business language.
2. **Composition table:** capability, persona, component, why (the requirement it serves), Learn source.
3. **How it works:** the process told as a story, step by step, naming who acts at each step (for example "the field technicians", "the service desk", "customers").
4. **Trade-offs and rejected options:** for each main choice, the alternative you rejected and why.
5. **Checks:** licensing, limits, DLP, ALM, deprecations, each with the result.
6. **Assumptions and open items** carried from the assessment or added now.
7. **Build handoff:** the official Microsoft plugin and skill for each component (see `build-handoff`).
8. Optional: a simple Mermaid flowchart showing users, components and data flow, if the user wants one.

Offer `architecture-decision-record` for any choice that is expensive to reverse.
