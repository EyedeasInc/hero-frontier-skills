---
name: roi-and-tco
description: "Build the return on investment (ROI) case and total cost of ownership (TCO) for an AI solution or agent, and compare build, buy and extend options on the same structured assumptions. Selects ROI criteria with the customer, prices value with the four value drivers Microsoft publishes for agents (efficiency, quality, revenue, strategic) and Microsoft's Agent Assisted Hours formula, counts every cost category (licenses, consumption, build, run, change, data, governance) over a multi-year horizon, and runs a script that computes TCO, benefits with an adoption ramp, net benefit, ROI, payback and optional NPV. Reads list prices from the estimate-licensing pricing file, never invents a price, and flags quote-needed lines and unvalidated benefit assumptions. WHEN: ROI, return on investment, business case for AI, TCO, total cost of ownership, cost benefit analysis, payback period, build vs buy vs extend, is this agent worth it, value of Copilot, justify the AI investment, ROI analysis for a business process."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# ROI and TCO

A business case for AI fails in two predictable ways: costs that only count licenses, and benefits that only count theoretical time saved. Microsoft's own guidance for agents warns against the time-savings trap and asks for a chain of evidence from adoption through operational KPIs to business outcomes ([Measure the impact of your agents](https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-business-value-measure-impact)). This AI skill builds a case the finance team can reconcile.

It complements `estimate-licensing` (license and consumption lines per option) and `select-solution` (which options exist). It does not choose the option; it shows the economics of each one.

## Inputs

- The options from `select-solution`, each labelled **build**, **buy** or **extend**.
- The licensing estimate from `estimate-licensing` (or its JSON output).
- From the customer: the process, its baseline (volume, cycle time, error rate, people and hours, fully loaded hourly cost), delivery quotes, run costs, and their ROI criteria. Missing items become open items with an owner; do not fill them.

## Step 1. Agree ROI criteria first

Ask the sponsor and finance which measures decide (Track E of the assessment): payback period, ROI percent over a horizon, NPV with their discount rate, cost per transaction, or a non-financial gate such as risk reduction. Agree the horizon (three years is common for platform decisions), the discount rate if any, and the hurdle. Record them as decisions. Microsoft's discovery questions help here: strategic goal, stakeholder map, success metrics with a quantitative baseline, build readiness ([Define value before you build](https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-business-value-define-value)).

## Step 2. Baseline before benefits

A claim without a baseline will not survive review. Microsoft recommends at least 90 days of operational data: volume by category and channel, cycle time as median, P90 and P99, error rate by type, fully loaded cost per transaction, a voice-of-customer signal, and the productive hours invested today (FTEs times hours times a fully loaded rate, typically base salary times 1.3 to 1.5) ([Define value before you build](https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-business-value-define-value)). Surveys supplement a baseline; they do not replace one.

## Step 3. Price the benefits by value driver

Use Microsoft's four value drivers and pricing rules ([Measure the impact of your agents](https://learn.microsoft.com/microsoft-copilot-studio/guidance/agent-business-value-measure-impact)):

| Driver | Pricing rule | Script type |
|---|---|---|
| Efficiency | productive hours returned times fully loaded hourly value | `hours` or `agent_assisted_hours` |
| Quality | (error rate before minus after) times volume times cost per error | `errors` |
| Revenue | conversion or deflection delta times volume times unit revenue times attribution discount | `revenue` |
| Strategic | option value, talent retention, resilience: state qualitatively unless the customer prices it | `fixed` (customer figure only) |

**Agent Assisted Hours** for conversational agents: (knowledge references plus sessions without references, weighted 1.0 if resolved and 0.7 if escalated or abandoned) times a time savings multiplier (default 6 minutes) divided by 60. Agent Assisted Value multiplies by an hourly rate; Microsoft's default is $72 from US Bureau of Labor Statistics data, which the script flags so the customer's own rate replaces it. Reclaimed time is value only when it is redirected; ask where it goes.

Apply an **adoption ramp** per year (for example 40, 80, 100 percent): benefits arrive with adoption, not with the license.

## Step 4. Count the whole TCO

Every option gets the same categories, each line with a source:

