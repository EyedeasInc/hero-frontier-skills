---
name: build-handoff
description: "Turn an agreed Power Pages architecture into build briefs and route each one by name: classic (non-SPA) site work to this plugin's pp-* AI skills (pp-webpage, pp-webtemplate, pp-basicform, pp-list, pp-multistepform, pp-webrole, pp-tablepermission, pp-webapi and the rest), SPA code site work and site creation to Microsoft's power-pages plugin (create-site, setup-datamodel, integrate-webapi, setup-auth, create-webroles, deploy-site, activate-site, test-site, security-review), and Dataverse schema to Microsoft's dataverse plugin, with hypervelocity-engineer for the delivery workflow when the build is in code (SPA code site, PCF, plug-ins). Checks readiness first, sets the build order, and lists what each brief must contain. Does not build anything itself. WHEN: hand off the Power Pages build, which skill builds this page, start building the portal design, Power Pages build plan, implementation order for a Power Pages site, create build briefs for the site, what do I run next for Power Pages."
license: MIT
metadata:
  author: Victor Dantas
  version: "1.1.0"
---

# Hand off a Power Pages build

The architect AI skills in this plugin decide; the builders build. For a classic (non-SPA, enhanced data model) site the builders are this plugin's `pp-*` AI skills and, for creating and reshaping a downloaded site, Microsoft's `power-pages` plugin. For an SPA code site the builder is Microsoft's `power-pages` plugin. Tested versions are in `../../upstream.json`.

## Before handing off

Check that the design is ready. If any answer is no, stop, say what is missing, and record an open item in the assessment.

1. The site type is decided and Accepted (`site-type-decision`, ADR).
2. Audience, identity providers and web roles are decided (`assessment-interview` A2, A3).
3. The data exposure model is written down: tables, scopes, privileges, Web API fields per persona (B1, D1).
4. Licensing is estimated with `pp-licensing` and accepted, or the gap is recorded.
5. The target environment, the site (new or existing) and its data model are known (C1, C2). Classic `pp-*` AI skills need an enhanced data model site; migrate first if it is on the standard model.
6. Load-bearing decisions are Accepted, not Proposed.

## Build order

Build in dependency order so each step has what it needs.

| Step | Classic site | SPA code site |
|---|---|---|
| 1. Dataverse schema | Microsoft `dataverse` plugin (`/dv-connect`, `/dv-metadata`, `/dv-solution`) or Microsoft `/setup-datamodel` | Microsoft `/setup-datamodel`, `/add-sample-data` |
| 2. Site | Microsoft `/create-site` (Non-SPA route) and `/activate-site`, or `pp-website` (`pac power-pages`, Preview). Existing standard model site: `pp-datamodel-migrate` or Microsoft `/migrate-datamodel` | Microsoft `/create-site` (SPA template or scaffold), then `/deploy-site` and `/activate-site` |
| 3. Roles and identity | `pp-webrole`; identity provider site settings | Microsoft `/setup-auth`, `/create-webroles` |
| 4. Data access | `pp-tablepermission`, `pp-columnpermission`, `pp-webapi` | Microsoft `/integrate-webapi` (its agents propose table permissions and Web API settings) |
| 5. Pages and layout | `pp-pagetemplate`, `pp-webtemplate`, `pp-webpage`, `pp-weblink`, `pp-sitemarker`, `pp-contentsnippet`, `pp-webfile`, `pp-liquid`; Microsoft `/edit-site` for broad changes on a downloaded copy | Source code in the project, redeployed with Microsoft `/deploy-site`. Microsoft `/edit-site` does not apply to SPA sites |
| 6. Forms and lists | `pp-basicform`, `pp-multistepform`, `pp-list` | Custom components over the Web API (Learn: out-of-the-box forms and lists are not available on SPA sites) |
| 7. Server side and automation | `pp-serverlogic`; Microsoft `/add-cloud-flow` | Microsoft `/integrate-backend`, `/add-server-logic`, `/add-cloud-flow` |
| 8. Access and routing | `pp-pageaccessrule`, `pp-redirect` | Client routing with web role checks; data still protected by table permissions |
| 9. Hardening | `pp-headers` or Microsoft `/manage-headers`; `pp-firewall` or Microsoft `/manage-firewall`; `pp-securityreview` | Microsoft `/manage-headers`, `/manage-firewall`, `/audit-permissions`, `/scan-code` |
| 10. Release | `pp-download`, `pp-upload` or Microsoft `/deploy-site`; Microsoft `/plan-alm` and its ALM skills | Microsoft `/plan-alm`, `/deploy-site`, `/test-site` |
| 11. Final review | Microsoft `/security-review`, then `pp-securityreview` for the Liquid and Web API checks; `pp-cache` if changes do not show | Microsoft `/security-review`, `/test-site` |

## Builds in code

An SPA code site, server logic, PCF controls on forms and Dataverse plug-ins behind the site are code. Microsoft's plugins still build them; point the team to `hypervelocity-engineer` for the delivery workflow around that code (repository context, Research, Plan, Implement, Review with human gates, quality gates; `power-platform-code-handoff` for PCF and plug-ins). Give it the same brief.

## Other specialists

- Environments, ALM pipelines and data policies around the site, and the rest of the Power Platform solution: `power-platform-architect`.
- A Copilot Studio agent on the site: `copilot-agents-architect`.

## What each build brief contains

Write one brief per component, in the architecture file or as `build/<component>.md`:

- **Goal**: one sentence, with the assessment or requirement ID it serves.
- **AI skill to run**, by name (for example `pp-basicform` or Microsoft `/integrate-webapi`), and the install command if the plugin is missing.
- **Target**: environment placeholder (for example `https://contoso.crm.dynamics.com` or `<devEnvUrl>`), site name or `<siteId>`, data model, solution and publisher prefix.
- **Scope**: tables and columns, pages and templates, forms and list views, web roles and permission scopes, exactly as decided.
- **Constraints**: licensing, security (never `*` in `Webapi/<table>/fields` for sensitive tables), naming standards, brand and accessibility.
- **Acceptance checks**: what must be true when done (for example "a partner contact sees only orders for their own account", "anonymous visitors get no rows from `/_api/cr123_orders`").
- **Out of scope**: what the brief deliberately leaves out.

## Install commands

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install power-pages@power-platform-skills
/plugin install dataverse@power-platform-skills
```

The `dataverse` plugin is listed in the `power-platform-skills` marketplace and lives in `microsoft/Dataverse-skills`. The versions this plugin was tested against are in `upstream.json`.

## Rules

- Do not reimplement what a builder already does. If no AI skill covers a need, say so and record an open item; do not improvise an unsupported method.
- Never route SPA work to the `pp-*` AI skills: they read and patch classic site records.
- Do not mix live `pp-*` edits with a stale local download before an upload: download again, or diff, before Microsoft `/deploy-site` or `pp-upload`.
- After each component is built, update the architecture file with what was built and any deviation from the brief, and raise an ADR (`architecture-decision-record`) if the deviation changes a decision.
