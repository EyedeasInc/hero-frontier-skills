---
name: build-handoff
description: "Turn an agreed Dynamics 365 Business Central design into work packages and briefs for the people and Microsoft tools that build it: tenant and environment setup in the Business Central admin center, configuration, AppSource app installs, AL per-tenant extensions with AL-Go for GitHub and the AL agent tools, integrations through APIs, Power Automate, Dataverse and Copilot Studio, data migration rehearsals, agents and their billing, reporting, and the update calendar. Gives the build order, what each brief must contain, and the readiness checks. Does not build anything itself. Points to hypervelocity-engineer for the delivery workflow when the build is in code. WHEN: hand off to build, implementation plan for Business Central, build order, write the briefs for the partner, what do we do next, start the Business Central project, work packages, go-live checklist."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand build work to the implementers

This plugin decides; the partner, the customer's team and Microsoft's tools build. The map of work to official tools is in `../../references/official-tooling-map.md`, with tested versions in `../../upstream.json`.

## Before handing off

Check that the design is ready. If any answer is no, stop and say what is missing.

1. The fit verdict, edition per company and environment topology are Accepted (`solution-fit`).
2. Licensing is estimated with the CSP partner's quote, or the open prices are recorded (`licensing-estimate`).
3. Every gap has a rung and an owner, and every extension has a named owner after go-live (`extension-strategy`).
4. Every integration has a pattern, an identity, a limit check and an owner (`integration-patterns`).
5. The migration path, scope and history depth are decided with finance (`data-migration`).
6. Agent billing is set up before any agent is turned on, if agents are in scope (`copilot-and-agents`).
7. Load-bearing decisions are Accepted, not Proposed, and have ADRs.

## Build order

1. **Tenant and environments.** CSP subscription and licenses assigned; environments created per country in the Business Central admin center; update windows and **Notification recipients** set; environment telemetry to Application Insights turned on; Microsoft Entra security groups for access.
2. **Configuration.** Company setup, chart of accounts, posting groups, dimensions, number series, approval workflows, permission sets, user profiles, **Experience** per company.
3. **AppSource apps.** Install and configure in a sandbox first; record publisher, version and **Apps Update Cadence**.
4. **Per-tenant extensions.** Repository from the AL-Go-PTE template (or the team's Azure DevOps pipeline), analyzers and tests in CI, continuous deployment to the QA sandbox, approved deployment to production through the admin center. Freddy Kristiansen's environment chain (development, QA, customer acceptance copy of production, production) is a good default (credited in `../../references/community-credits.md`). When coding agents help, Dmitry Katson's spec first approach keeps them consistent: a brief, a technical design that reuses standard modules, a roadmap and an `AGENTS.md`, then one feature per spec, implement, test, document, merge cycle (credited).
5. **Integrations.** Microsoft Entra applications per integration, APIs and webhooks, Power Automate flows (`power-automate` plugin), Dataverse synchronization or virtual tables (`dataverse` plugin), MCP server configurations and Copilot Studio agents (`copilot-studio` plugin).
6. **Data migration.** Cleansing, two or more rehearsals in a sandbox copy, reconciliation sign-off, cut-over. Postpone updates on the target environment during cloud migration.
7. **Agents.** Billing model, linked Power Platform environment, mailboxes and permissions, trial mode where offered, review rules.
8. **Reporting.** Financial reporting, Power BI apps, Fabric mirroring if decided (`fabric-powerbi-architect`).
9. **Operate.** Update calendar for the next two major updates, preview sandbox testing each March and September, telemetry dashboards, support contacts.

## Builds in code

When a component is built in code (AL per tenant extensions, API pages, Azure integration code), the AL Language extension, the AL MCP server and AL-Go for GitHub still build and ship it, and `hypervelocity-engineer` runs the delivery workflow around it: repository context, a Research, Plan, Implement, Review task with human gates, quality gates and cloud agent guardrails. Give it the same brief.

## Other specialists

- Copilot Studio or Microsoft 365 Copilot agents beyond the prebuilt Business Central agents (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry that use this product's data or MCP server: `foundry-agents-architect`.
- Agent governance, agent identity, Purview data security and responsible AI review: `ai-governance-architect`.

## What each brief contains

Write one brief per work package, in the design file or as `build/<package>.md`:

- **Goal:** one sentence, with the requirement and decision IDs it serves.
- **Who builds and with what:** partner role or team, and the Microsoft tool or plugin from the tooling map (with the install command if it is a plugin).
- **Target:** environment and company placeholders (for example `<environmentName>`, `CRONUS USA, Inc.`), app ID range, publisher.
- **Scope:** exactly as decided: setup tables, objects, API endpoints, flows, mappings, data sets.
- **Constraints:** licensing, API limits, permission sets, update calendar, naming.
- **Acceptance checks:** what must be true when it is done (for example "trial balance after migration matches the source within zero", "extension upgrade from the last release passes on a copy of production", "webhook renewal failure raises an alert").
- **Out of scope:** what the brief deliberately leaves out.

## Rules

- Do not reimplement what Microsoft tooling or an AppSource app does. If nothing covers a need, say so and record an open item; do not improvise an unsupported method such as direct database access.
- Never put real tenant IDs, environment names or customer data in a brief; use placeholders.
- After each package is built, update the design with what was built and any deviation, and raise an ADR if the deviation changes a decision.
