# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). Microsoft Learn and Microsoft's official plugins come first. Community techniques are paraphrased, never copied, labelled as practitioner notes where they appear, and credited below with the date we last checked the source. When community advice and Microsoft disagree, the plugin follows Microsoft and states the correction in the reference.

## Community authors and open source

| Name | Type | Status | What we drew on | Where it is used | Source | License | Checked |
|---|---|---|---|---|---|---|---|
| Nick Doelman | Person | MVP | Web templates as components, Rewrite-mode page templates for templated pages, rendering Liquid in page copy, site markers over hard-coded links, the special web role flags, treating tables without permissions as a locked door | `references/web-template-components.md`, `references/security-model.md` | [readyxrm.blog](https://readyxrm.blog/) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Nicholas Hayduk | Person |  | Pro-code forms, Web API and FetchXML patterns (including URL length limits), disciplined client-side JavaScript | `references/web-template-components.md`, `references/webapi-field-configuration.md` | [engineeredcode.com/blog](https://www.engineeredcode.com/blog) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Oleksandr Olashyn | Person | MVP | Catalog of lesser-known site settings and content snippets, including the lookup modal settings that Learn does not list | `references/site-settings-catalog.md` | [Portal settings list](https://www.dancingwithcrm.com/portal-settings-list/), [PowerAppsPortalSiteSettingsAndSnippets](https://github.com/OOlashyn/PowerAppsPortalSiteSettingsAndSnippets) | MIT (repository) | 2026-11-27 |
| Tino Rabe | Person |  | Liquid and web template patterns, FetchXML versus Web API, Open Graph meta tags from templates, a server logic behavior Microsoft later documented, and the per-environment minimum rule that inspired `pp-licensing` | `references/web-template-components.md`, `references/webapi-field-configuration.md`, `references/server-logic-objects.md`, `skills/pp-licensing` | [powerportals.de blog](https://powerportals.de/en/blog/), [Power Pages pricing calculator](https://tinorabe.de/en/tools/power-pages-pricing-calculator/) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Michel Mendes | Person |  | Table and column permissions, row-level security, CSP hardening, derived data that can leak restricted values | `references/security-model.md`, `references/web-template-components.md`, `references/webapi-field-configuration.md` | [michelcarlo.com](https://michelcarlo.com/) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Franco Musso | Person |  | Client-side JavaScript, CSS and data-attribute styling, integrating external JavaScript libraries | `references/web-template-components.md` | [francomusso.com](https://francomusso.com/) | All rights reserved (paraphrased, linked) | 2026-11-27 |
| Ulrikke Akerbak | Person | MVP | Further reading on Power Pages ALM, pro developer setup, theming, accessibility and Application Insights. No technique is paraphrased in this plugin yet. | README further reading | [ulrikke.akerbak.com](https://ulrikke.akerbak.com/category/power-platform/power-pages/) | All rights reserved (linked only) | 2026-11-27 |
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, probe, record each statement as a decision, assumption, constraint or open item, never invent answers, flag load-bearing decisions. Adapted for Power Pages. | `skills/assessment-interview` | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Field notes from building and securing classic Power Pages sites. Only facts Microsoft documents publicly are stated as facts, each linked to Learn. | Throughout | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## Microsoft official plugins (the base layer)

Listed with tested versions in [`upstream.json`](../upstream.json): the `power-pages` plugin from [microsoft/power-platform-skills](https://github.com/microsoft/power-platform-skills/tree/main/plugins/power-pages), the `dataverse` plugin from [microsoft/Dataverse-skills](https://github.com/microsoft/Dataverse-skills), the Microsoft Learn MCP server and the Power Platform CLI (`pac`). The plugins are MIT licensed. The `pp-*` AI skills were cross-checked against the `power-pages` plugin so that the README routes each task to the right one.

## Microsoft Learn (authoritative)

Site type and data model
- Create and deploy a single-page application in Power Pages: https://learn.microsoft.com/power-pages/configure/create-code-sites
- Develop and promote a Power Pages SPA code site across environments: https://learn.microsoft.com/power-platform/alm/power-pages/power-pages-spa-alm
- Enhanced data model: https://learn.microsoft.com/power-pages/admin/enhanced-data-model
- Migrate standard data model sites to enhanced data model: https://learn.microsoft.com/power-pages/admin/migrate-enhanced-data-model

Web API and server logic
- Portals Web API overview: https://learn.microsoft.com/power-pages/configure/web-api-overview
- Migrate from the Web API wildcard: https://learn.microsoft.com/troubleshoot/power-platform/power-pages/migrate-web-api-wildcard
- Server logic overview: https://learn.microsoft.com/power-pages/configure/server-logic-overview
- Author server logic: https://learn.microsoft.com/power-pages/configure/author-server-logic
- Server objects: https://learn.microsoft.com/power-pages/configure/server-objects

Security
- Table permissions: https://learn.microsoft.com/power-pages/security/table-permissions
- Create web roles: https://learn.microsoft.com/power-pages/security/create-web-roles
- Set column permissions: https://learn.microsoft.com/power-pages/security/column-permissions
- Enable enhanced authorization: https://learn.microsoft.com/power-pages/security/unify-pages-security-with-dataverse
- Set page permissions: https://learn.microsoft.com/power-pages/security/page-security
- Security best practices: https://learn.microsoft.com/power-pages/security/security-best-practices

Templates, Liquid and configuration
- Web templates as components: https://learn.microsoft.com/power-pages/configure/web-templates-as-components
- Liquid filters: https://learn.microsoft.com/power-pages/configure/liquid/liquid-filters
- Configure site settings: https://learn.microsoft.com/power-pages/configure/configure-site-settings
- Important changes and deprecations: https://learn.microsoft.com/power-pages/important-changes-deprecations

Operations and licensing
- How server-side caching works: https://learn.microsoft.com/power-pages/admin/clear-server-side-cache
- Site Checker performance: https://learn.microsoft.com/power-pages/admin/site-checker-performance
- Power Platform licensing FAQ (Power Pages): https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#power-pages
- Pay-as-you-go meters: https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters

*Not a Microsoft product. Community-led by [Zero to Hero](https://fromzerotoheroes.com). Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
