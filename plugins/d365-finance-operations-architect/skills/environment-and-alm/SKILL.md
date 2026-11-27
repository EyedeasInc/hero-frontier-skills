---
name: environment-and-alm
description: "Design the finance and operations environment topology and ALM: Power Platform admin center (unified) versus an existing Lifecycle Services project, the LCS project creation freeze and the one-way migration to the admin center, unified developer environments (UDE), sandboxes and production, capacity-based provisioning and elastic compute, environment copy and transaction-less copy, backup and restore, service update cadence and pause rules, X++ source control, unified packages that combine X++ and Dataverse solutions, Azure Pipelines and the PAC CLI, and Commerce exceptions. WHEN: how many environments do we need, LCS or Power Platform admin center, migrate from Lifecycle Services, unified developer environment, replace cloud-hosted dev VMs, ALM for X++, unified package, Azure DevOps pipeline for finance and operations, service updates, environment copy, refresh a sandbox."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Environments and ALM for finance and operations

Read the assessment first (C1 to C3, D1, E2). Ground every statement in Learn; the dated facts are in `../../references/platform-dates.md`.

## Step 1: Which administration model applies?

| Situation | Model | Why |
|---|---|---|
| New Finance, Supply Chain Management or Project Operations customer | Power Platform admin center (unified) | No new Lifecycle Services implementation projects since February 16, 2026 ([LCS freeze](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/lcs-project-creation-freeze)). An exception request process exists; record it as an open item if the customer needs it. |
| Commerce, AX 2012 upgrade, on-premises, or tenant-to-tenant migration | Lifecycle Services project | Excluded from the freeze. Commerce production stays in LCS until Commerce in the admin center is generally available ([Commerce preview](https://learn.microsoft.com/dynamics365/commerce/dev-itpro/commerce-power-platform-admin-center)). |
| Existing LCS customer | Stay, then migrate environment by environment | Self-service migration is in public preview, one way, per environment; sandboxes first, production not recommended during preview ([migration](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/migrate-lifecycle-services-environments-power-platform-admin-center)). |

## Step 2: Topology

In the admin center, environments come from capacity, not slots: you need at least 1 GB of both operations and Dataverse database capacity free, and there is no fixed environment count ([unified overview](https://learn.microsoft.com/power-platform/admin/unified-experience/finance-operations-apps-overview)). Sandboxes and production share the elastic compute model, so a sandbox performance test predicts production ([elastic compute](https://learn.microsoft.com/power-platform/admin/unified-experience/elastic-compute)).

Propose a topology from the assessment, and size each environment's storage against the capacity pool from `licensing-estimate`:

| Environment | Type | Purpose | Data |
|---|---|---|---|
| One per developer (or per pair) | Unified developer environment (one AOS, no scaling) | X++ development, deploy and debug from Visual Studio | Copy of a sandbox when real data is needed |
| Build and test | Sandbox | Integration and automated tests | Transaction-less copy where possible |
| UAT | Sandbox | Business acceptance, service update validation (the UAT sandbox is what a pause or auto update targets first) | Copy of production, masked where required |
| Data migration and mock cutover | Sandbox (temporary) | Load rehearsals | Full volume |
| Training | Sandbox (optional) | End user training | Golden configuration |
| Production | Production | Live | |

A second production environment needs a reason recorded as a decision (geography, regulation, separate business). In the admin center it is provisioned from the tenant pool instead of a new LCS project.

## Step 3: Development environments

- Cloud-hosted development environments lose Power Platform integration and can't migrate; the unified developer experience needs a UDE ([UDE FAQ](https://learn.microsoft.com/power-platform/developer/unified-experience/finance-operations-faq)). Replace them: check X++ source into version control, provision a UDE, install the Visual Studio tools and point **Folder for your own custom metadata** at the source folder, copy a sandbox into the UDE for data, build and deploy with pipelines.
- A downloadable VHD remains an option for local development ([migration page](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/migrate-lifecycle-services-environments-power-platform-admin-center)).
- X++ lifecycle operations through AI skills run in Microsoft's `dataverse` plugin (`erp-xpp`), which needs Windows and PAC CLI 2.11.1 or later.

## Step 4: ALM

- **Package:** a unified package contains X++ modules and Dataverse solutions and is deployed with Azure Pipelines or the PAC CLI `package` commands; service principal authentication automates production deployment ([migration page, alternatives](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/lifecycle-services/migrate-lifecycle-services-environments-power-platform-admin-center), [CI/CD](https://learn.microsoft.com/power-platform/developer/unified-experience/finance-operations-pipelines)).
- **Flow:** build once, deploy the same package through test, UAT and production. In LCS, production is updated by promoting from a sandbox in the same project; in the admin center you deploy the unified package directly.
- **Branching and gates:** define branch policy, build validation, X++ best practice checks (compile runs them), unit tests and who approves production deployments. Record these in an ADR.
- **Packages and models:** plan them in `extensibility-strategy`.
- **Lifecycle operations in the admin center:** copy (includes code and data), transaction-less copy for smaller sandboxes, backup and restore (backups can't be downloaded as .bak or .bacpac; use a UDE with just-in-time database credentials for SQL work), **Administration mode** instead of maintenance mode.

## Step 5: Service updates

Four service updates a year (February, April, July, October); at least two a year must be taken and only one consecutive update can be paused; auto-update has two windows four weeks apart; April and October are the major waves ([One Version FAQ](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/get-started/one-version), [availability](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/get-started/public-preview-releases)). Plan:

- the update window against business blackout periods (year end, peak season);
- regression testing for each update in the UAT sandbox; RSAT is deprecated with support to May 15, 2027 (the deprecation lists on-premises), so agree the test tooling with the customer;
- new features arrive off and are turned on in **Feature management**.

## Step 6: Migrating from Lifecycle Services

Follow Microsoft's sequence and add these practitioner safeguards (credit: Adrià Ariste Santacreu, see community credits):

1. Build UDEs and the unified package pipelines in parallel with the current LCS process.
2. Check prerequisites: environment **Deployed**, linked to a Power Platform environment, storage deficit cleared, the person migrating is an admin of the linked Power Platform environment (LCS rights don't grant that), no Commerce.
3. Migrate a low-risk sandbox, then validate sign-in, admin center operations, a pipeline deployment, integrations, add-ins and an environment copy.
4. Keep at least one sandbox in LCS while production is in LCS; otherwise nothing can promote updates to production and you get an unplanned code freeze.
5. Plan about 15 minutes of downtime per AOS instance, outside business hours, with extra time reserved.
6. Expect differences: copies now carry code and can overwrite sandbox customizations; backups aren't downloadable; UDE and unified sandbox types can't be converted; the LCS slot isn't returned; the Asset library stays readable in LCS; Methodologies and Business process modeler move to the Dynamics 365 Implementation Portal and the business process catalog.
7. Migrate production last, when Microsoft recommends it for your release stage.

## Output

1. Administration model and why.
2. Topology table with capacity per environment.
3. ALM design: source control, packages, pipelines, gates, deployment identities.
4. Service update plan.
5. Migration plan (for LCS customers) with the validation checklist.
6. Open items and the ADRs to write (administration model, topology, ALM tooling).
