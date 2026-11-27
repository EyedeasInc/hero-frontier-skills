---
name: solution-fit
description: "Decide which Microsoft product shape fits a customer service requirement: Dynamics 365 Customer Service Professional, Enterprise or Premium; Dynamics 365 Contact Center with Customer Service or with another CRM such as Salesforce or ServiceNow; Copilot Studio self service only; or a custom Power Apps build on Dataverse. Checks each requirement against restricted tables, edition differences, channel needs, regions and deprecations, and writes a fit matrix with the reasons. WHEN: Customer Service or Contact Center, Professional or Enterprise, do we need Contact Center, keep Salesforce and add Microsoft voice, Customer Service versus Power Apps, build our own case app, which Dynamics 365 license for a helpdesk, is Customer Service overkill, which edition do we need."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Solution fit: which product shape

Read the assessment file (`<customer>-cs-assessment.md`) first, especially A2, A3, B1 to B5 and C1 to C3. If it does not exist, run `assessment-interview` or ask for the inputs below. Facts and sources are in `../../references/product-facts.md`; check Microsoft Learn for anything newer than its date.

## The shapes

| Shape | When it fits | What it rules out |
|---|---|---|
| **Customer Service Professional** | Case management with SLAs for a team that does not need entitlements, knowledge authoring in Dynamics 365, routing rule sets, Copilot in Customer Service or Teams integration | Every requirement in that list; check each one, because Professional is not a cheaper Enterprise |
| **Customer Service Enterprise** | Full case management: entitlements, knowledge authoring, routing, Copilot in Customer Service, Teams integration, Copilot Service workspace | Live channels on their own; add Contact Center for chat, voice and digital messaging |
| **Customer Service Premium** | Organizations that want case management and contact center capabilities under one license. It is listed on both the Customer Service and the Contact Center pricing pages, includes base Copilot Credit capacity, and Microsoft's [reference architecture](https://learn.microsoft.com/dynamics365/guidance/reference-architectures/contact-center-dynamics-365-customer-service-premium) for the broadest contact center scenario uses it | Treat it as a commercial choice. Confirm in the Licensing Guide which channel rights it includes and how much credit capacity, before comparing it with Enterprise plus Contact Center |
| **Contact Center with Customer Service** | Live channels (chat, voice, SMS, social, Microsoft Teams, custom messaging) with unified routing and AI, cases in Dataverse | Nothing; the most complete shape, and the most licenses to count |
| **Contact Center with another CRM** | The CRM stays (for example Salesforce or ServiceNow) and channels, routing and AI move to Microsoft. Representatives use the embedded conversation widget in the CRM; connectors bring contact and account data into Dataverse | Dynamics 365 case, SLA, entitlement and knowledge features in the CRM; Copilot features that need Dataverse cases may be limited, so check the Copilot feature table for the deployment |
| **Copilot Studio self service only** | Deflection on a website or messaging, with handoff to whatever contact center exists | Representative work in Dynamics 365 |
| **Custom Power Apps build** | Simple request tracking on custom tables, employee self service, or a process that is not customer service | Acting as a service representative on the Case table, SLAs on the SLA table, entitlements, knowledge articles and routing rule sets, all restricted to Customer Service licenses |

## Steps

1. **List the requirements** from the assessment as rows. Typical rows: who works cases created by others; SLAs; entitlements; knowledge authoring and approval; customer facing knowledge; routing of cases and emails; live chat; voice; SMS or social; internal helpdesk on Microsoft Teams; Copilot for representatives; autonomous agents; self service agent; portal; integration with an existing CRM or contact center; regions.
2. **Mark each shape against each row** as Meets, Meets with an add-on, Does not meet, or Unknown. Cite the source for every Does not meet. Use these checks:
   - **Restricted tables.** Case and SLA writes need Customer Service Professional or Enterprise; Entitlement, Knowledge article and Routing rule set writes need Enterprise. Power Apps, Power Automate, Power Pages or Copilot Studio users can create cases and manage their own, and read others, but cannot resolve, route, assign or update cases others created ([restricted tables](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-restricted-entities)). A custom build that needs those operations either licenses Customer Service anyway or rebuilds the feature on custom tables.
   - **Professional exclusions.** Teams integration and Copilot in Customer Service are not in Professional per the [pricing page](https://www.microsoft.com/dynamics-365/products/customer-service/pricing).
   - **Representative app.** Unified routing assigns work only to representatives in Copilot Service workspace. Customer Service Hub is not available to new Enterprise organizations. Unified Service Desk is deprecated.
   - **Channels.** Contact Center Digital covers digital channels, Contact Center Voice covers voice, Contact Center covers both. Voice needs Azure Communication Services (priced separately) and a decision on numbers.
   - **Regions.** Copilot features are generally available in North America and in preview elsewhere; outside the listed geographies, data movement across regions must be allowed. Check voice channel availability for the environment's region.
   - **Deprecations.** Remove anything in the deprecation table of `product-facts.md` from every shape.
3. **Price the surviving shapes** with `licensing-estimate`. Include a custom build comparison when someone proposes it, so the build and run cost of what Customer Service provides becomes visible.
4. **Recommend one shape per seat group**, not one for the whole organization. Mixed estates are normal: Enterprise plus Contact Center for front line representatives, Professional or Enterprise for back office, Team Members or Power Apps for people who raise their own cases.
5. **Record it.** Write the fit matrix into the assessment under a "Solution fit" heading, add the decision to the log with its owner (or an open item if the customer has not decided), and offer `architecture-decision-record` for the platform decision.

## Customer Service versus a custom Power Apps build

The question usually arrives as "Customer Service is expensive; can we build a case app in Power Apps?" Answer it with the customer's own requirements, not a general opinion:

- If people only raise and track their own requests, or the process is not customer service (facilities, HR requests on custom tables), a custom build on custom tables is often right. Say so.
- If representatives must work, route, resolve or merge cases raised by others, track SLAs, apply entitlements, or author knowledge, those are restricted operations. The custom build then means custom tables plus building and supporting SLA timers, pause logic, entitlement decrement, routing, knowledge lifecycle and Copilot grounding yourself. Put that build and run effort next to the license difference.
- Never suggest using the Case table with only Power Apps licenses for representative work, and never suggest routing many users through one licensed account. That is multiplexing and does not reduce licensing.
- Tim Leung's post on restricted tables (credited in `community-credits.md`) makes the same point from experience; the rules here come from Microsoft's current page, which changes over time.

## Contact Center with another CRM

When the CRM stays, check and record:

- Which CRM, and whether Learn documents the embedded experience and a connector for it (Salesforce and ServiceNow are documented).
- That data syncs from the CRM into Dataverse through the connector, and the volume and API limits Learn recommends for it.
- That supervisors, routing and AI live in Microsoft while case history stays in the CRM, and who owns reporting across both.
- That the Contact Center workspace for embedding in another CRM is in preview; do not plan production on a preview feature.

## Output

1. One paragraph: the recommended shape per seat group and the one or two requirements that decided it.
2. The fit matrix.
3. Requirements that are still Unknown, as open items with owners.
4. What the customer gives up with the recommendation, in business terms.
5. Sources: Learn URLs and pricing pages with the date checked.
