# Semantic model and report review checklist

Mark each item Pass, Fail or N/A, with a note. Severity for a Fail: **Blocker** (wrong numbers or data exposure), **Major** (performance or maintainability problem users will feel), **Minor** (polish).

## Model shape

| # | Check | Result | Note |
|---|---|---|---|
| M1 | Facts and dimensions are separate tables in a star schema; lookups are flattened into dimensions | | |
| M2 | Storage mode per table is chosen deliberately and documented (Direct Lake, import, DirectQuery, composite) | | |
| M3 | A date table exists, is marked as a date table, and auto date and time is off | | |
| M4 | Relationships are single direction unless a written reason exists; no unnecessary many-to-many | | |
| M5 | Relationship columns share data types; no floating point keys | | |
| M6 | Date and time are split where time is not needed; high-cardinality text columns are reduced | | |
| M7 | Unused columns, tables and measures are removed | | |
| M8 | Dataverse choice columns show labels; lookups resolve to dimension keys | | |
| M9 | Finance and operations data is scoped to the right legal entity; deleted rows (`isDelete`) are filtered | | |

## DAX

| # | Check | Result | Note |
|---|---|---|---|
| D1 | All values shown in reports come from explicit measures | | |
| D2 | Division uses `DIVIDE`; no `IFERROR` used to hide errors | | |
| D3 | Filters use columns, not whole tables | | |
| D4 | No two measures share the same definition | | |
| D5 | Column references are qualified with the table; measure references are not | | |
| D6 | No debugging functions (for example `EVALUATEANDLOG`) in production | | |

## Security

| # | Check | Result | Note |
|---|---|---|---|
| S1 | Row-level security reproduces the intended Dataverse or Dynamics 365 access, and the gap between Fabric and Dataverse security is documented | | |
| S2 | RLS logic is simple; no dynamic RLS across many-to-many relationships | | |
| S3 | Roles have members (groups), and roles without members are removed | | |
| S4 | Workspace roles and OneLake security match who may see the data | | |

## Naming, documentation, ALM

| # | Check | Result | Note |
|---|---|---|---|
| N1 | Visible objects use business names, no leading or trailing spaces or special characters | | |
| N2 | Every visible table, column and measure has a description | | |
| N3 | Format strings are set for dates, currency and percentages | | |
| A1 | The model is saved as a Power BI Project under source control | | |
| A2 | Development, test and production are separated with deployment pipelines or equivalent | | |
| A3 | Best Practice Analyzer (or the Power BI Authoring MCP best practice check) ran before release | | |

## Reports

| # | Check | Result | Note |
|---|---|---|---|
| R1 | Each page has one purpose and a limited number of visuals | | |
| R2 | Large tables use Top N or filters by default | | |
| R3 | Performance Analyzer shows no slow visuals on key pages | | |
| R4 | Text contrast is at least 4.5:1 and color is never the only signal | | |
| R5 | Meaningful visuals have alt text; decorative items are out of the tab order | | |
| R6 | Key information is not only in tooltips | | |
| R7 | Titles use plain words without unexplained acronyms; slicers sit in the same place on every page | | |
| R8 | Reports connect to a shared, certified semantic model | | |
