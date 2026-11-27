---
name: mobile-offline-strategy
description: "Design the mobile and offline strategy for Dynamics 365 Field Service technicians: offline-first with the Field Service mobile app and the default Field Service Mobile offline profile, or the new mobile experience (Copilot summaries and AI-powered work order update, no offline), or a custom app; offline profile tables, filters, relationships and the 15 linked table limit, sync intervals, what does not work offline (purchase orders, agreements, RMA, RTV, inventory validation, knowledge articles, SharePoint documents, Export to PDF), offline JavaScript versus cloud flows, conflict detection, B2B guest technicians, Intune, device reset, and testing. WHEN: Field Service offline, technicians without signal, offline profile design, sync interval, new mobile experience vs offline, mobile app customization offline, conflict detection, Intune for Field Service mobile, offline JavaScript, technician app performance."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Field Service mobile and offline strategy

The Field Service mobile app is a model-driven app on Power Platform for iOS, Android and Windows, included in the Field Service license. Microsoft recommends setting up offline capabilities even when technicians usually have signal, because offline-first gives a fast, consistent experience. Source: [offline profile best practices](https://learn.microsoft.com/dynamics365/field-service/mobile/best-practices-limitations-offline-profile).

## Inputs

From the assessment: devices and platforms (C1), where there is no signal and for how long (C1), what technicians must do offline (C2), device management (C3), contractors (A2), and data volumes per technician (bookings per day, assets per site, photos per job). If any is unknown, record an open item rather than assuming always online.

## Decision 1: which mobile experience

| Option | Choose when | Trade-off | Source |
|---|---|---|---|
| **Field Service mobile app, offline-first** (Unified Interface) | Technicians lose signal, or performance and consistency matter | No access to the new mobile experience; some commands hidden offline | [Set up the offline profile](https://learn.microsoft.com/dynamics365/field-service/mobile/set-up-offline-profile) |
| **New mobile experience** (agenda, swipe actions, Copilot summary, AI-powered work order update in preview) | Reliable signal and the Copilot features are worth more than offline | Offline mode is not supported; offline users fall back to Unified Interface; not in the Windows app; enable it for everyone or per user through the Field Service New Mobile Experience security role | [Set up the mobile app](https://learn.microsoft.com/dynamics365/field-service/mobile/set-up-field-service-mobile) |
| **Mixed by group** | Some crews always connected, others not | Two experiences to train and support | Same pages |
| **Custom native app** (`mobile-app` plugin) | Only when `solution-fit` chose a custom build | You own offline sync design and every Field Service behavior you need | Hand to Microsoft's `mobile-app` plugin |

Record the choice per technician group as a decision. If a group is in both offline and new experience scope, the offline setting wins for them; say so.

## Decision 2: the offline profile

Start from the default **Field Service Mobile - Offline Profile** and add what you need. Rules from Microsoft Learn:

- **Keep the default profile.** It receives updates for unchanged table filters; a copy is unmanaged and does not. If you copy it, track the differences yourself.
- **Do not remove default tables.** Add your tables instead.
- **Never use "All records" or wide date ranges.** Download what scheduled work needs, for example only customer assets related to scheduled work orders. The default booking filter downloads active bookings that start or end today or in the next seven days.
- **Respect the limit of 15 linked tables**, counting downstream relationships.
- **Tables that cannot be used offline:** Purchase Order, Agreements, RTV and RMA. Adding them causes errors offline.
- **Features that need a connection:** inventory validation, SharePoint documents, viewing knowledge articles, Export to PDF, field mapping. Records created offline that do not meet filter conditions do not sync until they do.
- **Web resources are partially supported offline;** build custom controls as Power Apps component framework controls so they work in the app and the browser.

Write the profile design as a table: table, filter, relationships, files and images, sync interval, reason.

## Decision 3: sync timing and data volume

- Intervals run from five minutes to one day per table; the default is five minutes for bookings, work orders and their lines. Set slow-changing tables (accounts, products) to daily. A table can sync more often than its interval if a related table syncs faster.
- Sync only runs while the app is active and connected; on iOS and Android a started sync can finish in the background.
- For limited data plans, reduce photo resolution, limit views and forms to what technicians need, and consider restricting large syncs to Wi-Fi (an IT runbook view credited to Gestisoft; the data reduction checklist is on the Learn best practices page).

## Decision 4: logic on the device

Power Automate flows run only when the device is connected or at the next sync; plug-ins run on the server after sync. For logic that must run on the device without a connection, use **offline JavaScript**, and keep custom calls to the offline database to two to four concurrent requests. Prefer business rules where they are enough. Source: offline profile best practices; [workflows and scripts for the mobile app](https://learn.microsoft.com/dynamics365/guidance/resources/fs-mobile-automate-business-processes).

## Decision 5: conflicts

Conflicts are evaluated per record, not per field. The environment setting **Set conflict detection for mobile offline synchronization** decides who wins:

- **No** (default): the technician's offline change overwrites the dispatcher's change.
- **Yes**: the server change wins and the technician may see a sync conflict error. Microsoft's Power Apps guidance does not recommend turning it on if offline updates get rejected too often.

Choose deliberately with the dispatch lead, record it as a decision, and review **Settings** > **Sync Errors** in the first weeks. Source: [offline data sync](https://learn.microsoft.com/dynamics365/field-service/mobile/offline-data-sync), [resolve sync conflicts](https://learn.microsoft.com/power-apps/mobile/resolve-sync-conflicts).

## Decision 6: identity, devices and security

- Technicians sign in with organizational accounts. Guest (B2B) technicians have limits in the mobile app, including offline sync, and must switch to the guest tenant. Plan contractor sign-in explicitly. Source: [mobile app troubleshooting](https://learn.microsoft.com/troubleshoot/dynamics-365/field-service/mobile-app/mobile-app-common-issues).
- Assign the **Field Service-Resource** security role and field security profile; custom roles need the privileges the new experience requires.
- Mobile offline honors the security model except field-level security and field sharing; privilege changes apply at the next sync. Source: [best practices for offline apps](https://learn.microsoft.com/power-apps/mobile/best-practices-offline).
- Manage devices and app protection with Intune (licensed separately): [manage the mobile app with Intune](https://learn.microsoft.com/dynamics365/field-service/mobile/app-management-intune). Add an app reset to the leaver and device return checklist so the offline database is cleared.

## Testing plan

1. A sandbox on the same release cadence as production; test each monthly Field Service update against the offline profile.
2. Test in airplane mode and on poor networks: first sync time, delta sync, conflict cases, photos.
3. Measure first sync on the largest technician's data set; tighten filters if it is slow.
4. Turn on offline sync monitoring if available in the customer's region ([offline sync troubleshooting](https://learn.microsoft.com/dynamics365/field-service/mobile/offline-data-sync)).

## Output

Write `<customer>-fs-mobile-offline.md` (or a section of the architecture file) with: experience per group, the offline profile table, sync intervals, on-device logic, the conflict decision, identity and device management, the test plan, and open items. Offer ADRs for the experience choice and the conflict rule. Build handoff: profile changes in Power Apps (**Apps** > **Field Service Mobile** > **Settings**), controls with Microsoft's `pcf` plugin, a custom app with `mobile-app`.
