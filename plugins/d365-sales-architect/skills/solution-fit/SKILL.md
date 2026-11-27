---
name: solution-fit
description: "Decide how a sales organization should be served: Dynamics 365 Sales Professional, Sales Enterprise, Sales Premium or Microsoft Relationship Sales per persona, Team Members or Power Apps for light users, Sales Hub customized versus a custom model-driven app, or a custom Power Apps CRM instead of Dynamics 365 Sales. Weighs features that exist only in certain licenses (forecasting, sequences, predictive scoring, conversation intelligence, relationship insights, Sales agent access), restricted tables, time to value and long-term maintenance, and ties every choice to a requirement and a Microsoft Learn source. WHEN: Sales Professional or Enterprise, do we need Sales Premium, Sales vs Power Apps, build our own CRM on Dataverse, custom model-driven app instead of Dynamics 365 Sales, Sales Hub or custom app, which license for sales support, Team Members or Power Apps, recommend a CRM architecture, solution fit."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Solution fit for a sales organization

Recommend one composed answer per persona, then the reasoning. The question is rarely "Sales or not"; it is usually a mix such as Sales Premium for account executives, Sales Enterprise for inside sales, Team Members for support staff and a Power Apps dashboard app for executives.

Every license and every app in the answer must serve a named requirement.

## Inputs

1. Read `<customer>-sales-assessment.md` if `assessment-interview` produced one. Use only decisions and constraints as firm inputs; carry assumptions as assumptions.
2. If there is no assessment, ask at most five questions that change the answer: who uses it and how (create or read), the deal complexity, whether they need forecasting, sequences or call recording, which Microsoft 365 and Copilot licenses they hold, and who will build and maintain it. If the user cannot answer, state the assumption and mark it.

## Step 1: license per persona

Use `../../references/sales-licensing-facts.md` for what each license includes and the rules that catch people out.

| Persona and need | Lean toward | Why, and what to check |
|---|---|---|
| Sellers with a simple process (accounts, contacts, leads, opportunities, quotes), no forecasting or cadences | **Sales Professional** | Lower tier; its tables are a subset of Sales Enterprise. Learn lists forecasting and sequence roles for Enterprise and Premium only, so confirm Professional entitlements in the Licensing Guide before promising either. |
| Sellers who need forecasting, territories, full customization, light use of sequences and scoring | **Sales Enterprise** | Includes Sales Hub, conversation intelligence without a limit, and 1,500 sequence-connected and 1,500 predictively scored records a month. |
| Sellers who live in cadences, need predictive scoring at scale, premium forecasting, relationship insights from Exchange | **Sales Premium** | No monthly limits on those features; premium forecasting is not available in GCC, France or India. Microsoft's pricing page says it includes 1,000 Copilot Credits per user a month. |
| Sellers who prospect on LinkedIn and want it inside the CRM | **Microsoft Relationship Sales**, or Sales plus LinkedIn Sales Navigator Advanced Plus | Relationship Sales is bought through a representative or partner; the integration needs Advanced Plus. |
| Support staff who read sales data and add notes and activities | **Team Members** | Sales Team Member app only, up to 15 tables, no custom apps. If they update opportunities or quotes routinely, they need a Sales license. |
| Executives who only read dashboards and a few tables | **Power Apps Premium** (or pay-as-you-go) with a custom model-driven app, or Power BI | Read-only use of Sales tables needs no Dynamics 365 license. They may not use Sales Hub. Confirm the Licensing Guide terms with the partner. |
| Partners or distributors outside the tenant | Power Pages site | Hand to `power-platform-architect`. |

Then check the combination:
- **One app per license.** Sales Professional users use the Sales Professional app; Enterprise and Premium users use Sales Hub. Mixing is allowed in a tenant but plan app access by role.
- **Sales agent.** Users without Microsoft 365 Copilot get CRM-only Sales agent access, and only on Sales Enterprise or Premium. Professional users get none.
- **Capacity.** If sequences or scoring volume exceeds the Enterprise monthly figures, price Premium for the users who need it (`licensing-estimate` flags this).

## Step 2: Sales Hub, customized Sales Hub, or a custom app

