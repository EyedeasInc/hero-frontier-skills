---
name: capacity-licensing
description: "Size Microsoft Fabric capacity and choose Power BI licensing for a business application estate: F SKU capacity units, the F64 threshold for free viewers, Pro versus Premium Per User versus capacity, when non-Power BI Fabric items need an F SKU, bursting, smoothing and throttling, pausing and resizing, reservations, surge protection, separate development and production capacities, and how to measure with the SKU Estimator, a trial and the Capacity Metrics app. Compares licensing strategies with a bundled script that takes quoted prices and never invents them. WHEN: Fabric capacity sizing, which F SKU, F64 vs Pro licenses, Power BI licensing, Premium Per User or capacity, do viewers need Pro, Fabric cost, capacity throttling, P SKU to F SKU migration, Fabric capacity planning."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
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
5. Open items (missing quotes, unmeasured workloads).
6. Sources with dates.

Hand Link to Fabric design to `link-to-fabric`, and model and report quality to `semantic-model-standards`.
