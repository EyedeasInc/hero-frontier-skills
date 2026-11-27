---
name: microsoft-iq-strategy
description: "Decide which Microsoft IQ layer supplies which context to an organization's agents and copilots: Work IQ for work signals (mail, meetings, chats, files, people, plus Dynamics 365 and Power Platform business context), Fabric IQ for business data and semantics (OneLake, Power BI semantic models, ontology, data and operations agents), Foundry IQ for organizational knowledge retrieval (knowledge bases, knowledge sources, agentic retrieval) and Web IQ for the public web. Covers how the layers combine for agents in Microsoft 365 Copilot, Copilot Studio and Microsoft Foundry, readiness prerequisites per layer, preview versus generally available status, and the licensing and billing models Microsoft documents (Copilot Credits, Fabric capacity, Azure consumption, per call pricing), without inventing prices. WHEN: Microsoft IQ, Work IQ or Fabric IQ or Foundry IQ or Web IQ, which IQ do we need, ground our agents, context layer for agents, enterprise intelligence layer, knowledge strategy for Copilot, ontology for agents, agentic retrieval, are we ready for Work IQ, what does Microsoft IQ cost."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Microsoft IQ strategy

Agents are only as good as the context they reason from. Microsoft groups that context into **Microsoft IQ**, the enterprise intelligence layer of the Microsoft stack, with four capabilities that each answer a different question ([Microsoft IQ documentation](https://learn.microsoft.com/microsoft-iq/)). This AI skill helps an executive team and its architects decide which layers each agent needs, what must be true before each layer is useful, and how each one is billed. It stays at decision level and hands build work to Microsoft's plugins and MCP servers (`../../references/product-map.md`).

Layer facts, prerequisites and billing details with sources are in `references/iq-layers.md`. Load it before you answer; do not answer from memory.

## The four layers in one table

| Layer | The question it answers for an agent | Grounded in | Typical consumer |
|---|---|---|---|
| **Work IQ** | How do our people work, and what is happening around this user? | Microsoft 365 mail, meetings, chats, files, people and collaboration signals, plus Dynamics 365 and Power Platform business data and Copilot connectors | Microsoft 365 Copilot and its agents, Copilot Studio (Microsoft Copilot harness), Foundry agents, third party agents through A2A, MCP or REST |
| **Fabric IQ** | What is the state of the business, in the business's own language? | OneLake, Power BI semantic models, ontology (preview), graph, data agents and operations agents | Fabric data agents published to Microsoft 365 Copilot, Copilot Studio or Foundry; ontology MCP |
| **Foundry IQ** | What do our policies and authoritative documents say? | Knowledge bases over indexed sources (Blob, OneLake, SharePoint, search indexes) and remote sources (SharePoint through the Copilot Retrieval API, the web through Grounding with Bing) | Foundry Agent Service, Microsoft Agent Framework, any app calling the knowledge base APIs or MCP endpoint |
| **Web IQ** | What is true in the world right now? | Public web pages, news, images, video and places, returned as citation-ready context | Any agent or app through REST, MCP or SDK |

## Method

1. **Start from the agent, not the layer.** For each agent or copilot in the assessment (`assess-requirements` Track C6), write the decision or task it supports and the questions it must answer. If no agents are defined yet, stop and record an open item; IQ choices without agents are shelfware.
2. **Classify each question** as work context, business data, organizational knowledge or public web. One agent often needs two or three layers. Record the classification in a table: agent, question, layer, why.
3. **Prefer what already grounds the experience.** Microsoft 365 Copilot and its prebuilt agents already use Work IQ under the user's license. A Fabric data agent already reasons over semantic models. Add a layer only when the agent cannot answer without it.
4. **Check readiness per layer** with the checklist in `references/iq-layers.md`. Typical blockers: oversharing in SharePoint before Work IQ, no curated semantic model or no Fabric capacity before Fabric IQ, no clean authoritative document set or no document-level permissions configured before Foundry IQ, no paid Azure subscription before Web IQ. Each unmet prerequisite becomes an open item with an owner.
5. **Check status.** Record generally available or preview for every capability used, with the Learn URL and the date checked. Ontology, the IQ workload in Fabric and parts of agentic retrieval are preview at the time of checking; a production commitment needs a generally available fallback (`validate-architecture`).
6. **Map billing per layer.** Name the billing model, the meter and who pays (`references/iq-layers.md`). Feed the lines into `estimate-licensing` and `roi-and-tco`. Where Microsoft publishes a per unit price, cite it with the date; where it does not (Fabric capacity, Azure AI Search tiers, Azure OpenAI tokens), the line is **quote needed**.
7. **Govern the combination.** Agents that combine layers inherit the strictest data boundary among them. Confirm that each layer enforces the calling user's permissions (Work IQ and Work IQ API are user scoped and delegated only; Foundry IQ enforces document-level access only when the source supports it and synchronization is configured), and that residency and cross-region processing are decided deliberately. Hand depth to `ai-governance-architect` through `validate-architecture`.

## Combination patterns

Use these as starting shapes, then adapt:

- **Employee assistant in Microsoft 365 Copilot**: Work IQ (included for licensed users in Microsoft 365 Copilot experiences) plus a Fabric data agent for business numbers. Build depth: `work-iq` and `skills-for-fabric` plugins.
- **Customer service agent in Copilot Studio**: Foundry IQ knowledge base or Copilot Studio knowledge for policies, Dynamics 365 data through Work IQ business applications context (preview workloads need a fallback) or the Dynamics 365 MCP servers, Web IQ only if public information is in scope. Depth: `copilot-agents-architect` for the agent, `d365-customer-service-architect` for the service design.
- **Pro code operations agent in Foundry**: Fabric IQ ontology for entities, rules and live state, Foundry IQ for procedures, Work IQ through the Foundry tool for who to notify. Depth: `fabric-powerbi-architect` for the semantic layer, `foundry-agents-architect` for the Foundry agent (Microsoft's `azure-skills` build it).
- **Research or market agent**: Web IQ plus Foundry IQ for internal positioning documents; disclose web sources and keep them separate from internal facts.

## Output

Add a **Microsoft IQ** section to the assessment or write `<customer>-microsoft-iq.md`:

1. Agent to layer map (agent, question, layer, why, status, Learn source).
2. Readiness checklist per layer with open items and owners.
3. Billing model per layer: meter, who pays, published price with date or "quote needed", and the shared Copilot Credit pool note.
4. Risks: preview dependencies, oversharing, residency, cost variance from reasoning effort or tool calls.
5. Next steps: `select-solution` for platform choice, `estimate-licensing` and `roi-and-tco` for cost, `validate-architecture` for governance, depth handoffs.

## Rules

- Never state a price that Microsoft does not publish. Say "quote needed" and name who supplies it.
- Microsoft IQ capability names and UI labels stay verbatim (Work IQ, Fabric IQ, Foundry IQ, Web IQ, ontology (preview)).
- Do not recommend a layer the customer cannot ground: no curated data, no layer.
- Placeholders only for tenant, workspace and endpoint identifiers.
