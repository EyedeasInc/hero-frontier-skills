---
name: build-handoff
description: "Turn an agreed finance and operations architecture into build briefs for Microsoft's official tooling: which skill builds each part (dataverse erp-xpp for X++ models, extensions, data entities, custom services, ICustomAPI AI tools, compile, unified package deploy and DB sync; erp-sql for read-only analysis on a UDE; dv-connect, dv-query, dv-data, dv-admin, dv-solution; the Dynamics 365 ERP MCP server and copilot-studio for agents), what stays a manual admin center or partner task, the build order, what each brief must contain, and the install commands. Does not build anything itself. Points to hypervelocity-engineer for the delivery workflow when the build is in code. WHEN: hand off to build, which Microsoft plugin builds this X++, start building the ERP design, build plan, implementation order, write build briefs, what do I run next, install the dataverse plugin for finance and operations."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand build work to Microsoft's official tooling

This plugin decides; Microsoft's tooling builds. The map and install commands are in `../../references/official-plugin-map.md`; tested versions in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no.

1. Solution fit is Accepted and every component traces to a requirement (`solution-fit`).
2. Licensing is estimated and the customer accepted it, or the gap is recorded (`licensing-estimate`).
3. The target environments exist or are decided, with the administration model (`environment-and-alm`).
4. The package and model plan, publisher prefix and branch strategy are decided (`extensibility-strategy`).
5. The integration pattern per flow is decided (`integration-patterns`).
6. Load-bearing decisions are Accepted, not Proposed.

## Build order

1. **Environments and pipelines:** UDEs, sandboxes, Azure Pipelines for unified packages. Admin center tasks; no official AI skill provisions finance and operations environments. Check connectivity with `/dv-connect`.
2. **Configuration:** golden configuration and data packages (functional consultants, Data management workspace).
3. **X++ extensions, data entities and services:** `/erp-xpp` on Windows, in dependency order of models.
4. **Integrations:** dual-write maps and virtual tables (admin and Dataverse tasks, `/dv-solution` for the Dataverse solution), DMF projects, business event endpoints, middleware.
5. **Power Platform pieces** on ERP data: hand to the `power-platform-architect` plugin's `build-handoff`.
6. **Agents:** ERP MCP server enablement and **Allowed MCP Clients** (admin), Copilot Studio agents (`copilot-studio`), X++ AI tools (`/erp-xpp`).
7. **Data migration rehearsals:** DMF loads, `/dv-data` for supported API imports, `/erp-sql` for read-only checks on a UDE.
8. **Reporting:** Link to Microsoft Fabric; hand to `fabric-powerbi-architect`.

## Builds in code

When a component is built in code (X++ extensions, data entities and custom services, ICustomAPI AI tools, Azure integration code), Microsoft's `erp-xpp` skill and Azure tooling still build it, and `hypervelocity-engineer` runs the delivery workflow around it: repository context, a Research, Plan, Implement, Review task with human gates, quality gates and cloud agent guardrails. `erp-xpp` needs Windows, so check where an agent session can compile before assigning X++ work to a cloud agent. Give it the same brief.

## Other specialists

- Copilot Studio or Microsoft 365 Copilot agents beyond the prebuilt finance and operations agents (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry that use this product's data or MCP server: `foundry-agents-architect`.
- Agent governance, agent identity, Purview data security and responsible AI review: `ai-governance-architect`.

## What each build brief contains

One brief per component, in the architecture file or as `build/<component>.md`:

- **Goal:** one sentence with the requirement ID.
- **Official skill to run** and the install command if missing; for X++, note that `erp-xpp` needs Windows and PAC CLI 2.11.1 or later.
- **Target:** Dataverse environment URL placeholder (`https://contoso.crm.dynamics.com` or `<devEnvUrl>`) and the linked finance and operations environment (`https://contoso.operations.dynamics.com`); PAC resolves the ERP from the Dataverse URL.
- **Scope:** package, model and prefix; classes and methods to extend with Chain of Command; tables, forms or entities; services and contracts; security privileges and duties.
- **Constraints:** extension only (no overlayering), license impact of new privileges, performance targets, integration volumes.
- **Deployment and DB sync:** which environment, and the DB sync mode the user chooses (`Full`, `Module` or `Incremental`). Never let a brief assume Full.
- **Acceptance checks:** observable outcomes (for example "vendor invoice posting is blocked when the custom approval status is not Approved", "the AI tool appears on **Synchronize Dataverse Custom APIs** and is callable only by the Accounts payable clerk role").
- **Out of scope.**

## Rules

- Do not reimplement what an official skill does, and do not ask it to break its own safety rules (confirm targets before deploy, no SQL writes, user-chosen DB sync, validation after deployment only when the user opts in).
- When no official skill covers a need (environment lifecycle, LCS migration, Commerce Scale Units, dual-write maps, functional setup), say so and record who does it.
- After each component is built, update the architecture file with what was built and any deviation, and raise an ADR when a deviation changes a decision.
