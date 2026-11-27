---
name: semantic-model-standards
description: "Set and check standards for Power BI semantic models and reports built on business application data: star schema with conformed dimensions, storage mode choice (import, DirectQuery, Direct Lake, composite), date tables, relationships, DAX hygiene, row-level security that reproduces Dataverse or Dynamics 365 access, naming and descriptions, ALM with Power BI Projects, Git integration and deployment pipelines, and report standards (page budget, performance, accessibility). Grounded in Microsoft Learn guidance, with Best Practice Analyzer rules as an automated check. WHEN: semantic model standards, Power BI modeling best practices, review my Power BI model, star schema for Dynamics 365, Direct Lake or import, row-level security for Dataverse data, report standards, Power BI accessibility, Power BI ALM, deployment pipelines, best practice analyzer."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Semantic model and report standards

Business-app data is normalized for transactions; reports need it shaped for analysis. These standards make models fast, safe and maintainable by someone other than their author. Use `assets/model-review-checklist.md` for reviews; the `model-reviewer` agent applies it read-only.

## Model standards

1. **Star schema.** Facts (events and transactions) and dimensions (customers, products, dates, organization) with one-to-many relationships from dimension to fact. Flatten snowflaked lookups from Dataverse into the dimension. Microsoft's guidance: [Understand star schema and the importance for Power BI](https://learn.microsoft.com/power-bi/guidance/star-schema).
2. **Choose storage mode per need** ([DirectQuery decision guide](https://learn.microsoft.com/power-bi/connect-data/desktop-directquery-about), [table storage modes](https://learn.microsoft.com/power-bi/transform-model/desktop-storage-mode)):
   - **Direct Lake** on the lakehouse created by Link to Fabric for large volumes and frequent change ([Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview)). Know the difference between Direct Lake on OneLake (no DirectQuery fallback) and Direct Lake on SQL (falls back to DirectQuery for views, SQL granular security or guardrails).
   - **Import** when the model fits in memory, latency between refreshes is acceptable, and transformations are needed. Reduce data on the way in ([data reduction](https://learn.microsoft.com/power-bi/guidance/import-modeling-data-reduction)).
   - **DirectQuery** to Dataverse only for small, near real-time results where Dataverse security must apply.
   - **Composite** models when you mix; Direct Lake plus import keeps regular relationships.
3. **A marked date table**; turn off auto date and time.
4. **Relationships:** single direction by default; bi-directional and many-to-many only with a written reason. Relationship columns share a data type.
5. **DAX hygiene:** explicit measures, `DIVIDE` for division, filter by columns not whole tables, no duplicate measure definitions, no debugging functions in production ([DAX guidance](https://learn.microsoft.com/power-bi/guidance/dax-avoid-avoid-filter-as-filter-argument)).
6. **Choice and lookup columns from Dataverse:** bring labels, not only integer codes; resolve lookups to dimension keys. For finance and operations data, scope every table to the right legal entity (company) deliberately, and handle deleted rows: Microsoft documents that Synapse Link keeps deleted finance and operations rows with an `isDelete` field ([finance and operations data](https://learn.microsoft.com/power-apps/maker/data-platform/azure-synapse-link-select-fno-data)); check how your linked tables mark them.
7. **Security:** reproduce who may see what with row-level security (keep the logic simple, avoid dynamic RLS across many-to-many) ([RLS guidance](https://learn.microsoft.com/power-bi/guidance/rls-guidance)). Data in Fabric does not inherit Dataverse security roles; say so in the design.
8. **Naming and descriptions:** business names, no technical prefixes in visible objects, a description on every visible table, column and measure (agents and Copilot use them too).
9. **ALM:** save as Power BI Project (PBIP and TMDL) under source control ([Power BI Projects](https://learn.microsoft.com/power-bi/developer/projects/projects-overview)), use [Fabric Git integration](https://learn.microsoft.com/fabric/cicd/git-integration/intro-to-git-integration) and [deployment pipelines](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines) from development to test to production.
10. **Automated check:** run Best Practice Analyzer rules (performance, DAX, error prevention, maintenance, naming, formatting) before every release. The rule set Microsoft maintains in the `microsoft/Analysis-Services` repository (MIT) is the reference this plugin's checklist paraphrases; the Power BI Authoring MCP server can also evaluate a model against modeling best practices.

## Report standards

- **One purpose per page**, few visuals per page; move detail to drillthrough pages and tooltips. Limit rows in tables with Top N filters ([optimization guide](https://learn.microsoft.com/power-bi/guidance/power-bi-optimization)).
- **Measure performance** with [Performance Analyzer](https://learn.microsoft.com/power-bi/create-reports/performance-analyzer) before publishing.
- **Accessibility** per Microsoft's checklist: text contrast of at least 4.5:1, color never the only signal, alt text on meaningful visuals, logical tab order, no key information only in tooltips, consistent slicer placement ([design for accessibility](https://learn.microsoft.com/power-bi/create-reports/desktop-accessibility-creating-reports)).
- **Consistent theme** and titles in plain words, no unexplained acronyms.
- **Thin reports** connected to shared, certified semantic models rather than one model per report.

## When Microsoft and community advice differ

The Best Practice Analyzer rules are community and Microsoft maintained heuristics, not product rules. Where a rule conflicts with Microsoft Learn guidance for your storage mode (for example, Direct Lake guardrails or composite model behavior), follow Learn and note the exception in the model's documentation.

## Output

For a new model: the standards above as a short design note with decisions for storage mode, security and ALM. For a review: the checklist with pass, fail or not applicable per item, findings by severity, and fixes. Hands-on changes go through Microsoft's `powerbi-authoring` plugin or the Power BI Authoring MCP server.
