---
name: operations-agent-design
description: "Design and govern operations agents in Microsoft Fabric Real-Time Intelligence (preview): when an operations agent fits versus Activator or a data agent, prerequisites (paid capacity, no trial, eventhouse or ontology, Teams), goals and instructions, the generated playbook, rules with state and transition conditions evaluated every five minutes, actions (Teams messages, Fabric items, Power Automate flows through Activator), approval versus autonomous rules, the delegated creator identity and Entra Agent ID, outbound access protection limits, the activity log, and capacity consumption. WHEN: operations agent, Fabric operations agent, Real-Time Intelligence agent, monitor live data with AI, eventhouse monitoring agent, ontology monitoring, governed actions on streaming data, agent recommends actions in Teams, Activator vs operations agent, operations agent cost."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Operations agent design

An operations agent watches live data against business goals, and when a rule fires it summarizes what happened and recommends (or, if allowed, takes) an action. Each agent is a dedicated Fabric item for one business process. Operations agents are in **preview**; say so in every design and keep a human approval step until the customer has evidence the rules are right.

Microsoft's baseline: [Create and configure operations agents](https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent), [Operations agent actions](https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent-actions), [transparency note](https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent-transparency-note).

## Is an operations agent the right tool?

| Need | Better fit | Why |
|---|---|---|
| A fixed threshold or pattern on a stream, report or KQL query, with a fixed action | **Activator** | Deterministic, no language model in the loop, cheaper to reason about |
| People ask questions about data on demand | Data agent (`data-agent-design`) | Read-only, conversational, no background monitoring |
| Continuous monitoring of business entities where the agent should explain the situation and pick from several possible actions | **Operations agent** | Goals, instructions and a playbook in business terms; recommendations with context in Teams |

Typical fits from Microsoft's transparency note: equipment and asset monitoring, inventory balancing across sites, expense compliance, incident response. For business apps: service level breaches on cases, stock positions from finance and operations data linked to Fabric, field asset telemetry.

## Prerequisites

- A workspace on a Fabric-enabled capacity. **Trial capacities are not supported.**
- An **eventhouse** with a KQL database, or an **ontology** (preview) in the workspace. Monitoring an ontology lets rules use business properties instead of raw columns (`fabric-iq-design`).
- A Microsoft Teams account, and the **Fabric Operations Agent** Teams app installed for recipients.
- Fabric admin settings enabled for the operations agent, Copilot and Azure OpenAI; for capacities outside the US and EU, the cross-geo processing and storage settings described for data agents.
- Optional preview tenant settings: **Insights for operations agents**, and **Enable sending Operations Agents observability data to Agent 365**, which can send data outside the capacity's geography. Decide both explicitly.

## Design the agent

1. **Goal and scope:** one business process per agent, a measurable goal, the entities to watch and who acts. Write it before opening Fabric.
2. **Instructions:** what matters, thresholds in business terms, when to stay quiet. The built-in Copilot chat can draft goals, rules and queries and flags unclear instructions or unsupported conditions; review what it proposes.
3. **Data source:** the eventhouse tables or ontology entity types that carry the signal. Prefer an ontology when rules should read like the business ("Store temperature is above the limit").
4. **Generate Playbook:** check every property mapping and every rule. Each rule is backed by a query; use **Copy code** to test it in a KQL queryset or the ontology graph query editor (replace `startTime` and `endTime` with recent values or `now()`).
5. **Choose conditions deliberately.** Rules are evaluated every **5 minutes**:
   - State conditions (**Is above**, **Is below**, **Is**) fire on every evaluation while true, so they can notify repeatedly.
   - Transition conditions (**Crosses above**, **Crosses below**, **Enters range**, **Exits range**, **Becomes**) fire once per change.
   Use transitions for alerts people act on, state for conditions that must keep nagging.
6. **Start** the agent from the toolbar; **Stop** pauses monitoring. Change goals or instructions, save, and review the playbook again.

## Actions and governance

- Default action: a Teams message to the creator with a summary and a recommended action. Recipients (a person or a Teams channel, under **Agent behavior**) must be in the organization and have **write** permission on the agent item.
- Further actions: run Fabric items such as notebooks, or a **Power Automate action** whose connection is saved in an **Activator** item; the flow reads parameters as dynamic content. Name and describe each action clearly: the agent uses the description to choose it.
- Recipients can **approve** or **reject** a recommendation, or make a rule **autonomous** so it acts without confirmation. Treat autonomous rules as a change that needs sign-off, and start every rule in approval mode.
- **Identity:** each agent gets a Microsoft Entra Agent ID (a specialized service principal) for visibility and audit, but runs in **delegated** mode with the creator's permissions through On-Behalf-Of. An approved action runs with the creator's rights. Create production agents from an account whose access matches what the agent should do, and plan for that person leaving.
- **Outbound access protection (preview):** in-workspace scenarios only; it blocks Power Automate actions, cross-workspace targets and connectors without an outbound toggle. Keep action targets in the same workspace or leave protection off where flows are essential, and record the trade-off.
- Power Automate flows triggered by approved actions may need their own Power Automate licensing.
- Review the **Activity log** (conditions evaluated, recommendations, responses, operation details) on a schedule, and use it to tune noisy rules.

## Capacity consumption to measure

Background operations, smoothed over 24 hours; if the capacity is overloaded for 24 hours, background work is rejected and the agent stops processing.

| Operation | Rate on Learn |
|---|---|
| Operations agent compute (always on while started) | 0.46 CU hours per hour |
| Operations agent autonomous reasoning (when a condition is met) | 400 CU seconds per 1,000 input tokens, 40 per 1,000 cached, 1,600 per 1,000 output |
| Copilot in Fabric (configuring the playbook) | 100 per 1,000 input tokens, 10 per 1,000 cached, 400 per 1,000 output |
| OneLake storage | Monitored data kept 30 days, billed per GB per hour |

Plus the eventhouse queries the rules run every five minutes, which bill to the eventhouse. Billing is not currently enabled for observability investigation. Estimate with `capacity-licensing` (`scripts/estimate_iq_consumption.py`), then measure in the Capacity Metrics app before adding agents.

## Output

1. Fit decision (Activator, data agent, operations agent) and reason.
2. Goal, scope, data source and owner per agent.
3. Rule table: property, condition type, threshold, expected frequency, test query result.
4. Actions: type, target, approval or autonomous, who approved autonomy.
5. Identity and permissions: creator account, recipients, outbound protection decision.
6. Tenant settings and their status.
7. Consumption estimate and measurement plan.
8. Open items, decision log and sources with dates.

Hands-on: Microsoft's `fabric-skills` plugin (`eventhouse-cli`, `activator-cli`, `ontology-cli`). Ontology design: `fabric-iq-design`.
