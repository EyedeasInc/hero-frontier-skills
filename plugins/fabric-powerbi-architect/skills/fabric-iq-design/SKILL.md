---
name: fabric-iq-design
description: "Design the Fabric IQ layer for business application data: when to use a Power BI semantic model, an ontology (preview) with entity types, relationships, properties, rules and metrics, semantic views (preview), graph (preview), planning, data agents and operations agents; generating an ontology from a semantic model and what to fix afterwards; data bindings and security; tenant settings; preview versus generally available status; and how Fabric IQ fits Microsoft IQ alongside Work IQ, Foundry IQ and Web IQ. WHEN: Fabric IQ, Microsoft IQ, ontology in Fabric, generate ontology from semantic model, entity types and relationships, semantic views, graph in Fabric, Fabric planning, business vocabulary for agents, ground agents in Fabric data, IQ workload, Work IQ vs Fabric IQ vs Foundry IQ."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Fabric IQ design

Fabric IQ is not one tool. It is a set of Fabric items that lift OneLake data into business language so people and agents read it the same way. Pick the smallest set of items that answers the need, and say for each one whether it is preview or generally available.

Microsoft's baseline: [What is Fabric IQ?](https://learn.microsoft.com/fabric/iq/overview) and [Get started with Fabric IQ](https://learn.microsoft.com/fabric/iq/get-started-with-fabric-iq).

## Where Fabric IQ sits in Microsoft IQ

Microsoft IQ is the enterprise context layer of the Microsoft stack. Each IQ answers a different question; an agent often needs more than one.

| IQ | Context it provides | Typical source |
|---|---|---|
| **Fabric IQ** | Business entities, data, KPIs, the state of the business | OneLake, semantic models, ontologies |
| **Work IQ** | How employees work | Microsoft 365 mail, files, meetings, chats |
| **Foundry IQ** | Policies and authoritative documents | Knowledge sources and knowledge bases in Microsoft Foundry |
| **Web IQ** | The public web | Web grounding |

Rule of thumb: numbers and business objects come from Fabric IQ; documents and policies from Foundry IQ; people and collaboration from Work IQ. An ontology can also be exposed as a Foundry IQ knowledge source (preview), so a Foundry agent can reason over both.

## The three layers and the items in each

Fabric IQ brings three layers: **unified data** (OneLake, shortcuts, mirroring), **business intelligence** (Power BI semantic models), and **operational intelligence** (ontologies). The IQ workload itself is labelled preview; status per item as published on Learn on 2026-11-27:

| Item | Use it when | Status |
|---|---|---|
| Power BI semantic model | People need trusted KPIs, measures and hierarchies for reports | Generally available |
| Ontology | Several domains, apps or agents must share one vocabulary (Customer, Order, Asset), with relationships, natural language rules and metrics | Preview |
| Semantic views | You want metric definitions as open YAML next to lakehouse data, reused across lakehouses through shortcuts | Preview |
| Graph | The question is about the path itself: impact chains, dependencies, multihop, shortest path | Preview |
| Planning | Budgets, forecasts and scenarios on the same semantic models as actuals | Available worldwide in the Fabric SKU |
| Data agent | Users want natural language Q&A over a bounded data domain (`data-agent-design`) | Generally available |
| Operations agent | Live data must be watched against rules and governed actions proposed (`operations-agent-design`) | Preview |

## Decide: semantic model, semantic view or ontology

1. **Start with the semantic model** if one exists in production. It already carries the measures the business trusts; reports, Copilot and data agents can use it directly. Model quality decides agent quality, so apply `semantic-model-standards` first (descriptions, friendly names, hidden technical columns).
2. **Add a semantic view** only when metric definitions must live with lakehouse data and be shared across lakehouses. In preview: lakehouse only, published metrics require DAX, single column relationships, and no Git integration, deployment pipelines or Power Platform solutions in the workspace. Publishing generates a read-only Direct Lake on OneLake semantic model; creating an ontology from that generated model is not supported.
3. **Add an ontology** when meaning must span models and sources (semantic models, lakehouses, eventhouses, warehouses, SQL and mirrored databases), when agents need natural language rules, or when an operations agent should monitor business entities rather than raw tables. The ontology stores definitions and bindings, not data; consumers query the bound source.
4. **Materialize a graph** from the ontology only for relationship-heavy questions. It is optional and does not load instance data unless you opt in.

