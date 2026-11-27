---
name: capacity-licensing
description: "Size Microsoft Fabric capacity and choose Power BI licensing for a business application estate: F SKU capacity units, the F64 threshold for free viewers, Pro versus Premium Per User versus capacity, when non-Power BI Fabric items need an F SKU, bursting, smoothing and throttling, pausing and resizing, reservations, surge protection, separate development and production capacities, how to measure with the SKU Estimator, a trial and the Capacity Metrics app, and the published capacity unit rates for Fabric IQ items and agents (data agents, operations agents, ontology, graph, planning). Compares licensing strategies with a bundled script that takes quoted prices and never invents them. WHEN: Fabric capacity sizing, which F SKU, F64 vs Pro licenses, Power BI licensing, Premium Per User or capacity, do viewers need Pro, Fabric cost, capacity throttling, P SKU to F SKU migration, Fabric capacity planning, data agent capacity cost, operations agent consumption, Fabric IQ capacity, planning sessions CU, ontology billing."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.2.0"
---

# Fabric capacity and Power BI licensing

Two separate questions that people often merge: **how much compute does the workload need** (capacity size), and **how do people get licensed to create and view** (per user or capacity). Answer both, and say which one drives the cost.

Microsoft's baseline: [Fabric licenses and capacity](https://learn.microsoft.com/fabric/enterprise/licenses), [plan your capacity size](https://learn.microsoft.com/fabric/enterprise/plan-capacity), [evaluate and optimize capacity](https://learn.microsoft.com/fabric/enterprise/optimize-capacity).

## Licensing rules (from Microsoft Learn)

