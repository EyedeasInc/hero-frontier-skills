---
name: data-model-and-process
description: "Design the Dynamics 365 Sales data model, processes and security: extend the standard account, contact, lead, opportunity, quote, order and product tables instead of duplicating them, products, price lists and currencies, business process flows within their limits, forecast hierarchies and rollups, sequences and segments, and the security model (business units hierarchical or matrix, owner and access teams, Microsoft Entra group teams, hierarchy security, column security, territories). Produces a design the dataverse and model-apps plugins can build. WHEN: Dynamics 365 Sales data model, custom tables in Sales, lead to opportunity process, business process flow design, opportunity stages, quote approval process, price lists, forecast configuration design, territories, business units for sales, record ownership across business units, owner teams vs access teams, hierarchy security, sales security roles, who can see which opportunities."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Sales data model, process and security

Dynamics 365 Sales runs on Dataverse and model-driven apps. Most good designs extend what Sales already has; most bad ones rebuild it beside the original. Read the assessment (B1 to B4, C1 to C3) first and design only for recorded requirements.

## 1. Data model: extend, do not duplicate

| Domain | Use | Watch for |
|---|---|---|
| Customers | **Account** and **Contact** | Do not create a custom "Customer" table. Learn's Sales guidance asks implementations to use account, contact, lead and opportunity because Copilot, forecasting and the agents depend on them ([UI/UX guidance](https://learn.microsoft.com/dynamics365/guidance/develop/ui-ux-guidance-sales-implementations)). |
| Pre-qualification | **Lead** | Decide whether every deal starts as a lead or existing customers go straight to opportunity. The Sales Qualification Agent works on leads. |
| Pipeline | **Opportunity** with opportunity products | Estimated revenue, estimated close date and forecast category feed forecasting; premium forecasting needs closed opportunities with actual value and close date filled. Splits across sellers or products need a custom rollup entity for forecasting. |
| Commercial documents | **Quote**, **Order**, **Invoice**, products, price lists, units, currencies | If an ERP is the price master, decide which system calculates prices before you design these (see `integration-patterns`). Set up units and products before price lists. |
| Goals | **Goal** | A restricted table: only Sales Professional or Sales Enterprise licensed users may create, update or delete goals. |
| Business-specific data | Custom tables and columns in your own solution with your publisher prefix | Hand to `dataverse` (`/dv-metadata`). Keep custom tables few; enable **Business process flows** on a custom table only if you need it (the setting cannot be undone). |

