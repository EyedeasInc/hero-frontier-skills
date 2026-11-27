---
name: site-type-decision
description: "Decide whether a Power Pages site should be a classic site (non-SPA, enhanced data model, Liquid and web templates, edited in the design studio) or an SPA code site (React, Angular, Vue or Astro, client-side rendering, uploaded with pac pages upload-code-site), grounded in Microsoft Learn. Scores the requirements from the assessment against the documented differences (pages and styling workspaces, Liquid, out-of-the-box forms and lists, localization, SEO, who maintains content, team skills, ALM), records the decision with its trade-offs, and names who builds next: this plugin's pp-* AI skills for a classic site, Microsoft's power-pages plugin skills (create-site, deploy-site, activate-site, integrate-webapi, setup-auth, create-webroles and others) for an SPA. WHEN: classic or SPA, should we build a code site, non-SPA or SPA Power Pages, React portal or Liquid site, choose Power Pages site type, single-page application in Power Pages, enhanced data model site or code site, which Power Pages approach."
license: MIT
metadata:
  author: Victor Dantas
  version: "1.1.0"
---

# Power Pages site type: classic or SPA

Power Pages can host two kinds of site, and the choice decides which tools build it, who can change it after go-live, and which platform features come for free. It is load-bearing decision 2 in the assessment (`assessment-interview`). Make it from the customer's answers, not from the team's favorite framework.

## The two site types