- **Creators** who share Power BI content need Pro or Premium Per User (PPU) on any capacity.
- **Viewers:** on F SKUs smaller than F64, every viewer of Power BI content needs Pro, PPU or an individual trial. On F64 or larger (and on P SKUs), people with a free license and the Viewer role can view.
- **PPU does not provision a Fabric capacity.** Lakehouses, warehouses, notebooks, pipelines and Link to Fabric need an F SKU (or a trial capacity). Microsoft positions PPU as cost-effective for Power BI Premium features with fewer than 250 users.
- **Embedding for customers** (app owns data) needs a capacity, and end users need no license; embedding for your organization follows the viewer rules above.
- **Business Central Power BI apps** need Pro or PPU for whoever installs them, and viewers follow the same capacity rules ([Business Central Power BI FAQ](https://learn.microsoft.com/dynamics365/business-central/across-powerbi-apps-faq)).
- **F SKUs are bought in Azure**, support pay-as-you-go and reservations, can be paused, and are resized manually (P SKU autoscale does not exist on F SKUs). Moving from P to F keeps user licensing the same ([Premium to Fabric migration](https://learn.microsoft.com/power-bi/support/premium-migration-overview)).

Learn does not publish Pro, PPU or F SKU prices. Use the customer's quote or the Azure price they confirm.

## Sizing method

1. **Start from the workload, not the headcount.** List semantic models (size, refresh frequency, concurrency), Fabric items (pipelines, notebooks, warehouses), Link to Fabric volumes, and peak hours.
2. **Estimate** with the [Fabric SKU Estimator](https://learn.microsoft.com/fabric/enterprise/fabric-sku-estimator). Microsoft calls it a starting point, not an answer. Microsoft's `fabric-skills` plugin has an end-to-end cost estimation skill (`e2e-fabric-cost-estimation`) that can help.
3. **Measure** on a trial or pay-as-you-go F SKU before committing to a reservation, then read the [Capacity Metrics app](https://learn.microsoft.com/fabric/enterprise/metrics-app): utilization against the SKU limit, throttling events, top consumers.
4. **Understand smoothing:** interactive operations are smoothed over at least five minutes and background operations over 24 hours, so you size closer to average than to peak. Sustained overload still [throttles](https://learn.microsoft.com/fabric/enterprise/throttling).
5. **Separate development from production capacity** so load tests cannot slow users, and consider a paused standby capacity for spikes, as Microsoft's capacity planning guidance describes.
6. **Protect the budget:** [surge protection](https://learn.microsoft.com/fabric/enterprise/surge-protection), capacity notifications, and a review cadence (scale up before sustained use passes about 80 percent; scaling doubles the SKU).
7. **Check workload limits per SKU** (for example the maximum semantic model memory) in [SKU considerations](https://learn.microsoft.com/fabric/enterprise/sku-considerations).

## Fabric IQ items and agents

Microsoft publishes capacity unit (CU) rates for these items, so they can be estimated rather than guessed. They consume the same F SKU capacity as everything else; there is no separate license. Rates as checked on 2026-11-27 (`scripts/iq_consumption_rates.json`):

| Item | What bills | Rate on Learn |
|---|---|---|
| [Data agent](https://learn.microsoft.com/fabric/fundamentals/data-agent-consumption) | **AI Query** (item kind **LlmPlugin**), background | 100 CU seconds per 1,000 input tokens, 10 per 1,000 cached, 400 per 1,000 output; the generated SQL, DAX or KQL bills to its engine |
| [Operations agent](https://learn.microsoft.com/fabric/real-time-intelligence/operations-agent-billing) (preview) | **Operations agent compute** while started; **autonomous reasoning** when a condition is met | 0.46 CU hours per hour per agent; 400, 40 and 1,600 CU seconds per 1,000 input, cached and output tokens; plus eventhouse rule queries and 30 days of OneLake storage |
| [Ontology](https://learn.microsoft.com/fabric/iq/ontology/resources-capacity-usage) (preview) | **Ontology Discovery**, **Ontology Logic and Operations** (child eventhouse or graph rate), **Ontology AI Reasoning** (dynamic) | Discovery 1,000 CU seconds per call (listed as not billable at the time of checking); AI reasoning examples from about 0.5 to 1 CU hours (small edit) to about 20 CU hours (draft an ontology); Microsoft suggests evaluating on F8 |
| [Graph](https://learn.microsoft.com/fabric/graph/overview#pricing-and-capacity-units) (preview) | CPU uptime, cache storage | 10 CU seconds per second of uptime; at least 100 GB cache storage at the OneLake Cache rate |
| [Planning](https://learn.microsoft.com/fabric/iq/plan/resources/billing-fabric-plan) | 30 day (730 hour) sessions per user, role and capacity; automation jobs | Planner 847, Stakeholder 168, Viewer 37 CU hours per session; sessions cannot end early and are billed in full if the capacity is paused; about 30 percent buffer for other workloads |
| [Semantic views](https://learn.microsoft.com/fabric/fundamentals/semantic-views-overview) (preview) | No separate meter | Direct Lake query meters and OneLake storage |
| [Fabric IQ integrations](https://learn.microsoft.com/fabric/iq/connectors/overview) for Power BI | The host product bills the AI; Fabric bills the DAX query | Interactive query on the model's capacity; no extra capacity charge for models on shared (Pro) capacity |

AI operations are background jobs smoothed over 24 hours; when a capacity stays overloaded, background work is rejected and agents stop. Copilot Studio (Copilot Credits), Microsoft 365 Copilot licenses, Foundry and Power Automate flows triggered by agents are billed by those products, not by Fabric.

Estimate the daily load against a SKU, then confirm on a pilot (operations agents do not run on trial capacities):

```bash
python3 scripts/estimate_iq_consumption.py --sku F64 --data-agent-questions 800 \
  --operations-agents 2 --planners 3 --stakeholders 25 --viewers 60
```

The script reports CU hours per day per component and the share of the SKU's daily budget. Token counts per request are assumptions until measured; the data agent default (2,000 input, 500 output) is Microsoft's worked example. It never prices anything: multiply by the customer's quoted F SKU price.

## Compare licensing strategies

Run `scripts/compare_licensing.py` with creators, viewers and quoted prices:

```bash
python3 scripts/compare_licensing.py --creators 12 --viewers 400 \
  --price power_bi_pro=<quote> --price F32=<quote> --price F64=<quote> --needs-fabric-items
```

It applies the rules above and ranks the strategies that meet the stated needs. It does not size capacity; combine its answer with the measured size. If a smaller SKU fits the load but the F64 threshold makes viewers free, say that the licensing threshold, not compute, is driving the choice.

## Output

1. Workload summary and the measured or estimated capacity need, with how it was measured.
2. Licensing strategy table from the script, with quoted prices labelled as quotes.
3. Recommendation: SKU, development and production split, licensing per group, and the reason.
4. Operating guardrails: metrics app owner, notifications, surge protection, review cadence, pause schedule for non-production.
5. Fabric IQ and agent consumption estimate from `scripts/estimate_iq_consumption.py`, if those items are in scope, with the assumptions labelled.
6. Open items (missing quotes, unmeasured workloads).
7. Sources with dates.

Hand Link to Fabric design to `link-to-fabric`, model and report quality to `semantic-model-standards`, and Fabric IQ, data agent and operations agent design to `fabric-iq-design`, `data-agent-design` and `operations-agent-design`.
