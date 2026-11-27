---
name: extension-strategy
description: "Decide how to close each Business Central gap and keep the result updatable: configuration, standard features, an AppSource app, or a per-tenant extension (PTE) in AL, and who owns the code. Sets AL upgrade discipline for Business Central online: extend through events and interfaces, upgrade codeunits, obsoleting instead of deleting, AppSourceCop and PerTenantExtensionCop, breaking change validation, dependency management, preview sandbox testing before each April and October major update, the enforced update period, deployment through the Business Central admin center, AL-Go for GitHub CI/CD, telemetry, and AI agent tools for AL. WHEN: AppSource app or custom extension, per-tenant extension, PTE, AL development standards, will our customization survive updates, upgrade code, obsolete fields, AppSourceCop, breaking changes, AL-Go, CI/CD for Business Central, extension failed the update, deploy an extension to production, ISV app or build it ourselves."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Extension strategy

Every customization in Business Central online is an extension, and every extension must keep working through two major updates a year and monthly minor updates that Microsoft runs on its schedule. The question is never only "can we build it" but "who keeps it compatible, forever". Read the assessment (sections C1 and E2) first.

## 1. Decide per gap, cheapest durable option first

Work down this ladder for each gap and record the choice and the reason:

| Rung | Use when | Who carries update risk |
|---|---|---|
| Configuration and personalization | Setup, page personalization, profiles, report layouts, workflows, Power Automate approvals | Microsoft |
| Standard feature turned on | The capability exists, possibly in **Feature Management** ahead of becoming mandatory | Microsoft |
| AppSource app | A certified app covers the need, with a publisher, support terms and a release history | The publisher, under the commercial marketplace certification policies |
| Per-tenant extension (PTE) | The gap is specific to this customer, or no app fits | The PTE publisher, who agrees to keep the code current when it is installed |
| Outside Business Central | Heavy UI, external users, or logic that belongs to another system: Power Apps, Power Pages, Azure | The team that owns that system |

Rules:
- Check standard Business Central and AppSource before writing AL. When the customer asks for a module, work back to the requirement.
- An AppSource app is an ongoing dependency: confirm it exists for online, the countries in scope, its update record and its licensing, and that it does not clash with planned PTEs. If a PTE and an AppSource app clash, the PTE schema might have to be cleared to let the app take over ([Managing updates](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-update-management#environments-that-can't-get-updated)).
- A PTE needs a named owner after go-live. If nobody will own it, the answer is not a PTE.
- Microsoft states that the publisher of a Marketplace app or PTE owns updating it and providing upgrade code, and that incompatible extensions can make scheduled environment updates fail ([Maintain AppSource apps and per-tenant extensions](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/app-maintain), [Update lifecycle for customizations](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/devenv-customization-update-lifecycle)).

## 2. AL discipline for anything you build

Use `assets/extension-review-checklist.md` as the standard and as the review list. The core rules:

1. **Extend, never copy.** Subscribe to events, implement interfaces, extend tables and pages. Do not copy Microsoft objects to change them.
2. **Schema changes need upgrade code.** Write upgrade codeunits with upgrade tags for every data move, and test the upgrade from the previous released version, not only a fresh install.
3. **Obsolete, then remove.** Mark fields, tables and procedures `ObsoleteState = Pending` with a reason and tag, keep them for at least one major release, then `Removed`. Destructive **Force** schema sync on upload deletes data in removed tables or fields; use it only after a tested decision.
4. **Analyzers on in the build.** CodeCop and UICop always; PerTenantExtensionCop for PTEs; AppSourceCop for AppSource apps and for PTEs you want to keep clean. Stefano Demiliani shows that AppSourceCop skips breaking change checks on obsolete, Internal and OnPrem objects unless you turn on the matching validation settings and point it at a baseline version, which matters when `internalsVisibleTo` exposes internals (credited in `../../references/community-credits.md`).
5. **Watch deprecations.** Microsoft announces breaking changes at least a year ahead and the compiler warns about obsolete objects. Known dates: the **Extension Management** upload surface is deprecated and planned for removal in 2027 release wave 1, and from version 30.0 Microsoft pages cannot be exposed as OData endpoints ([Deprecated features in the platform](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform)).
6. **Dependencies are explicit.** Declare every dependency in `app.json`, keep ID ranges agreed per app, and avoid PTE chains that make one fix require several deployments.
7. **Telemetry from day one.** Online gives no SQL access, so telemetry is your evidence. Turn on environment telemetry in the admin center and add an Application Insights connection string to each app; Eric Wauters recommends starting with Microsoft's telemetry Power BI apps and KQL samples (credited). Mind privacy: app level telemetry sends data to the app publisher's resource.

## 3. Release discipline across the update calendar

Facts in `../../references/platform-facts.md`.

- **Every March and September:** create a preview sandbox, deploy all PTEs and AppSource apps, run the critical business tests. Microsoft also runs automated technical validation of production PTEs and emails the **Notification recipients**; make sure someone receives it.
- **When the major update is available:** copy production to a sandbox, update the sandbox now, retest, then schedule production in the update window. Stage a fixed PTE version with **Deployment Schedule** set to **Next major** when the fix only compiles against the new version.
- **Before the grace period ends:** anything still blocking can be uninstalled during the enforced period (data kept, recoverable with a compatible version), and you cannot restore to the old version afterwards.
- **Deploy PTEs** from the Business Central admin center **Manage Apps** or the Admin Center API, not from in-product upload.

## 4. ALM tooling

- **AL-Go for GitHub** (MIT, `microsoft/AL-Go`): AL-Go-PTE and AL-Go-AppSource templates for CI/CD, releases, continuous deployment to sandboxes and manual deployment to production. Freddy Kristiansen describes a PTE chain of development, QA with continuous deployment, a customer acceptance copy of production and production that receives only released builds through an approved deployment (credited). Azure DevOps pipelines are a valid alternative when the team already runs them.
- **AI agent tools for AL** (AL Language extension 17.0 and later): Language Model tools for GitHub Copilot in Visual Studio Code, the AL MCP server (`altool launchmcpserver`) for agents and CI, and the AL LSP server ([AI agent tools for AL development](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/developer/al-agent-tools/al-agent-tools-overview)). Treat agent output like any pull request: analyzers, tests and review still gate it.

## Output format

1. **Gap table:** gap, rung chosen, app or extension name, owner, update risk, reason.
2. **Extension inventory:** app, type (AppSource or PTE), publisher, dependencies, owner, analyzers, telemetry.
3. **Release calendar** for the next two major updates with named owners.
4. **Open items and risks.**
5. **Sources** with Learn URLs and the date checked.

Offer `architecture-decision-record` for each AppSource versus PTE decision with lasting cost, and `build-handoff` when the inventory is agreed.
