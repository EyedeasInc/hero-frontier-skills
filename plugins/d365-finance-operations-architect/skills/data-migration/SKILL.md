---
name: data-migration
description: "Plan data migration into Dynamics 365 finance and operations: configuration data versus migrated data (master data and open transactions), history strategy, the Data management framework with data entities and data packages, load sequence and dependencies, performance tuning (change tracking, set-based processing, batch threads, chunking), mock cutovers, cutover plan and go or no-go criteria, AX 2012 upgrade as an alternative path, and how Power Platform admin center environment copy and backups change refresh and rehearsal. WHEN: data migration plan for Dynamics 365 Finance, migrate customers vendors items open orders, opening balances, DMF data packages, how long will the load take, mock cutover, cutover plan, upgrade from AX 2012, golden configuration, migrate history."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Data migration for finance and operations

Read the assessment (C1, D3, E3). Data migration fails on ownership and rehearsal more often than on tooling, so the plan names a business owner for every data object and a rehearsal for every load.

## Step 1: Scope

Microsoft splits the work into two kinds of data ([data migration guidance](https://learn.microsoft.com/dynamics365/guidance/resources/migrate-data), [configuration and migration data](https://learn.microsoft.com/dynamics365/guidance/implementation-guide/data-management-configuration-data-migration)):

| Kind | Examples | Approach |
|---|---|---|
| Configuration data | Currencies, tax codes, posting profiles, parameters, number sequences | Build a golden configuration in a sandbox, export as data packages, version it with the release |
| Migrated data | Master data (customers, vendors, products, employees, fixed assets) and open transactions (open orders, open receivables and payables, on hand inventory, opening balances) | Extract, cleanse, map to data entities, load with DMF, reconcile |

Decide history explicitly. Migrating closed transactions is costly; the usual alternative is opening balances plus a read-only archive or a Fabric copy of the legacy data. Record the choice and the owner who accepted it.

## Step 2: Strategy document

Cover each point Microsoft lists: source and target systems, entities with volumes and direction, mode (full or incremental) and frequency, tools, sequence and dependencies, roles, and pre and post cutover activities. Keep migration rehearsals away from other testing, because loads disrupt test environments ([same page](https://learn.microsoft.com/dynamics365/guidance/implementation-guide/data-management-configuration-data-migration)).

## Step 3: Tooling

- **Data management framework** with data entities and data packages is the standard path ([data packages](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities-data-packages)). Use Microsoft's guidance articles for customers, products, sales orders, vendor invoices and general journals as entity starting points ([migrate data](https://learn.microsoft.com/dynamics365/guidance/resources/migrate-data)).
- Entities tuned for OData integration are not always tuned for migration. If a required entity can't meet the performance target, a developer can duplicate and optimize it (`extensibility-strategy`).
- Through AI skills, Microsoft's `dataverse` plugin `/dv-data` can import DMF data through supported APIs. It never writes to SQL directly; neither should any migration design.
- For analysis of loaded data on a UDE, `/erp-sql` gives temporary Reader access only.

## Step 4: Performance

From [Optimize data migration](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/optimize-data-migration):

- Test in a Tier 2 or higher sandbox (or a unified sandbox), never extrapolate from a development environment.
- Disable change tracking on the entities you load, use set-based processing where the entity supports it, set import threshold record count and task count, and decide per entity whether to run business validations, insert and update logic and `validateField`.
- Break large files into chunks; start with 1,000 records, then 10,000, then 100,000, and record batch group, batch servers and threads for each run.
- In unified environments sandboxes share production's compute model, so rehearsal timings are a better predictor ([elastic compute](https://learn.microsoft.com/power-platform/admin/unified-experience/elastic-compute)).

Keep a timing table per entity (records, format, settings, required time, actual time). It feeds the cutover plan.

## Step 5: Rehearse and cut over

- Run mock cutovers as close to the real one as possible, with the same data, tools, people, steps and timing, until they pass ([cutover strategy](https://learn.microsoft.com/dynamics365/guidance/implementation-guide/prepare-go-live-cutover-strategy)).
- Entrance criteria: approved migration, validation, communication, support, training and cutover plans; testing done or issues accepted; production ready; people available.
- Go or no-go: stakeholders sign off with reconciled data (record counts, balances, inventory value, open item totals by legal entity).
- In the admin center, environment copy includes code and data, and backups can't be downloaded; plan refreshes of rehearsal sandboxes with copies and transaction-less copies instead of .bacpac files ([migration page](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/migrate-lifecycle-services-environments-power-platform-admin-center)).

## Step 6: AX 2012 customers

Upgrade is supported from AX 2012 R2 or R3 on the latest cumulative update and still uses a Lifecycle Services project. It brings data with it but needs a data upgrade rehearsal, a functional test pass and a rollback plan ([AX 2012 upgrade](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/migration-upgrade/upgrade-overview-2012), [mock cutover](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/migration-upgrade/upgrade-cutover-testing)). Compare upgrade with a fresh implementation plus migration in an ADR: upgrade keeps history and setups (including their flaws); a fresh start allows redesign of legal entities, dimensions and roles.

## Output

1. Data object table: object, kind, source, volume, history decision, entity, owner, cleansing status.
2. Load sequence with dependencies.
3. Rehearsal plan with timing targets.
4. Cutover runbook outline and go or no-go criteria.
5. Risks and open items; ADR for history and cutover window (load-bearing).