Microsoft recommends starting in Sales Hub ([Sales Hub app versus a custom app](https://learn.microsoft.com/dynamics365/sales/saleshub-customapp), [UI/UX guidance](https://learn.microsoft.com/dynamics365/guidance/develop/ui-ux-guidance-sales-implementations)).

| Situation | Choose |
|---|---|
| Standard sales practice, little customization; or combining Sales with a few tables from another first-party app | **Customize Sales Hub** (forms, views, site map, business process flows). Microsoft merges its updates with your customizations, and new features arrive without UI work. |
| A role outside the sales organization (executives, auditors), a custom sales process the sales module does not fit, many custom tables, or a lean app without first-party components | **Custom model-driven app** beside Sales Hub, built with `model-apps`. The customer owns adding new Sales features to it. |

Always use the core Sales tables (account, contact, lead, opportunity) rather than custom look-alikes; Learn calls this out because Copilot, forecasting and the sales agents are built on them.

## Step 3: Dynamics 365 Sales or a custom Power Apps CRM

Run this comparison when the customer asks for it or when cost per seller is the main driver. Do not let it become a price-only decision.

| Factor | Dynamics 365 Sales | Custom model-driven app on Power Apps Premium |
|---|---|---|
| License cost per user | Higher (Sales US list prices from Microsoft's pricing page in `licensing-estimate`, or the customer's quote, which overrides them) | Power Apps Premium, $20 per user per month at list on Learn |
| Data model | Lead, opportunity, quote, order, invoice, products and price lists with Microsoft's logic, maintained by Microsoft | Designed, built and maintained by the customer; read-only use of existing Sales tables is allowed, writing Goal is not |
| Forecasting, sequences, predictive scoring, conversation intelligence, relationship analytics | Built in, by license tier | Rebuild or give up |
| Copilot in Dynamics 365 Sales, the Sales agent CRM-only access, the autonomous sales agents | Available by license | Not available; custom Copilot Studio agents over your own tables instead, billed in Copilot Credits |
| Time to value | Days to first use | Weeks to months of design, build and test |
| Ongoing cost | Configuration and admin | A product team: every new requirement is development |
| Lock-in and flexibility | Microsoft's process shape, extensible | Full control of the user experience |

Rule of thumb: a custom build fits when the process is genuinely not a sales pipeline (grant management, membership, case-like workflows), the users need very little of the table above, or the customer already runs a Power Apps team that will own it for years. When the customer wants a sales pipeline with forecasting and AI, compare over at least three years with build and maintenance effort included, because the seat price difference alone hides most of the cost. Show the numbers from `licensing-estimate` (it has a custom build comparison) and state build effort as an assumption with an owner, never as a fact.

Licensing edges (multiplexing, custom apps used by Dynamics 365 users, replicating Sales functionality) are decided by the Licensing Guide. Say what Learn states, link the guide, and record an open item for the licensing partner.

## Hard checks before you recommend

1. **Licensing:** every persona has a license that covers what it does (`licensing-estimate`).
2. **Features by tier:** nothing in the design depends on a feature the chosen tier does not include.
3. **Region:** premium forecasting and Sales Premium features are limited to some regions and languages ([system requirements](https://learn.microsoft.com/dynamics365/sales/system-requirements-for-sales-apps)).
4. **Deprecations:** nothing relies on items in `../../references/deprecations-and-dates.md` (for example playbooks, forecast snapshots, the Sales Close Agent, the Sales Hub Dialer).
5. **Restricted tables:** custom apps for Power Apps users do not write to Goal.

## Output

Write the recommendation into the assessment file under a new heading, or as `<customer>-sales-architecture.md`:

1. **Recommendation** in three to six plain sentences.
2. **Persona table:** persona, count, license, app, why (requirement ID), Learn source.
3. **App strategy:** Sales Hub customization, custom apps, and who maintains what.
4. **Sales versus custom build** (when relevant): the comparison above with this customer's facts and the calculator result.
5. **Rejected options** and why.
6. **Checks** with results.
7. **Assumptions and open items.**

Offer `licensing-estimate` for the numbers and `architecture-decision-record` for the license and build decisions.
