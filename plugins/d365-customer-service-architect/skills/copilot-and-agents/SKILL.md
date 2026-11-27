---
name: copilot-and-agents
description: "Design AI for Dynamics 365 Customer Service and Contact Center: Copilot in Customer Service for representatives (ask a question, write an email, case and conversation summaries) with region, data movement and experience profile settings; Customer Service agents (Case Management Agent, Customer Intent Agent, Customer Knowledge Management Agent, Quality Evaluation Agent) and Contact Center agents; self service with Copilot Studio agents (standard harness, handoff to representatives, context variables, voice IVR) or the Customer Assist Agent on the Customer Conversation harness; Microsoft 365 Copilot and Service Agent; the Dynamics 365 CX MCP Server - Service; and Copilot Credit billing. WHEN: add Copilot to Customer Service, chatbot for customer service, self service agent on the website, voice bot or IVR, hand off from bot to agent, Customer Assist Agent, Case Management Agent, autonomous case resolution, Copilot Credits for service agents, is Copilot available in our region, which agent harness."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot and agents for customer service

Read the assessment (B4, B5, C1, C2, D1) and the routing design first. Facts are in `../../references/product-facts.md`. AI features in this product change monthly: check Microsoft Learn (Microsoft Learn MCP tools when available) before stating what exists, and treat anything marked preview as not for production.

Microsoft has renamed Copilot Studio bots to agents and human agents to customer service representatives; keep that distinction clear in every design so "agent" never means two things in one document.

## 1. Copilot for representatives

- **Features:** ask a question, write an email, draft chat responses, case summary, live and closed conversation summaries. Copilot in Customer Service comes with Enterprise and Premium, not Professional.
- **Two admin centers:** turn on AI features for the environment and data movement in the Power Platform admin center; opt in, choose Copilot experiences (**Copilot immersive**, **Copilot side pane**) and configure agents in Copilot Service admin center.
- **Who gets it:** representatives in default experience profiles get Copilot features; create custom experience profiles to limit features per group. Custom security roles need the Copilot table privileges and **prvIntelligenceUsage**.
- **Region:** ask a question, compose an email and summaries are generally available in North America and in preview in other supported regions. Outside the in-region geographies Learn lists (United States, Australia, India, United Kingdom, GCC and GCC High), data movement across regions must be allowed before opt-in; Europe has it on by default. Record the customer's data residency decision before turning anything on.
- **Microsoft 365 Copilot in the app** needs Dynamics 365 Enterprise or Premium for Dataverse grounding and a Microsoft 365 Copilot license for Work IQ. Service Agent brings case summaries, knowledge answers and case actions into Microsoft 365 Copilot and other apps where Copilot is enabled.
- **Review before send:** representatives review AI output before it reaches a customer. Record transcripts of Copilot interactions if the customer wants to measure use and quality.
- Carl de Souza's hands-on walkthrough (credited) shows the representative experience; settings have since moved, so configure from the current Learn pages.

## 2. Customer Service and Contact Center agents

| Agent | What it does | Design questions |
|---|---|---|
| Case Management Agent | Creates, updates, resolves, follows up and closes cases; can work with a custom Copilot Studio agent per intent | Which case types, autonomous or with approval, what it may never close |
| Customer Intent Agent | Discovers intents from past interactions, suggests follow-up questions and next best actions; powers intent-driven routing | Which channels, who curates the intent library (Intent Manager role) |
| Customer Knowledge Management Agent | Drafts and updates knowledge from closed cases | Who approves before publishing |
| Quality Evaluation Agent and Quality Assurance Agent | Evaluates interactions against a supervisor-defined framework; real-time and closed conversation evaluation in preview | Evaluation criteria, works council or HR approval |
| Service Operations Agent | Conversational configuration and troubleshooting for admins | Who may use it in production |

All of these consume Copilot Credits through prepaid capacity or pay-as-you-go linked to the environment. When the quota is depleted, the capability stops until capacity is added. Microsoft does not publish a per case rate; estimate with Microsoft's estimator or a pilot, and put the figure into `licensing-estimate` as a customer estimate.

## 3. Self service

Choose the harness first, because it decides authoring, billing and handoff:

| Option | When | Billing | Handoff |
|---|---|---|---|
| Copilot Studio agent, standard harness | Topics plus generative answers and actions; makers already use Copilot Studio; web chat, messaging or voice IVR | Copilot Credits per feature (classic answer 1, generative answer 2, agent action 5, tenant graph grounding 10, agent flow actions 13 per 100) | Connect the agent to Dynamics 365 Contact Center on its **Channels** tab; transfer from the Escalate topic with full history and variables |
| Customer Assist Agent, Customer Conversation harness | Natural multi-turn voice and chat with sub-agents, built in Copilot Studio or the Microsoft Contact Center Intelligence portal, prebuilt Escalate and Biometric Authentication | Copilot Credits by conversation complexity and modality (digital, GenAI voice, premium voice); Voice Biometrics adds credits; Microsoft publishes ranges, not fixed rates | Built-in Escalate to Teams Phone, email or customer engagement; deploying to a contact center is done from the portal by an Omnichannel administrator |
| Power Pages site agent | A simple agent on the support site | Copilot Studio billing | Manual configuration in Copilot Studio to transfer to Dynamics 365 Contact Center |

For every self service agent, design:

1. **Scope:** top contact reasons it handles end to end, with volumes, and what it must never do.
2. **Knowledge:** the same approved sources representatives use (see `case-and-knowledge-design`).
3. **Identity:** signed-in customers through authenticated chat or single sign-on, so the agent can look up their cases and orders.
4. **Context in and out:** context variables from the page into the agent, and from the agent into routing and the representative session (for example the case created by the agent, linked through `msdyn_` context variables). Use the representative availability APIs before escalating.
5. **Voice specifics:** DTMF, call transfer, speech settings, an AI disclosure in the greeting where required.
6. **Ending conversations** cleanly so supervisor dashboards do not show them as active.
7. **Measurement:** containment, escalation rate, satisfaction, credits per conversation.

Hand standard harness authoring to the `copilot-studio` plugin. Credits are estimated in `licensing-estimate`.

## 4. MCP access to Customer Service

The Dynamics 365 CX MCP Server - Service exposes case, knowledge, timeline and email tools to Copilot Studio agents and to MCP clients that support HTTP, through Agent 365 Tooling Gateway. It replaces the deprecated D365 Service MCP Server. Admin consent must be granted in advance, each environment needs its own configuration, and Learn warns that enabling it lets data leave the FedRAMP High boundary for US government customers. Record the tenant admin's approval before designing on it.

## 5. Governance

- Name an owner for each agent, its knowledge and its credit budget. Set monthly consumption limits per agent in the Power Platform admin center.
- Decide approval levels for autonomous actions (create, update, resolve, close, publish).
- Record AI decisions as ADRs: harness, autonomy level, data movement, billing model.

## Output

1. Copilot feature table per representative group: feature, enabled, experience profile, region status.
2. Agent table: agent, scope, autonomy, knowledge, owner, credit estimate source.
3. Self service design per agent (the seven points above).
4. Billing inputs for `licensing-estimate` and open items (estimates, approvals, region) with owners.
5. Sources: Learn URLs with the date checked.
