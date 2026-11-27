# Extension review checklist

Use this list to set the standard before development and to review each app before it reaches production. Mark each line Pass, Fail or Not applicable, with a note.

## Ownership

- [ ] The app has a named owner who will keep it compatible after go-live.
- [ ] Publisher name, app ID, ID range and version scheme are agreed and recorded.
- [ ] AppSource alternatives were checked and the reason for building is recorded.

## Design

- [ ] Changes use events, interfaces, table and page extensions; no copied Microsoft objects.
- [ ] No dependency on objects marked obsolete in the current or next version.
- [ ] No reliance on exposing Microsoft UI pages as OData endpoints (removed in version 30.0); integrations use API pages or custom APIs.
- [ ] Dependencies are declared in `app.json`; no unnecessary chains of PTEs.
- [ ] Permission sets ship with the app and follow least privilege.

## Upgrade safety

- [ ] Upgrade codeunits with upgrade tags cover every schema or data change.
- [ ] Upgrade tested from the last released version on a copy of production data.
- [ ] Removed elements went through `ObsoleteState = Pending` with reason and tag for at least one major release.
- [ ] No **Force** schema sync planned without a tested, documented decision about data loss.

## Quality gates

- [ ] CodeCop and UICop on; PerTenantExtensionCop on for PTEs; AppSourceCop on for AppSource apps.
- [ ] AppSourceCop breaking change validation configured against a baseline version, including obsolete, Internal and OnPrem symbols where relevant.
- [ ] Automated tests run in CI (AL-Go or Azure DevOps) on every pull request.
- [ ] Code produced with AI agent tools went through the same analyzers, tests and review.

## Operations

- [ ] Application Insights connection string set in `app.json`, and telemetry privacy reviewed.
- [ ] Environment telemetry turned on in the admin center.
- [ ] Deployment goes through the Business Central admin center **Manage Apps** or the Admin Center API.
- [ ] The app was tested on the preview sandbox before the last major update.
- [ ] **Notification recipients** include the app owner.
