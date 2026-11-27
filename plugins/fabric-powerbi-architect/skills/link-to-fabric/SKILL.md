---
name: link-to-fabric
description: "Design reporting and analytics over Dataverse and Dynamics 365 data: choose between the Power BI Dataverse connector (import or DirectQuery), Link to Fabric, and Azure Synapse Link; plan Link to Fabric prerequisites (System Administrator, workspace admin, capacity contributor, tenant settings, workspace identity), table selection and change tracking, finance and operations tables, low-latency sync and Change Data Feed, Dataverse storage impact, limits, and security in OneLake. WHEN: Link to Fabric, Dataverse to Fabric, Dynamics 365 reporting, Power BI on Dataverse, Synapse Link vs Fabric link, finance and operations data in Fabric, report on Dynamics 365 data, OneLake shortcuts, Dataverse analytics, Direct Lake on Dataverse."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Link to Fabric for Dataverse and Dynamics 365

Most business-app reporting starts with a choice of path. Pick it deliberately; changing later means rebuilding semantic models.

## Choose the path

| Situation | Path | Why | Source |
|---|---|---|---|
| Small result sets, near real-time, Dataverse security must apply in the report | Power BI **Dataverse connector, DirectQuery** | Live data, Dataverse role-based security; slower, and Microsoft suggests it for results under roughly 20,000 rows | [Power BI modeling guidance for Power Platform](https://learn.microsoft.com/power-bi/guidance/powerbi-modeling-guidance-for-power-platform) |
| Moderate volume, scheduled freshness is fine | Dataverse connector, **import** | Fast in-memory queries; the TDS-based connector has an 80 MB result limit per query | [Create a Power BI report from Dataverse](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-powerbi-connector) |
| Large volume, many tables, combining with other data, Dynamics 365 finance and operations | **Link to Fabric** | No-copy, no-ETL; data stays in Dataverse governance and appears in OneLake through shortcuts with a generated lakehouse and SQL endpoint | [Link to Microsoft Fabric](https://learn.microsoft.com/power-apps/maker/data-platform/fabric-link-to-data-platform) |
| You must land data in your own storage account and run your own pipelines | Azure Synapse Link | Export to your own Azure Data Lake; you manage storage and access | [Synapse Link versus Fabric link](https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-transition-faq) |

## Link to Fabric: prerequisites to confirm

From Microsoft Learn; check each with the customer's admins and record who confirmed it.

- **System Administrator** in the Power Platform environment.
- **Admin** of the Power BI or Fabric workspace, and **Capacity Contributor** (or capacity admin) on the capacity assigned to it. Workspace admin alone is not enough.
- A Fabric capacity, Power BI Premium or a Fabric trial on the workspace (**Workspace settings** > **Premium** shows **Trial** or **Premium capacity**).
- Fabric tenant settings allow creating Fabric items, creating workspaces, and access to OneLake data from apps external to Fabric.
- Permission to manage connections in Fabric (**Settings** > **Manage connections and gateways**).
- **Authentication:** Microsoft recommends **Workspace identity**, which avoids secrets and the service principal misconfiguration that Microsoft calls the most common setup failure. The identity is added to Dataverse as an application user with the right role.
- Capacity and workspace can now be in a different region or geography from the Dataverse environment. Confirm this meets the customer's residency rules before relying on it.

## Table selection and limits

- Tables need **Track changes** enabled; the wizard preselects those, and only selected tables consume storage. Manage tables later from **Manage tables**.
- **Finance and operations tables** are available when the environment is linked to finance and operations apps, are not preselected, and need row version change tracking; some entities cannot be enabled, in which case select the underlying tables. Microsoft's FastTrack team publishes an EntityUtil solution for building entity shapes from tables ([finance and operations data](https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-select-fno-data)).
- Link to Fabric can fail above **2,000** active change-tracked tables, and each record is subject to Dataverse per-record limits ([Fabric link FAQ](https://learn.microsoft.com/power-apps/maker/data-platform/fabric-link-faq)).
- **Storage:** the Delta Parquet replica counts toward **Dataverse database capacity**. Add it to the capacity estimate (`power-platform-architect` `estimate-licensing` if installed).
- Initial sync and updates can take up to about 60 minutes. **Low-latency sync** is rolling out automatically and needs minimum finance and operations builds; it writes timestamps as INT64, so check downstream readers that expect INT96. **Change Data Feed** keeps about 24 hours of row changes but adds compute and latency.
- Do not unlink and relink casually: unlinking removes the lakehouse and shortcuts, and relinking triggers a full initial sync.
- Do not depend on the generated lakehouse name; reference it by workspace and item ID.

## Security in Fabric

Data in the linked lakehouse is governed by Fabric, not by Dataverse security roles. Share the connection only as needed (Reader is enough to consume), restrict the workspace, and apply [OneLake security](https://learn.microsoft.com/fabric/onelake/security/get-started-security) and row-level security in the semantic model to reproduce who may see what. Record this as a design decision; it is the most common gap.

## Output

1. Path chosen per reporting need, with the reason and source.
2. Prerequisite checklist with owner and status for each item.
3. Tables to link (Dataverse and finance and operations), change tracking status, expected volume.
4. Storage and capacity impact (Dataverse database growth, Fabric capacity).
5. Security design in Fabric and in the semantic model.
6. Downstream: semantic models (Direct Lake on the lakehouse is the usual choice; see `semantic-model-standards`).
7. Open items.

Hands-on: Microsoft's `fabric-skills` and `powerbi-authoring` plugins, the Fabric Core MCP server and the Power BI Authoring MCP server.
