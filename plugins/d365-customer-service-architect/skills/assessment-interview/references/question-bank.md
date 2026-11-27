# Question bank

Pick three to five questions per section. Each row gives the question, the probe behind it, and what the answer decides. Load only the section you are working on.

## A1. Outcome and sponsor

| Ask | Probe | Decides |
|---|---|---|
| What outcome would make this worth doing, in one sentence? | Which number moves (first contact resolution, handle time, SLA attainment, cost per contact, satisfaction), and what is it today? | Success measures (E3) |
| Who sponsors this and who signs off the design? | Who owns the contact center budget, and who owns IT? | Decision owners |
| What forces the timing? | Contract end of the current contact center platform or CRM, a carrier contract, an audit, a peak season? | Constraints, phasing |

## A2. Service model and personas

| Ask | Probe | Decides |
|---|---|---|
| Who do you serve: consumers, business customers, employees, partners? | Do customers sign in, and with which identity? | Portal and authentication, internal helpdesk versus external service |
| Which roles handle work: front line representatives, specialists, back office, supervisors, knowledge authors? | How many of each, headcount or per shift? Who only reads cases? | Seat groups and licenses |
| Does anyone outside the service team need to raise or follow cases? | Employees reporting their own issues, sales reps viewing cases? | Team Members or Power Apps users for own cases; read-only access |
| Which languages and time zones do you support? | Is it follow the sun or one region? | Queues, operating hours, Copilot language support |

## A3. Current process, tools and pain

| Ask | Probe | Decides |
|---|---|---|
| Which CRM and which contact center platform run service today? | Which one will stay? Is the CRM contract ending? | Customer Service, Contact Center with another CRM, or both |
| Who is your telephony carrier, and how are numbers held? | Do you need to keep numbers? Any Teams Phone or direct routing already? | Azure Communication Services numbers versus direct routing |
| How many contacts per month, by channel? | Peak versus average? Share that are repeat contacts? | Capacity, routing, self service value, cost |
| Walk me through a typical case from first contact to closure. | Where does it wait, and for whom? Which steps exist only because of the old tool? | Case model, automation |

## B1. Channels and contact strategy

| Ask | Probe | Decides |
|---|---|---|
| Which channels at go-live and which later: email, web form, live chat, voice, SMS, WhatsApp, Facebook, Microsoft Teams, custom messaging? | Is each channel a customer demand or an internal wish? | Contact Center Digital, Voice or full; channel provisioning |
| Should representatives handle several chats at once? | How many, and does voice block other work? | Capacity profiles |
| Do you need outbound calling or proactive engagement? | Callbacks, reminders, collections? | Voice design, Copilot Credits |
| Is any current channel on the deprecated list (for example Apple Messages for Business)? | What replaces it for customers? | Channel roadmap |

## B2. Routing and workforce

| Ask | Probe | Decides |
|---|---|---|
| How is work assigned today: people pick from a queue, or it is pushed to them? | Who cherry-picks, and does that matter? | Push versus pick, assignment method |
| Which skills or attributes decide who gets a contact: product, language, tier, customer segment? | How many skills really change routing outcomes? | Skill-based routing, classification rules |
| What happens when nobody is available or the queue overflows? | Operating hours, callbacks, voicemail, overflow to another queue? | Overflow and operating hours |
| Which work besides conversations needs routing: cases, emails, custom records? | Is basic routing for cases enough? | Basic versus unified routing |

## B3. Case model, SLAs and entitlements

| Ask | Probe | Decides |
|---|---|---|
| What types of cases do you handle, and how do they differ in process? | Which differences need different forms, stages or SLAs? | Case types, business process flows |
| What do you promise customers, in time? | First response, resolution, by priority and by contract? Business hours or 24x7? | SLA KPIs and items, schedules |
| Do customers buy support contracts with a number of cases or hours? | Per product, per contact, per channel? Should case creation stop when terms run out? | Entitlements |
| When does a case pause: waiting on the customer, a supplier, a field visit? | Who sets that status? | SLA pause settings |
| Do cases need parent and child cases, merging, or field visits? | Is Field Service in scope? | Case relationships, handoff to Field Service |