| | Classic site (non-SPA) | SPA code site |
|---|---|---|
| What it is | Server-rendered pages built from Dataverse records: web pages, page and web templates, Liquid, basic forms, multistep forms, lists. New sites use the enhanced data model (`mspp_*` tables and `powerpagecomponent`). | A single-page application that runs entirely in the browser (client-side rendering), built with React, Angular, Vue or Astro. |
| How it is managed | Design studio, Power Pages Management app, Visual Studio Code, and `pac pages download` / `upload`. This plugin's `pp-*` AI skills edit the live records. | Only through source code and the CLI: `pac pages upload-code-site` and `download-code-site`. |
| Microsoft Learn | [Enhanced data model](https://learn.microsoft.com/power-pages/admin/enhanced-data-model) | [Create and deploy a single-page application in Power Pages](https://learn.microsoft.com/power-pages/configure/create-code-sites) |

## What Microsoft Learn documents about SPA sites

These are the differences that decide most cases. Re-check the Learn page above before you rely on them, because the SPA feature is changing quickly; record the date you checked.

- **Pages and Styling workspaces are not supported.** Pages, routing and page-level visibility live in the client code. Page-level security in the UI is done by checking the signed-in user's web roles from the global user object, while data stays protected by table permissions and web roles on the Web API.
- **Liquid and Liquid templates are not supported.** Data comes through the Power Pages Web API (`/_api/*`), so every table the site reads needs Web API site settings, table permissions and web roles.
- **Out-of-the-box lists and forms cannot be added.** Forms and grids are custom framework components over the Web API.
- **Localization is single-language at the platform level.** Multilingual UI is implemented in the client.
- **SEO support is limited** because of client-side rendering.
- **The progressive web app setting in the Set up workspace is not available.** PWA features are built in the framework code.
- **Same security model.** Identity providers, web roles, table permissions, site visibility and anonymous access governance work the same way as on classic sites.
- **Deployment and source control differ.** SPA sites deploy with `upload-code-site` (with `powerpages.config.json` controlling the compiled path and bundle cleanup). Learn's statements about Git integration for SPA sites have changed over time; check the current [SPA site ALM page](https://learn.microsoft.com/power-platform/alm/power-pages/power-pages-spa-alm) when ALM matters.
- **Prerequisites.** A recent `pac` CLI, a site on a supported version, and `.js` removed from the environment's blocked attachments.

## Decide

1. **Read the assessment.** Use `<customer>-pages-assessment.md`, sections A2, B1, B2, B4, C1, C2 and D2. If a criterion below has no answer, record it as an open item; do not guess it.
2. **Score each criterion.** For each row, write which site type the customer's answer favors and why, quoting the assessment ID.

| Criterion | Favors classic when | Favors SPA when |
|---|---|---|
| Who edits after go-live (B4, D2) | Business makers change pages, text and navigation in the design studio | Every change goes through developers and a release |
| Forms and lists (B2) | Standard create, edit, read-only forms, multistep wizards, record grids from Dataverse views | Highly interactive UI that out-of-the-box components cannot deliver |
| Design control (B4) | A theme and Bootstrap layout are enough | A strict design system or component library must be reused |
| Search engine visibility (B2) | Public pages must rank well | Most content sits behind sign-in |
| Languages (B2) | Several languages managed as site content | One language, or the team will build client-side localization |
| Team skills (D2) | Liquid, HTML, low code, Power Pages experience | React, Angular, Vue or Astro and TypeScript, with a build pipeline |
| Existing site (C1) | An existing classic site or portal to extend or migrate | A new site, or a front end already written in a supported framework |
| Data access (B1) | Liquid and FetchXML on the server, forms and lists bound to tables | Everything through the Web API, with field lists kept tight |
| ALM (C2) | Solutions, pipelines and `pac pages` upload and download are in place | A code repository and CI build already exist and the team owns them |

3. **Name the hard stops.** Some requirements decide on their own: a need for out-of-the-box basic forms, multistep forms or lists, design studio editing by makers, or Liquid rules for an existing site points to classic. A requirement for a framework-built, app-like experience that the customer will maintain in code points to SPA. State the hard stop and its source.
4. **Propose, do not decide.** Present the recommendation, the runner-up, and what the customer gives up with each, in business terms (who can change a page, cost of each change, search visibility, time to build). The customer's named decision owner decides.
5. **Record.** Write the result in the assessment decision log (or an open item if undecided), and offer `architecture-decision-record` to write an ADR. The ADR should cite the Learn pages above with the date checked.
6. **Mixed estates.** If two audiences need different things (for example a public, SEO-sensitive information site and a signed-in app-like workspace), say so and offer two sites as an option, priced separately with `pp-licensing` because capacity is counted per site.

## Who builds next

| Decision | Builds it | Notes |
|---|---|---|
| Classic site, existing or new | New site: Microsoft `/create-site` (Non-SPA route) and `/activate-site`, or the design studio. Then this plugin's `pp-*` AI skills record by record: `pp-webpage`, `pp-pagetemplate`, `pp-webtemplate`, `pp-basicform`, `pp-multistepform`, `pp-list`, `pp-weblink`, `pp-webrole`, `pp-tablepermission`, `pp-columnpermission`, `pp-pageaccessrule`, `pp-webapi`, `pp-serverlogic`, `pp-headers`, `pp-securityreview`. Microsoft `/edit-site` reshapes a downloaded classic site. | Do not mix live `pp-*` edits with a stale local download before an upload (see the plugin README). |
| Classic site on the standard data model | `pp-datamodel-migrate` or Microsoft `/migrate-datamodel` first, then the row above | Some Dynamics 365 templates cannot migrate yet; check the enhanced data model page. |
| SPA code site | Microsoft's `power-pages` plugin: `/create-site` (SPA template or scaffold), `/setup-datamodel`, `/add-sample-data`, `/integrate-backend`, `/integrate-webapi`, `/add-server-logic`, `/add-cloud-flow`, `/setup-auth`, `/create-webroles`, `/add-localization`, `/add-seo`, `/deploy-site`, `/activate-site`, `/test-site`, `/audit-permissions`, `/security-review`, `/plan-alm` | Microsoft `/edit-site` is for classic sites only and does not edit SPA sites. Change SPA pages in the source project, then redeploy with `/deploy-site`. |
| Either | `pp-licensing` for capacity, `pp-website` for the site lifecycle, `pp-firewall` or Microsoft `/manage-firewall` for WAF | |

Use `build-handoff` to turn the decision into build briefs.

## Rules

- Ground every product statement in Microsoft Learn with the URL and the date checked. If you cannot verify a claim, mark it "requires verification".
- Never pick the site type for the customer. Record a recommendation; the named owner decides.
- Do not promise an SPA feature Learn lists as unsupported, and do not build an SPA workaround with this plugin's `pp-*` AI skills: they edit classic site records.
- Use placeholders (Contoso, `<envUrl>`); never real tenant or site identifiers.
