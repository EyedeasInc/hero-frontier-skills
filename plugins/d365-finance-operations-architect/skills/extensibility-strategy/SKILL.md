---
name: extensibility-strategy
description: "Decide how to meet finance and operations requirements that standard configuration does not cover: the customization ladder (configuration, Feature management, ISV, Power Platform, X++ extension), the extension model (Chain of Command method wrapping, event handlers, table, form and data entity extensions, extensible enums), why overlayering is not supported, extensibility requests to Microsoft, package and model planning, ISV coexistence, AI tools built on X++ with ICustomAPI, and the extension review checklist. Hands X++ build work to Microsoft's dataverse plugin erp-xpp. WHEN: customize Dynamics 365 Finance, X++ or Power Platform, Chain of Command, extension or overlayering, how many models and packages, migrate AX 2012 customizations, extensibility request, custom service, data entity, AI tool from X++."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Extensibility strategy

Every extension is code the customer maintains through at least two service updates a year. Read the fit gap list (assessment B2, D1) and decide, per gap, the lightest option that meets the requirement.

## Step 1: The customization ladder

| Rung | Use when | Watch for |
|---|---|---|
| 1. Configuration, workflow, Electronic reporting, personalization | Standard capability fits once set up | Configuration still needs ALM (data packages, documented setup) |
| 2. A feature in **Feature management** | Microsoft already ships it, off by default | Features become mandatory over time; plan when to turn them on |
| 3. ISV solution | A maintained product covers it | ISV release cadence versus Microsoft's four updates a year; package dependencies |
| 4. Power Platform on Dataverse | User experience, approvals, mobile capture, portals over ERP data through virtual tables or dual-write | Licensing for Power Platform users, multiplexing, API limits; design with `power-platform-architect` |
| 5. X++ extension | Business logic inside the ERP transaction, posting, validation, data entities, services | Upgrade testing, developer skills, Windows tooling |

Record the rung chosen and the rejected rungs for each gap.

## Step 2: Extension model facts

- Extensibility is the only customization framework in Finance, Supply Chain Management and Commerce; overlayering is not supported ([Extensibility home page](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/extensibility-home-page)).
- **Chain of Command:** an `[ExtensionOf]` final class wraps public and protected methods and must call `next`; you can't call `next` conditionally, though since Platform update 21 it can sit inside try, catch or finally; constructors can't be extended; methods marked `[Wrappable(false)]` can't be wrapped; form data source and control methods can be wrapped, but purely X++ methods on those nested types are not invoked at runtime yet ([Method wrapping and Chain of Command](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc)).
- Event handlers, table, form and data entity extensions, and extensible enums cover most other needs; private members are reachable only through public methods or an extensibility request ([Migrate from overlayering](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/migrate-overlayer-extension)).
- When a hook is missing, log an **extensibility request**. Microsoft adds it to the backlog; requests are not delivered as hotfixes, so plan for the delay ([Extensibility requests](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/extensibility-requests)).

## Step 3: Packages and models

Plan this before the first line of code. A practitioner rule that matches Learn's guidance (credit: Adrià Ariste Santacreu, see community credits):

- Treat a package as the container for the customer's own work and use models inside it to organize. Prefer one package with one model, or one package with a few models (for example by module), over a package per development.
- Many packages invite circular references, scatter extensions of the same table or form, and lengthen builds and pipeline solutions. Consolidating later is painful.
- Keep each ISV in its own packages as delivered; never modify ISV code, extend it.
- Name extension classes and elements with the customer's prefix, following [naming guidelines for extensions](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/naming-guidelines-extensions).

## Step 4: AX 2012 customizations

For each AX 2012 customization: retire it if standard now covers it, re-implement it as an extension, or log an extensibility request with enough context (Microsoft prefers to learn the requirement, not just the hook). Plan time for the request backlog and for developers to learn the extension model ([Migrate from overlayering](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/extensibility/migrate-overlayer-extension)).

## Step 5: Code for agents

When an agent needs business logic that forms and data entities don't expose, write an X++ class as an AI tool that implements `ICustomAPI` with security on its action menu item. It then appears on the **Synchronize Dataverse Custom APIs** form and through the ERP MCP server's `api_find_actions` and `api_invoke_action` tools. This needs a UDE, the Copilot for finance and operations packages, the Finance and Operations Virtual Entity solution and the **(Preview) Custom API Generation** feature ([Create AI tools](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-ai-plugins), [MCP](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp)). Design the agent side in `copilot-and-agents`.

## Step 6: Review checklist for each extension

- Traces to a requirement ID and a rung decision.
- Uses CoC or events, never copies standard code.
- Keeps transactions short; no user interaction inside a transaction; set based operations for volume.
- Has security (privileges, duties) and its license impact checked in the **License usage summary** after deployment. Practitioners report that Microsoft can't map custom objects and privileges to licenses for you, so review them explicitly (credit: Alex Meyer, see community credits; Learn's guidance is to check custom roles with User Security Governance).
- Has unit tests and is in the regression suite for service updates.
- Data entities built for integration are tested for volume; entities tuned for OData aren't always tuned for migration ([optimize data migration](https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/optimize-data-migration)).

## Output

1. Gap table: requirement, rung chosen, rejected rungs, owner, estimate.
2. Package and model plan with prefix and ISV list.
3. Extensibility requests to log.
4. Build briefs for `erp-xpp` (see `build-handoff`).
5. ADRs for the customization boundary and package plan.