## B4. Knowledge

| Ask | Probe | Decides |
|---|---|---|
| Where does service knowledge live today: SharePoint, wiki, PDFs, heads? | Who keeps it current, and how stale is it? | Knowledge source strategy |
| Who writes and approves articles? | Is there a review cycle, legal or product sign-off? | Knowledge authoring roles (Enterprise), approval process |
| Which articles should customers see? | Public, signed-in customers only, internal only? Which languages? | Portal knowledge, translation |
| Should Copilot and self service agents answer from the same knowledge? | Which sources are trusted enough to answer customers directly? | Copilot and agent knowledge sources |

## B5. Self service and AI

| Ask | Probe | Decides |
|---|---|---|
| Which contacts could a customer resolve alone? | Top contact reasons, with volumes. What does a good handoff look like? | Self service scope and deflection target |
| Do you want an agent on the website, in messaging, on the phone, or none yet? | What must it never do without a person? | Copilot Studio agent, Customer Assist Agent, IVR |
| Which Copilot features should representatives use? | Summaries, drafted emails, ask a question? Any works council or legal approval needed? | Copilot settings, experience profiles |
| Are autonomous Customer Service agents (case creation, resolution, knowledge, quality evaluation) in scope? | Who approves what they do? | Copilot Credits, governance |

## C1. Licenses and estate held

| Ask | Probe | Decides |
|---|---|---|
| Which Dynamics 365, Power Platform and Microsoft 365 licenses do you hold, and until when? | Any Customer Service, Contact Center, Microsoft 365 Copilot or Teams Phone licenses? | New cost versus existing |
| Do you have prepaid Copilot Credits or a pay-as-you-go plan linked to Azure? | Who owns the Azure subscription? | Billing setup |
| Who is your licensing partner or Microsoft account team? | Can they quote Enterprise, Contact Center attach and capacity packs? | Owner of quote-needed prices |

## C2. Environments, regions and data residency

| Ask | Probe | Decides |
|---|---|---|
| Where must customer data be stored and processed? | Any rule against data movement across regions for AI? | Environment region, Copilot opt-in |
| How many environments: development, test, production? | Who promotes changes? | ALM (hand to `power-platform-architect`) |
| In which countries do you need phone numbers? | Can Azure Communication Services provide numbers there, or do you need direct routing? | Voice design |

## C3. Volumes for cost

| Ask | Probe | Decides |
|---|---|---|
| How many people in each seat group, named users? | Count named people, not shifts or concurrent seats; send shift work questions to the licensing partner. | Seat lines |
| Conversations per month by channel, and expected self service share? | Average turns per conversation? | Copilot Credits |
| How many customers sign in to the portal per month, and how many anonymous visitors? | One site or several? | Power Pages lines |

## D1. Security and compliance

| Ask | Probe | Decides |
|---|---|---|
| Do calls or chats contain payment card data, health data or other regulated data? | Must recording or transcription pause? | Voice and recording design |
| How long must recordings, transcripts and cases be kept? | Who can delete them? | Retention |
| Do teams need to be separated (brands, countries, business lines)? | Can a representative in one see another's cases? | Business units, teams, queues |

## D2. Integration

| Ask | Probe | Decides |
|---|---|---|
| Which systems hold orders, assets, billing or warranties that representatives need? | Read in place or copy into Dataverse? | Integration pattern |
| Does a contact center or IVR outside Microsoft stay in place? | Does it need to pass context on transfer? | Channel Integration Framework, SIP context transfer |
| How do customers sign in to the website today? | Which identity provider? | Portal authentication, authenticated chat |

## D3. Reporting, ALM and support

| Ask | Probe | Decides |
|---|---|---|
| Which reports do supervisors use daily and weekly? | Real time or historical? Power BI already in use? | Analytics, Fabric handoff |
| Who builds, and who supports after go-live? | Who owns routing rules, SLAs and knowledge week to week? | Support model, admin roles |
| How are changes released? | Release cadence, test environment? | ALM (hand to `power-platform-architect`) |
