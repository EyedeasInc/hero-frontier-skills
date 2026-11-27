---
name: solution-fit
description: "Decide which Dynamics 365 Field Service capabilities to use, configure or replace, and explain the trade-offs: work orders, incident types and service tasks, agreements and preventive maintenance, the schedule board, schedule assistant, Resource Scheduling Optimization and the Scheduling Operations Agent (preview), the Field Service mobile app, inventory, purchasing and returns, customer assets and Connected Field Service with Azure IoT Hub, Copilot in Field Service and Service Agent, and Field Service versus a Power Apps custom build. Every choice ties to a requirement, a Microsoft Learn source and the current deprecation dates. WHEN: should we use Field Service, Field Service vs Power Apps, do we need RSO, Resource Scheduling Optimization or Scheduling Operations Agent, incident types design, inventory in Field Service or ERP, Connected Field Service, IoT Hub or IoT Central, Copilot in Field Service, Guides and Remote Assist replacement, recommend a Field Service design."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Field Service solution fit

Recommend one composed design. Field Service is a set of capabilities on Dataverse and Universal Resource Scheduling; a good design uses the ones the requirements need, configures them properly, and says plainly where a capability is in preview, deprecated or better handled elsewhere.

Every capability you include must serve a named requirement. Do not switch on features to look complete.

## Inputs

1. Read `<customer>-fs-assessment.md` if it exists. Use decisions and constraints as firm inputs; treat assumptions as assumptions and say so.
2. If there is no assessment, ask at most five questions that change the answer (service model, technicians and jobs per day, connectivity, inventory system of record, ERP and billing). If the user cannot answer, state the assumption and mark it.
3. Read `../../references/platform-facts.md` for dates, limits and AI billing before you recommend anything.

## Decision guide

### First: Field Service or a custom build?

| Situation | Lean towards | Why |
|---|---|---|
| Scheduled work at customer sites, technicians with skills and territories, parts, assets, agreements, a mobile app that works offline | **Field Service** | Work orders, Universal Resource Scheduling, the offline-first mobile app and inventory are built and maintained by Microsoft; the mobile app is included in the license |
| A narrow task (one inspection form, a simple visit log), no scheduling engine, no stock, a few users | **Power Apps custom build** on Dataverse (model-driven, canvas or native mobile) | Lower license cost per user ($20 Power Apps Premium against $105 Field Service list), but you build and maintain what Field Service gives you |
| Field Service for the core, plus one focused screen it does not have | **Field Service plus a companion app** | Build the companion with `canvas-apps` or `model-apps`; check that the companion's users are licensed for the Field Service tables they touch |

Price both with `licensing-estimate` (it includes a custom build comparison) and include the build and maintenance effort in the comparison, not only licenses. Record the choice as an ADR.

### Work orders and incident types

