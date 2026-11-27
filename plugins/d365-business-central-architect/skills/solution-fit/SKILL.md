---
name: solution-fit
description: "Decide whether Dynamics 365 Business Central online fits a customer, which license edition and experience each company needs, and how to lay out environments and companies. Weighs legal entities, countries and localization, process depth, volumes and growth against what Microsoft documents for Business Central, and hands enterprise-scale cases to a Finance and Operations assessment instead of stretching Business Central. Designs the environment and company topology (production, sandboxes, one environment per country or business unit, many companies per environment trade-offs), the update calendar and the admin center operating model. WHEN: is Business Central right for us, Business Central or Finance and Operations, Business Central vs F&O, Essentials or Premium, do we need manufacturing, how many environments, one environment or many, companies per environment, multi-country Business Central, update window, admin center setup, outgrowing QuickBooks."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Business Central solution fit

Answer three questions in order, each with sources: does Business Central fit, which edition and experience each company needs, and how the environments and companies are laid out. Read the assessment file (`<customer>-bc-assessment.md`) first; if sections A3, B1, B2 or B3 are empty, run `assessment-interview` for those sections before you conclude anything.

## 1. Does Business Central fit?

Microsoft positions Business Central as a business management solution for small and mid-sized organizations, covering finance, sales, purchasing, inventory, projects, warehouse, assembly, manufacturing and service. Microsoft also documents that online has no fixed limit on users or database size, that thousands of customers run with more than 100 users and some with well over 1,000, and that larger organizations scale by adding environments ([Service scalability](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/service-scalability), [Welcome to Business Central](https://learn.microsoft.com/dynamics365/business-central/welcome)). So user count alone never decides it. Score these signals and show the score to the user:

| Signal | Points toward Business Central | Points toward a Finance and Operations assessment |
|---|---|---|
| Legal entities and countries | A handful of entities, countries on Microsoft's localized list or covered by a partner localization app | Many entities across many countries with shared services, complex intercompany and fast group close |
| Process depth | Standard order to cash, procure to pay, inventory, light manufacturing, projects, service | Advanced manufacturing (process, lean, mixed mode at scale), advanced warehouse and transportation, retail and commerce at scale, public sector or deep project accounting |
| Volumes | Within the per-environment figures Microsoft publishes as real customer examples (for example thousands of invoices per hour) | Sustained volumes well beyond those examples in one legal entity |
| Organization | Finance and operations team small enough that one partner and a few key users can own the system | Global process owners, center of excellence, multi-year rollout program |
| Budget and time | Fast implementation, configuration over code | Long program with dedicated integration and data teams |

Rules:
- Do not invent a numeric cutoff. Microsoft publishes none. Say which signals point where and why.
- When three or more signals point to Finance and Operations, say so plainly and hand off: hand off to the `d365-finance-operations-architect` plugin in this marketplace for a Finance and Operations solution assessment, and use `frontier-engineer` to compare Dynamics 365 options at executive level. Microsoft's `dataverse` plugin covers hands-on Finance and Operations work (`erp-sql`, `erp-xpp`). Do not keep designing Business Central workarounds for an enterprise problem.
- When the customer is small and coming from QuickBooks, say that Business Central ships QuickBooks Desktop and QuickBooks Online data migration extensions ([Change from QuickBooks](https://learn.microsoft.com/dynamics365/business-central/across-quickbooks-to-business-edition)).
- Record the outcome as a decision (load-bearing decision 1) or as a load-bearing open item with an owner.

## 2. Edition and experience per company

- **Essentials** covers all common business functionality. **Premium** adds Manufacturing and Service Management. The company's **Experience** field (on **Company Information**) controls which features all users of that company see, and Essentials users cannot sign in to a company whose experience is **Premium** ([Enable premium features](https://learn.microsoft.com/dynamics365/business-central/ui-experiences)).
- So decide per company, not per person: if a company needs Manufacturing or Service Management, every full user who works in that company needs Premium. Companies without those processes can stay on the Essentials experience for Essentials users.
- Limited users (approvals, time, expenses, light updates) are Team Members; shared terminals are Device licenses; outside accountants use the free External Accountant licenses (up to three); people who only read records shared in Teams can use supported Microsoft 365 licenses. Details and sources: `../../references/licensing-facts.md`.
- Hand the user counts to `licensing-estimate`.

## 3. Environments and companies

Use `../../references/platform-facts.md`. Design rules:

1. **One production environment per country or localization** is the starting point, because each environment is tied to one country and its localization. Essentials and Premium include one production and three sandboxes; each Additional Environment Add-on adds one production, three sandboxes and 4 GB.
2. **Companies per environment.** Several legal entities in one country usually share an environment (shared extensions, one update, simple intercompany). Microsoft warns that many companies in one environment make updates, copies and restores slower and access harder to manage, because the environment is the unit of all admin operations ([Many companies per environment](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/environment-company-limit)). Split when update timing, apps, security or data volume differ.
3. **Sandboxes.** At minimum: development, test or acceptance (a copy of production before each major update), and a spare. Use **Match production configuration** for performance tests (72 hours, three times a month per tenant).
4. **Update calendar.** Major updates in April and October with a five month update period, then a grace month, then enforcement; minor updates monthly. Set each environment's update window to a low impact time, schedule production after acceptance testing on a copy, and name **Notification recipients** at the customer and the partner. Microsoft can apply cluster level service updates outside the window; Stefano Demiliani notes these can briefly interrupt sessions, so the window alone is not a guarantee (credited in `../../references/community-credits.md`).
5. **Admin model.** The internal admin and the partner (delegated admin) use the Business Central admin center for environments, apps, updates, capacity and notifications. Per-tenant extensions are uploaded from the admin center or the Admin Center API; the in-product **Extension Management** upload is deprecated and planned for removal in 2027 release wave 1.

## Output format

1. **Fit verdict** in one sentence (Business Central fits, fits with named risks, or needs a Finance and Operations assessment), then the signal table with each row scored.
2. **Edition per company** table: company, country, experience, full users, Team Members, Device, why.
3. **Topology** table: environment, type, country, companies, purpose, update window, and the add-ons it implies.
4. **Risks and open items** with owners.
5. **Sources** with Learn URLs and the date checked.

Offer `architecture-decision-record` for the fit verdict and the topology, and `licensing-estimate` for the numbers.