| Category | Examples | Where the number comes from |
|---|---|---|
| licenses | Microsoft 365 Copilot, Dynamics 365, Power Apps Premium, vendor subscription | `estimate-licensing` list price or customer quote |
| consumption | Copilot Credits (Copilot Studio, Work IQ API), Azure AI Search and Foundry IQ tokens, Azure OpenAI tokens, Web IQ calls | Learn published meters (`pricing.json`, Web IQ pricing page) or Azure calculator quote |
| build | partner or internal delivery, integration, data preparation | delivery partner quote or internal rate card |
| run | agent owner time, support, monitoring, evaluation runs, model updates | customer rate card |
| change | training, communications, champions | customer estimate |
| data | Fabric capacity, Dataverse capacity, storage, data quality work | quote or Learn meter |
| governance | managed environment licenses, Purview, Agent 365, security reviews | quote or Learn price |

Microsoft notes that packaging an agent does not remove the cost of its dependencies (hosting, models, storage, networking, monitoring, support) and that custom engine agents need their own orchestration, model and hosting budget ([Plan licensing and cost](https://learn.microsoft.com/plugins/cost-considerations)).

## Step 5. Compare build, buy and extend fairly

| Approach | Typical Microsoft shape | TCO pattern | Risk pattern |
|---|---|---|---|
| **Extend** | Configure or extend what is owned: Microsoft 365 Copilot agents and declarative agents, Dynamics 365 agents and Copilot features, a Copilot Studio agent on existing Dataverse | lowest build and run; license often already paid | limited customization; inherits product compliance |
| **Buy** | Prebuilt Microsoft agents or an ISV product from Microsoft Marketplace | subscription heavy, low build | vendor roadmap and lock-in; check data residency |
| **Build** | Copilot Studio custom agent, Microsoft Foundry agent, custom engine agent | highest build and run; consumption grows with use | you own compliance, responsible AI and maintenance |

This mirrors Microsoft's buy, customize and build trade-offs for AI (prebuilt is fastest and lowest maintenance, building gives the most control at the highest cost and skill need) ([Build an AI strategy for your SaaS business](https://learn.microsoft.com/azure/well-architected/saas/ai-strategy)) and the CAF preference for SaaS agents before building ([AI agent adoption strategy](https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/executive-strategy)). Price "extend what you already own" whenever it is viable.

## Step 6. Run the script

```bash
python3 scripts/roi_tco.py --example > model.json     # start from the example
python3 scripts/roi_tco.py model.json                  # Markdown report
python3 scripts/roi_tco.py model.json --price m365_copilot=<quoted price> --json
python3 scripts/roi_tco.py --list                      # SKUs readable from pricing.json
```

The script reads `../estimate-licensing/scripts/pricing.json` and never edits it. A cost line takes its price from the model (with a `source`), from `--price` (marked as a customer quote) or from `pricing.json`. Lines with `quote_needed: true`, or SKUs whose price is null in `pricing.json`, are excluded and the option is marked incomplete: its ROI and payback are upper bounds until the quote arrives. `already_owned: true` records an owned license at zero incremental cost. Benefit lines without an owner or source are flagged as unvalidated.

## Output

Add an **ROI and TCO** section to the assessment or write `<customer>-roi-tco.md`:

1. ROI criteria, horizon and hurdle agreed, with who decided.
2. Baseline table with sources.
3. Summary table per option (from the script): known TCO, benefits, net, ROI, payback, NPV, complete or not.
4. Cost lines and benefit lines with sources; quote-needed lines listed by name and owner.
5. Sensitivity: rerun with adoption at half the ramp and with the most uncertain benefit removed; report whether the ranking of options changes.
6. Assumptions and open items; the 30, 90 and 365 day value reviews Microsoft recommends to retest inputs against telemetry.

Then `executive-brief` carries the summary to the board.

## Rules

- Never invent a price, a benefit figure, a rate or a volume. Label customer figures with who supplied them and when.
- Never present an incomplete option's ROI as final.
- Never count Microsoft 365 Copilot inclusions for autonomous agent runs or for Work IQ API use by custom agents; those consume Copilot Credits (`../../references/licensing-notes.md`).
- No real tenant or environment identifiers.
