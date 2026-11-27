# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Purpose and sponsor

| Ask | Probe | Decides |
|---|---|---|
| What should the site let people do that they cannot do today? | How will you measure it, and what is the number today? | Success measures (E3) |
| Who sponsors the site and who signs off the design? | Who can say no late, for example legal, brand or security? | Decision owners |
| Is there a date driven by a contract, a campaign or a retiring system? | What happens if it slips by a month? | Constraints (E1) |

## A2. Visitors and personas

| Ask | Probe | Decides |
|---|---|---|
| Who visits: the public, customers, partners, suppliers, citizens, employees? | Which of them must sign in, and which only browse? | Authenticated versus anonymous capacity; page access |
| How many people in each group visit in a month? | Monthly visitors who actually come, per site, not everyone who could. Seasonal peaks? | Licensing (C3, `pp-licensing`) |
| Do internal staff use the site? | Do they already hold Power Apps or Dynamics 365 licenses? | Whether those visits need Power Pages capacity |
| What can each persona do that another cannot? | Is that per record (their own cases) or per organization (their company's orders)? | Web roles and table permission scopes (D1) |

## A3. Identity

| Ask | Probe | Decides |
|---|---|---|
| How should people sign in: Microsoft Entra ID, Microsoft Entra External ID, a social provider, another OpenID Connect or SAML provider, local accounts? | Who owns that identity provider and its app registrations? | Identity build (`setup-auth` for SPA, site settings for classic) |
| Can anyone register, or only invited people? | Who approves a new account, and how fast? | Registration and invitation design |
| Does a signed-in visitor map to a Dataverse contact? | Do contacts exist already, or are they created at sign-up? | Data model and contact matching |

## B1. Data exposure

| Ask | Probe | Decides |
|---|---|---|
| Which records must visitors read, create or change? | List the tables, and for each persona the rows: all, their own, their account's, child records. | Table permissions and scopes |
| Is any of it personal, financial, health or otherwise sensitive? | Which columns must never leave Dataverse, even through the Web API? | Column permissions, Web API field lists |
| Where does that data live today? | Dataverse already, or another system that must sync or be called live? | Integration (B3), virtual tables, flows |
| What volume of records and files? | Attachments per record, file sizes, retention? | Storage, file upload design |

## B2. Features

| Ask | Probe | Decides |
|---|---|---|
| Which interactions are forms, which are wizards, which are lists or grids? | Do any need branching, saving progress or conditional steps? | Basic forms, multistep forms, lists versus custom UI |
| Do you need search, maps, calendars or file upload? | Search over which tables, for which personas? | Out-of-the-box components versus custom code |
| One language or several? Right-to-left languages? | Who translates content, and how often does it change? | Localization approach and site type |
| How much does search engine visibility matter? | Which pages must rank, and are they public? | Rendering approach (server-rendered pages favor SEO) |
| Any payments, e-signatures or document generation? | Which provider, and who owns the contract? | Integration and security review |

## B3. Integration

| Ask | Probe | Decides |
|---|---|---|
| What happens after a visitor submits something? | Who is notified, which system is updated, how fast? | Cloud flows, plug-ins, server logic |
| Does the site call external APIs? | With which secrets, and who rotates them? | Server logic, environment variables, Azure Key Vault |
| Does any logic have to run on the server, not in the browser? | Would exposing it in JavaScript leak a rule, a price or a key? | Server logic versus Web API from the page |

## B4. Experience and editing

| Ask | Probe | Decides |
|---|---|---|
| After go-live, who changes pages and text? | Business makers in the design studio, or developers through code and CLI? | Site type (classic supports the design studio; SPA is code only) |
| How much custom design and interaction do you need? | Is there a design system or component library the site must use? | Liquid and web templates versus a React, Angular, Vue or Astro SPA |
| What accessibility standard applies? | Who tests it, and when? | Acceptance criteria |

## C1. Existing site, data model and template

| Ask | Probe | Decides |
|---|---|---|
| Is there an existing Power Pages site or portal? | Which template, which data model (standard `adx_` or enhanced `mspp_`), which Bootstrap version? | Migration work (`pp-datamodel-migrate`, `pp-bootstrap-migrate`) |
| Was it customized with Liquid, JavaScript or plug-ins? | Are those customizations documented and in source control? | Migration risk |
| Is a Dynamics 365 portal template involved? | Which one? Some templates stay on the standard data model. | Data model choice |

## C2. Environments, regions and ALM

| Ask | Probe | Decides |
|---|---|---|
| Which environments will host the site (development, test, production)? | Is each a production or a sandbox environment, and in which region? | Licensing allocation per environment, ALM |
| How will changes move between environments? | Solutions and pipelines, `pac pages upload`, or Git? | ALM plan (Microsoft `/plan-alm`, `pp-download`, `pp-upload`) |
| Who can deploy to production? | Is there a change board or release window? | Pipeline approvals |

## C3. Volumes

| Ask | Probe | Decides |
|---|---|---|
| How many distinct people sign in to each site per month, in each environment? | Who counted, and from which report? | Authenticated capacity |
| How many anonymous visitors per site per month? | From web analytics or a guess? Mark guesses as assumptions. | Anonymous capacity |
| Is usage steady or seasonal? | Peak month and normal month? | Packs versus pay-as-you-go |

## D1. Security

| Ask | Probe | Decides |
|---|---|---|
| Which pages must be hidden from which personas? | Is the whole site sign-in only, or only some areas? | Page access rules |
| What must a signed-in visitor never see about other visitors? | Has anyone tried to break it, for example by changing an ID in a URL? | Table permission scopes, security review |
| Is there a policy for security headers, CSP or a web application firewall? | Who owns the policy, and is the site production? | `pp-headers`, `pp-firewall`, Microsoft `/manage-headers`, `/manage-firewall` |
| Any compliance regime (GDPR, accessibility law, sector rules)? | Who signs off compliance? | Constraints and review gates |

## D2. Team and support

| Ask | Probe | Decides |
|---|---|---|
| Who builds the site: makers, pro developers, a partner? | Do they know Liquid, or React and TypeScript? | Site type and build tooling |
| Who supports it after go-live? | Same people, or a service desk team? | Maintainability, documentation |
| Who reviews security before release? | Internal security team or external test? | Release gates |

## E. Delivery

| Ask | Probe | Decides |
|---|---|---|
| What is fixed: date, budget or scope? | Which one gives way first? | Phasing |
| What worries you most about this site? | Has a similar project failed before, and why? | Risks (E2) |
| How will you know the site succeeded three months after launch? | Which number, from which report? | Success measures (E3) |