Rules:
- Every customization lives in a solution with a custom publisher, moved as managed downstream. Hand environment and ALM design to `power-platform-architect` (`environment-strategy`, `alm-strategy`).
- Turn on change tracking for any table you will use as a forecast rollup entity; forecasting needs it ([custom rollup entity](https://learn.microsoft.com/dynamics365/sales/configure-forecast-using-custom-rollup-entity)).
- Adding plug-ins or real-time workflows to a table changes the license needs of apps that use it ([license requirements for tables](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-entity-licenses)). Check before you add server logic to tables used by Power Apps-licensed users.

## 2. Processes

### Business process flows

Use a business process flow to guide stages, for example Qualify, Develop, Propose, Close across lead, opportunity and quote. Limits that shape the design ([business process flows overview](https://learn.microsoft.com/power-automate/business-process-flows-overview)):
- up to 10 active business process flows per table;
- up to 30 stages per process and 30 steps per stage;
- up to five tables in one multi-table process;
- branching depth is limited and branching rules use steps from the preceding stage only.

A workflow set on **Stage Exit** of the last stage never runs, because finishing a process is not a stage transition. Use a global workflow triggered on **Process Completed** or **Process Abandoned** instead.

### Automation around the process

| Need | Choose |
|---|---|
| Discount or quote approval, notifications, hand-offs | Power Automate cloud flow in the Sales context (covered by the Sales license when it uses the same data sources). Build with `power-automate`. |
| Cadence of seller activities (calls, emails, tasks) | **Sequences** in the sales accelerator, with segments and assignment rules. Playbooks are deprecated; do not design with them. Enterprise allows 1,500 sequence-connected records a month; Premium has no limit. |
| Next best action cards for sellers | Assistant cards created with Power Automate (card templates are no longer available). |
| Lead qualification at scale | Sales Qualification Agent (see `copilot-and-agents`). |

### Forecasting

Decide with the sales leader, then record it:
- **Template:** org chart (Manager field on User), territory, product, or a custom rollup and hierarchy ([select a template](https://learn.microsoft.com/dynamics365/sales/select-template-forecast)). Custom rollups support up to two levels of relationship between rollup and hierarchy tables; the hierarchy table must be hierarchy-enabled.
- **Periods:** several forecasts with different periods (monthly, quarterly) can run side by side.
- **Roles:** Forecast Manager configures; Forecast User views (Sales Enterprise and Premium).
- **Premium forecasting:** needs the right license, more than 10 closed opportunities with values and dates, open opportunities with estimates, real data, and system users as owners. Not available in GCC, France or India ([premium forecasting](https://learn.microsoft.com/dynamics365/sales/configure-premium-forecasting)).
- **History:** snapshots are deprecated; if the customer needs forecast history, plan a daily pull with the Forecast API into reporting (hand to `fabric-powerbi-architect`).

## 3. Security model

Start from the visibility rules recorded in C2, then choose the structure. Sources: [ownership-based security](https://learn.microsoft.com/power-platform/admin/wp-security-cds), [modernized business units](https://learn.microsoft.com/power-platform/admin/modernized-business-units-security), [hierarchy security](https://learn.microsoft.com/power-platform/admin/hierarchy-security), [security roles for Sales](https://learn.microsoft.com/dynamics365/sales/security-roles-for-sales).

| Requirement | Pattern |
|---|---|
| Divisions or regions that must not see each other's accounts | Child business units with Business Unit level roles |
| People who work across divisions (regional managers, shared inside sales) | **Matrix data access** (record ownership across business units): assign roles from each business unit the user needs; the record's owning business unit decides access, not the user's own unit |
| Groups that own records together (a key account team) | Owner team with its own roles; or a Microsoft Entra group team per business unit to manage membership in Entra |
| Ad hoc collaboration on a deal | Access team on opportunity (the sales team template grants Read, Write, Append, Append To) |
| Managers see what their reports see | Manager hierarchy security (needs at least user-level Read on the table) or position hierarchy |
| Margins, commission or other sensitive columns | Column (field) security profiles |
| Territory-based routing and forecasting | Territories, used by assignment rules and the territory forecast template |

Settings that surprise people, documented on Learn and walked through by Riccardo Gregori (credited in `../../references/community-credits.md`):
- With matrix access on, `AlwaysMoveRecordToOwnerBusinessUnit` (default true) still moves a record to the new owner's business unit when ownership changes; set it to false if records must stay in their business unit.
- `DoNotRemoveRolesOnChangeBusinessUnit` (default false) removes a user's roles when their business unit changes.
- `ManagersMustBeInSameOrParentBusinessUnitAsReports` (default true) blocks cross-unit reporting lines unless changed.
- Turning matrix access off later resets owning business units to match owners. Enable it in a non-production environment first.
- With matrix access on and users assigned to teams, the team's security role needs **Member's privilege inheritance** set to **Direct User (Basic) access level and Team privileges**.

Out-of-the-box roles to start from: Salesperson, Sales Manager, Sales, Enterprise app access or Sales Professional app access, Sales team member, Forecast Manager, Forecast User, Sequence Manager. Copy, do not edit, Microsoft's roles.

## Output

Write the design into the architecture file:
1. **Table map:** standard tables used, custom tables and columns with purpose and requirement ID.
2. **Process map:** business process flows (stages and tables), approvals and flows, sequences, forecast configuration.
3. **Security design:** business unit diagram (Mermaid if useful), teams, role matrix, hierarchy, column security, territories.
4. **Checks:** restricted tables, license impact of server logic, business process flow limits, deprecations, region limits for premium forecasting.
5. **Build handoff:** `dataverse` for tables and security, `model-apps` for apps and generative pages, `power-automate` for flows, a configuration checklist for forecasts and sequences (see `build-handoff`).