Record each choice and its reason in the decision log. Do not choose an ontology because it is new; choose it because a shared vocabulary is missing.

## Generating an ontology from a semantic model

Select **Generate Ontology** on the semantic model. Fabric creates entity types from tables, properties and data bindings from columns, relationship types from model relationships, and metrics from DAX measures (the source model keeps ownership of the DAX). A second model can be added later only through the ontology agent.

Check before you start:

- **Read and Build** on each source semantic model, and the model outside **My workspace**.
- Tables visible and relationships defined; property names reused across entity types must share a data type.
- **Storage mode:** data binding is not supported for **Import** models, or for Direct Lake models whose lakehouse workspace has inbound public access disabled. Generation still creates entity types, but they have no bindings.
- Graph does not support the `Decimal` type; recreate those properties as `Double`.

Fix manually afterwards: time series bindings, entity type keys (especially composite keys), relationship bindings, friendly names, and a full review. Then ask the ontology agent to **Test the ontology** and check the queries it generates.

## Ontology design rules

- Name entity types and relationships in business language and document them; vague names give vague agent answers. Keep relationship names unique.
- Use namespaces when several teams own concepts, inheritance and shared properties to avoid duplicates.
- Capture business logic as rules once, instead of copying it into every agent's instructions.
- Use named versions before large changes; restoring replaces the current definition.
- RDF, Turtle and OWL can be imported into an empty ontology; review what was adjusted or dropped.
- The old ontology experience retires on January 31, 2027. Copy old items to the new experience, then reconnect agents and dashboards and recreate rules and Activator alerts.

## Security and tenant settings

- Ontology items follow Fabric workspace and item permissions. Authoring and querying respect the bound sources: OneLake security, and row, object and column level security enforced at the source. Sharing an agent never shares its data.
- Tenant settings a Fabric administrator must enable: **Users can create ontology (preview) items** and **Users can create Fabric items** for ontology; the data agent settings in `data-agent-design`.
- Fabric IQ integrations with Power BI need a home tenant in a region with broad Fabric support, not a Power BI only region; the Fabric IQ MCP server is not available in sovereign clouds.

## Consumption to measure

Ontology (new experience) reports **Ontology Discovery**, **Ontology Logic and Operations** (charged at the child eventhouse or graph item's rate) and **Ontology AI Reasoning** (dynamic, token based). Microsoft suggests starting an evaluation on F8 (F4 for light testing). Graph bills CPU uptime and a minimum of 100 GB cache storage. Planning bills 30 day user sessions by role. Semantic views have no separate meter. Hand the numbers to `capacity-licensing`, which has the rates and a script.

## Output

1. Business questions and the IQ layer each one needs (Fabric, Work, Foundry, Web).
2. Item selection table with status (preview or generally available) and reason.
3. Ontology plan if any: source models, entity types, relationships, rules, bindings, what generation cannot do.
4. Security design: who reads which source, and how row level security carries through.
5. Tenant settings and region checks with owner and status.
6. Capacity consumption to measure on a trial or test capacity.
7. Open items and the decision log.
8. Sources with dates.

Hand data agents to `data-agent-design`, operations agents to `operations-agent-design`, model quality to `semantic-model-standards`, and capacity to `capacity-licensing`. Hands-on: Microsoft's `fabric-skills` plugin (`ontology-cli`, `plan-cli`, `fabriciq`) and the Fabric IQ MCP server.
