---
name: data-migration
description: "Plan data migration into Dynamics 365 Business Central online from another ERP: pick the Microsoft supported path (cloud migration from Business Central on-premises, Dynamics GP, Dynamics SL or Dynamics NAV through Business Central on-premises, custom SQL migrations, the Business Central 14 reimplementation tool, QuickBooks Desktop and Online migration extensions, configuration packages and Excel for everything else), decide what to bring (masters, open documents, opening balances, history), and design cleansing, rehearsals, reconciliation and cut-over. Notes support end dates for GP and NAV and the update scheduling traps during cloud migration. WHEN: migrate to Business Central, move from Dynamics GP, NAV to Business Central online, QuickBooks to Business Central, configuration packages, RapidStart, how much history to bring, opening balances, cut-over plan, cloud migration tool, data migration checklist, legacy ERP data."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Data migration

Migration decides whether finance trusts the new system on day one. Plan it as a project with owners, rehearsals and sign-off, not as a step at the end. Read the assessment (sections A2, B3, D3) first.

## 1. Pick the supported path

Microsoft's built-in cloud migration needs an on-premises source on SQL Server 2016 or later with database compatibility level 130 or higher ([Migrate on-premises data](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/migrate-data#supported-migration-paths)).

| Source | Path Microsoft documents |
|---|---|
| Business Central on-premises 25 or later | Cloud migration directly to online |
| Business Central on-premises 15 to 24 | Upgrade on-premises to at least 25, then cloud migration |
| Business Central on-premises 14 | Upgrade to at least 25 then migrate, or the Business Central 14 reimplementation tool for master data, opening balances, setup, supported open transactions and selected history |
| Dynamics NAV | Upgrade to Business Central on-premises, then switch to online. Data from tables with code customizations does not carry forward; customizations must be extensions |
| Dynamics GP 2015 and later | Built-in GP migration to online |
| Dynamics SL 2015 and later | Built-in SL migration to online |
| Other SQL sources | Custom cloud migration |
| QuickBooks Desktop or QuickBooks Online | Built-in migration extensions in the **Data Migration** assisted setup |
| Anything else | Configuration packages and Excel, or a partner tool; non-SQL sources can go through configuration packages |

Support dates that set urgency: Dynamics GP technical support ends December 31, 2029 (security updates until April 30, 2031); Dynamics NAV extended support ends January 2028 ([Migrate from Dynamics on-premises products](https://learn.microsoft.com/dynamics365/guidance/migrate/overview)).

Cloud migration trap: a scheduled major or minor update on the target environment runs the data upgrade on migrated data and turns off cloud migration. Postpone updates on the target environment in the admin center until migration and the data upgrade are complete (stated in Microsoft's update notes, for example [Update 20.1](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-20-1#good-to-know)).

## 2. Decide what to bring

Decide per data set and record each as a decision with the finance owner:

| Data | Typical choice | Ask |
|---|---|---|
| Setup (chart of accounts, posting groups, dimensions, payment terms) | Redesign, then load | Is the old chart of accounts worth keeping? |
| Masters (customers, vendors, items, bank accounts) | Clean, then load active records | Which records were used in the last 24 months? |
| Open documents (open orders, unpaid invoices, open purchase orders) | Load as open entries or documents | Who reconciles each subledger to the general ledger? |
| Opening balances | General ledger, customer, vendor, bank and inventory balances at cut-over | At period end or year end? |
| History | Summarized balances per period, or full history through cloud migration where supported; keep the old system or an archive read-only for detail | Who actually queries old detail, and for how many years must it be kept by law? |

History drives database size and therefore capacity cost (see `licensing-estimate`). Prefer summarized history plus an archive unless a supported migration path brings history cheaply.

## 3. Configuration packages and Excel

For data that does not come through a built-in migration:
- Configuration packages (formerly RapidStart) let you define tables and fields, export to Excel, import, review errors and apply. Yun Zhu's cautions are worth following: ledger entries do not load through packages, so post opening balances through journals; changing a primary key in Excel creates new records instead of renaming; the option to delete table records before processing can wipe data; and include as few fields as possible (credited in `../../references/community-credits.md`).
- Load in dependency order: setup, then masters, then open documents and journals.
- From version 25.3, predefined setup and evaluation packages were replaced by the Contoso Coffee demo data app for demo companies (credited to Yun Zhu; verify on Learn for your version). Do not plan on the old predefined packages.

## 4. Rehearse, reconcile, cut over

1. **Cleanse** in the source with named data owners (duplicates, inactive items, wrong addresses, unused accounts).
2. **Rehearse** at least twice in a sandbox copy, timing every step. The last rehearsal uses the real cut-over script.
3. **Reconcile** with finance sign-off: trial balance, subledger totals against control accounts, inventory quantity and value, open document counts.
4. **Cut over** at a period end, freeze the source, load deltas, reconcile again, then open the new system.
5. **Keep the source read-only** for the retention period or archive it, with access for auditors.

## Output format

1. **Path decision** per source with the Learn reference and prerequisites (versions, SQL compatibility level).
2. **Data scope table:** data set, choice, method, history depth, owner, reconciliation check.
3. **Rehearsal and cut-over plan** with dates and owners.
4. **Risks and open items** (data quality, history retention, update postponement during migration).
5. **Sources** with Learn URLs and the date checked.

Offer `architecture-decision-record` for the history decision and `build-handoff` for the migration work package.
