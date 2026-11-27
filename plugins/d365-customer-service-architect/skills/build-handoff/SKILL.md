---
name: build-handoff
description: "Turn an agreed Customer Service or Contact Center design into build and configuration briefs: what Microsoft's official plugins build (dataverse for the solution, columns and security roles; model-apps for custom apps and pages; power-automate for SLA actions and integration flows; power-pages for the support site; copilot-studio for self service agents), what is configured in Copilot Service admin center or the Azure portal (channels, workstreams, queues, SLAs, entitlements, knowledge settings, Copilot and agents, telephony), the order to do it in, and what each brief must contain. Does not build anything itself. Points to hypervelocity-engineer for the delivery workflow when the build is in code. WHEN: hand off to build, which Microsoft plugin builds this, start configuring Customer Service, build plan, implementation order, create build briefs, support portal handoff, what do I run next."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand off to build and configuration

This plugin decides; Microsoft's plugins build, and people configure Customer Service in its admin centers. The map is in `../../references/official-plugin-map.md`; tested versions are in `../../upstream.json`.

## Before handing off

Check that the design is ready. If any answer is no, stop and say what is missing.

1. Platform fit and the license per seat group are decided (`solution-fit`), and licensing is estimated with quote lines either filled or owned (`licensing-estimate`).
2. The License fit section of the estimate has no unresolved findings.
3. Routing, channels, cases, SLAs, entitlements, knowledge and AI are designed (`routing-and-channels`, `case-and-knowledge-design`, `copilot-and-agents`).
4. Region, data movement for Copilot, telephony numbers and the carrier are decided.
5. Environments, solution and publisher prefix exist or are decided (`environment-strategy` and `alm-strategy` in `power-platform-architect`).
6. Load-bearing decisions are Accepted, not Proposed.

## Build order

1. **Environment and solution.** Customer Service installed in the target environment, a solution and publisher (`dataverse`: `/dv-connect`, `/dv-solution`).
2. **Data model and security.** Custom columns on Case, Account, Contact and Knowledge Article, custom tables, business units, teams, security roles including the Customer Service and Omnichannel roles and the Copilot privileges (`dataverse`: `/dv-metadata`, `/dv-security`).
3. **Service terms.** Customer service schedules and holidays, SLA KPIs, SLAs and items, entitlement templates (Copilot Service admin center, **Service terms**). SLA action flows (`power-automate`).
4. **Knowledge.** Knowledge settings, templates, approval, Dataverse search and the Quick Find view (Copilot Service admin center and `dataverse`).
5. **Channels and telephony.** Provision channels in Copilot Service admin center; for voice, the Azure Communication Services resource, numbers or direct routing with the Session Border Controller (Azure portal and the telephony team).
6. **Routing.** Enable unified routing if needed, users as bookable resources, skills, capacity profiles, queues, workstreams, classification and route-to-queue rules, operating hours, overflow, fallback queues (Copilot Service admin center).
7. **Representative experience.** Copilot Service workspace, experience profiles, productivity pane, session templates, Copilot features (Power Platform admin center and Copilot Service admin center). Custom pages or apps beside it (`model-apps`).
8. **Self service and agents.** Copilot Studio agents with handoff (`copilot-studio`), Customer Service agents (Copilot Service admin center), billing linked to the environment.
9. **Support site.** Power Pages from the customer self-service template or a code site: case submission and status, knowledge base, sign-in, chat widget or site agent (`power-pages`: `/create-site`, `/setup-auth`, `/setup-datamodel`, `/security-review`, `/deploy-site`; licensing with `pp-licensing` in `power-pages-architect`).
10. **Integration.** ERP, order and identity integrations (`power-automate` or the integration platform the customer uses).
11. **Reporting.** Hand Power BI and Fabric work to the `fabric-powerbi-architect` plugin.
12. **ALM.** Move solutions and routing configuration between environments with the migration steps Learn documents (`alm-strategy` in `power-platform-architect`).

## Builds in code

When a component is built in code (Dataverse plug-ins, PCF controls in the representative workspace, Power Apps code apps, an SPA code support site, Azure Functions for integrations), Microsoft's plugins still build it (`dataverse`, `pcf`, `code-apps-preview`), and `hypervelocity-engineer` runs the delivery workflow around it: `power-platform-code-handoff` turns each brief into agent ready issues and a Research, Plan, Implement, Review task with human gates and quality gates. Give it the same brief.

## Other specialists

- Copilot Studio or Microsoft 365 Copilot agents beyond the prebuilt Customer Service agents (rung, harness, grounding, Copilot Credits, agent ALM): `copilot-agents-architect`.
- Pro-code agents on Microsoft Foundry that use this product's data or MCP server: `foundry-agents-architect`.
- Agent governance, agent identity, Purview data security and responsible AI review: `ai-governance-architect`.

## What each brief contains

One brief per component, in the architecture file or as `build/<component>.md`:

- **Goal**: one sentence, with the requirement ID it serves.
- **Who builds it**: the official skill and install command, or "configured in Copilot Service admin center by <role>" with the page names.
- **Target**: environment placeholder (for example `https://contoso.crm.dynamics.com` or `<devEnvUrl>`), solution name, publisher prefix.
- **Scope**: exactly as designed (columns, queues and rules, SLA items, channel settings, agent topics and tools, site pages).
- **Constraints**: licenses per seat group, region and data movement, security roles, naming standards.
- **Acceptance checks**: observable outcomes, for example "a chat from a signed-in customer lands in the Premium Chat queue with the customer and open case linked", "Resolve By warns at 6 business hours and fails at 8", "the self service agent hands off with the transcript and creates no duplicate case".
- **Out of scope**: what the brief deliberately leaves out.

## Rules

- Do not reimplement what an official plugin does, and do not script admin center configuration unless Learn documents a supported API for it. If nothing covers a need, record an open item.
- Never configure on a deprecated feature (see `product-facts.md`) or plan production on a preview feature.
- Never put real phone numbers, tenant IDs or environment URLs in a brief; use placeholders.
- After each component is built or configured, update the architecture file with what was done and any deviation, and raise an ADR if the deviation changes a decision.