- Treat **incident types** as playbooks, not labels: ordered service tasks with durations, required products and services, required characteristics, and attached procedures. Incident duration feeds the requirement duration and therefore scheduling. Keep the list small and review estimated against actual durations each quarter. (Practice credited to Scott LeFante; see credits. Configuration: [incident types](https://learn.microsoft.com/dynamics365/field-service/configure-incident-types).)
- A work order with several incidents is scheduled as one requirement for one resource unless you use requirement groups. If jobs need several people, design requirement groups up front.
- Use **agreements** for recurring and preventive maintenance; they generate work orders on schedule.
- Use **inspections** for structured checklists. Copilot can draft inspection templates from PDFs or images (preview).

### Scheduling

Scheduling fulfills **resource requirements**, not work orders. Explain it that way to dispatchers. (Framing credited to Sabih Ahmed Khan.)

| Need | Choose | Watch for |
|---|---|---|
| Few technicians, dispatcher judgment, frequent same day changes | **Schedule board** with the **schedule assistant** | Requires clean characteristics, territories, working hours and locations to rank resources well |
| Many jobs per day, overnight or intraday automatic scheduling, travel reduction | **Resource Scheduling Optimization** add-in | $30 per optimized resource per month; scope size limit (resources times jobs under 5 million); deprecated lock options have no effect; start with few constraints and add more |
| Dispatchers reshuffle a handful of technicians during the day; batch plans with review before apply | **Scheduling Operations Agent (preview)** | Preview, not for production without sign-off; billed in Copilot Credits per resource optimized; no equipment, pool or facility resources, no requirement groups or multiday requirements; does not use fields specific to Resource Scheduling Optimization |
| Project tasks staffed by Field Service technicians | Field Service and Project Operations integration | See `integration-patterns` and the `d365-project-operations-architect` plugin |

Do not recommend both Resource Scheduling Optimization and the Scheduling Operations Agent for the same scope without saying which one owns the plan; their goal fields differ.

### Mobile

The Field Service mobile app is a model-driven app on Power Platform, included in the license, for iOS, Android and Windows. Decide offline versus the new mobile experience in `mobile-offline-strategy`: the new experience (with Copilot summaries and AI-powered work order update) does not support offline, and offline users fall back to the classic Unified Interface.

### Inventory, purchasing and returns

| Scenario | Recommendation (from Microsoft Learn) |
|---|---|
| Track parts on vans and deduct on use | Field Service warehouses and work order products |
| Basic purchasing with approvals | Field Service purchase orders |
| Complex pricing, multiple currencies, advanced procurement | Integrate with an ERP such as Supply Chain Management |
| Inventory system of record in Microsoft finance apps | Field Service integration with Project Operations, integrated with ERP; Field Service then hides inventory features and shows warehouses read only |

Source: [inventory, purchasing and returns](https://learn.microsoft.com/dynamics365/field-service/inventory-purchasing-returns-overview). Remember that products only affect inventory when **Field Service Product Type** is *Inventory*, quantities can go negative, and purchase orders, RMAs and RTVs do not work offline.

### Assets and IoT

- Customer assets hold service history; build the asset list before go-live, because scheduling and agreements depend on it.
- **Connected Field Service** with **Azure IoT Hub** deploys IoT Hub, Stream Analytics, Service Bus, Azure SQL and a Logic App in the customer's subscription; faults become IoT alerts, then cases and work orders. Price the Azure side separately.
- Do not start new work on Azure IoT Central; Microsoft's guidance moves to IoT Hub, Device Provisioning Service and Fabric, with existing IoT Central solutions supported as they are until September 20, 2029.
- The device readings chart is gone (Time Series Insights retired); plan telemetry reporting in Fabric.

### AI

| Capability | Status | Billing |
|---|---|---|
| Copilot in the Field Service web app, work order summaries, form fill, row summaries | Generally available | Included |
| Side chat and App Skills in the side pane | Retire January 1, 2027 | Use Microsoft Copilot in Field Service and Service Agent instead |
| AI-powered work order update (new mobile experience) | Preview | Included; no offline |
| Inspection templates with Copilot | Preview | Included |
| Scheduling Operations Agent | Preview | Copilot Credits |
| Service Agent with Field Service tools (MCP) | Gated preview | Check enrollment terms |

### Things that no longer exist

Dynamics 365 Guides and Remote Assist end December 31, 2026. The legacy Field Service integration with finance and operations ends February 28, 2027. The Field Service Outlook, Teams, Viva Connections and Planner integrations ended October 30, 2025. Several Field Service and Resource Scheduling Optimization reports are deprecated. Never include these in a new design. Full list in `../../references/platform-facts.md`.

## Hard checks before you recommend

1. **Licensing.** Who uses the Field Service app (full or Contractor), who only raises requests, how many resources Resource Scheduling Optimization would optimize, which agents consume credits. Use `licensing-estimate`.
2. **Limits.** Offline profile linked tables (15), Resource Scheduling Optimization scope size, Scheduling Operations Agent limits.
3. **Deprecations and previews.** Each previewed capability is labelled preview with a named person accepting the risk.
4. **System of record.** Inventory, pricing and invoicing have exactly one owner; if it is an ERP, run `integration-patterns`.
5. **Environment and ALM.** Field Service configuration lives in a solution; reference data (incident types, characteristics, price lists) has a migration plan. Hand environments and ALM to `power-platform-architect`.

## Output

Write into the assessment under a new heading, or as `<customer>-fs-architecture.md`:

1. **Recommended design** in three to six plain sentences.
2. **Capability table:** capability, persona, configure or extend or build, requirement served, Learn source, status (GA, preview, deprecated).
3. **How a job flows:** from request to invoice, naming who acts at each step (the call center, the dispatchers, the technicians, the back office).
4. **Trade-offs and rejected options**, including Field Service versus custom build.
5. **Checks** with results.
6. **Assumptions and open items.**
7. **Build handoff** pointer to `build-handoff`.

Offer `architecture-decision-record` for each load-bearing choice.
