---
name: routing-and-channels
description: "Design channels and unified routing for Dynamics 365 Customer Service and Contact Center: which channels at go-live (email and records, live chat, voice, SMS, social, Microsoft Teams, custom messaging), voice telephony on Azure Communication Services or your own carrier through Azure direct routing, workstreams, queues by type, classification and route-to-queue rules, skills, capacity profiles, assignment methods (highest capacity, advanced round robin, least active, no auto assignment, custom), operating hours, overflow and fallback queues, context variables, and handoff from Copilot Studio agents. Produces a routing design table and the configuration brief. WHEN: design unified routing, basic or unified routing, set up queues and workstreams, skill-based routing, capacity profiles, push or pick, overflow after hours, add live chat, voice channel design, bring our own carrier, keep our phone numbers, route emails and cases, SMS channel, Teams helpdesk channel."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Routing and channels

Read the assessment (B1, B2, C2, D1, D2) and the solution fit first. Facts and sources are in `../../references/product-facts.md`; Learn wins over anything here that has aged.

## Design principles

- **Start from the contact, not the configuration.** For each contact reason, write who should handle it, how fast, and what happens when nobody is free. Rules come after.
- **Few rules, precise targets.** More rules do not mean more control; they mean more cases routed by accident. Grow routing in steps: simple intake first, then classification and skills where they change outcomes. Kelly Simpson makes this case from implementation work (credited in `community-credits.md`).
- **Only Copilot Service workspace receives routed work.** Representatives must use it to be assigned work through unified routing. Unified routing is not supported in Unified Service Desk, which is deprecated.
- **Design the failure paths.** Every workstream needs a fallback queue; every live channel needs operating hours and overflow behavior. If no overflow is set, work waits in the queue.

## Steps

### 1. Channels

Build a channel table: channel, contact reasons, monthly volume, go-live or later, concurrency per representative, license (Contact Center Digital, Voice or full), provider prerequisites.

- **Records and email.** Cases and emails route as records. Basic routing handles cases only; route other record types, including email and custom tables, with unified routing. Unified routing is off by default when only Customer Service is installed; enabling it migrates existing queues.
- **Live chat.** Chat widget on the website or support portal; authenticated chat uses a JWT token (the old setContextProvider method is not supported). Pre-conversation questions and custom context feed context variables for routing.
- **Voice.** Built on Azure Communication Services. Decide numbers first:
  - New numbers from Azure Communication Services: one per tenant through the Azure portal, more by special order; check country availability.
  - Keep your carrier and numbers through Azure direct routing with a certified Session Border Controller, deployed in the same region as its DNS server. Direct routing does not support emergency calling in the voice channel, and SMS does not work on direct routing numbers.
  - Numbers bought through a resource linked to an environment cannot move to another environment, so connect production to its own Azure Communication Services resource and avoid reusing one resource across instances.
  - A non-Microsoft IVR can transfer calls with context through direct routing (SIP UUI header to context variables); recordings and transcripts from that IVR are not available to representatives.
  - Payment card capture over voice is not supported; representatives can pause recording and transcription.
  - Telephony is a quote line in `licensing-estimate`.
- **SMS and social.** Provider accounts are a prerequisite; check the current channel list in Learn and the deprecation table (Apple Messages for Business is deprecated; WeChat, SMS through Telesign, Telegram, Kik and Google's Business Messages were removed).
- **Microsoft Teams** as a channel for internal support (IT, HR, finance helpdesks).
- **Custom messaging** through Direct Line and Azure Bot Service (Azure charges apply), or a third-party contact center through Channel Integration Framework 2.0.

### 2. Workstreams and queues

- One workstream per channel type and routing pattern, not per team. A workstream sets work distribution: push or pick, allowed presences, capacity, skill matching, wrap-up blocking.
- Queues by type: **Messaging** (chat, SMS, social, Teams), **Records** (cases, emails), **Voice**. Transfers only go to a queue of the same type.
- Queue priority: a lower number is served first. Use it to put conversations ahead of cases or premium customers ahead of general questions.
- Prefer advanced queues with an assignment strategy over the default queues.
- Set a fallback queue on every workstream. Work goes there when classification errors, a route-to-queue rule errors, or no rule matches, even when overflow settings exist.

### 3. Classification and route-to-queue rules

- Classification adds information to the work item (skills, priority, segment, language), with rules or machine learning models such as intelligent skill finder, which depends on AI Builder availability in the region.
- Route-to-queue rules pick the queue from that information. Keep them short and ordered from most to least specific.
- Intent-driven routing maps customer intents captured by Customer Intent Agent to queues; it needs Copilot Credits (see `copilot-and-agents`).
- Do not use rollup or calculated columns in rule conditions; they are not supported.

### 4. Assignment

| Method | Use when |
|---|---|
| Highest capacity | Concurrency matters more than strict fairness; ties break by round robin |
| Advanced round robin | Fair distribution; order kept per queue |
| Least active | Voice and messaging queues where time since the last conversation matters; respects wrap-up blocking |
| No auto assignment | Representatives pick from the inbox or supervisors assign; someone must watch the queue |
| Custom | Only when the defaults cannot express the rule. Custom methods must define presence, capacity and skill rules themselves, and are the only way to respect representative operating hours (the `is_working` operator) |

Check the assignment scale limits in [service quotas](https://learn.microsoft.com/dynamics365/customer-service/implement/service-quotas) for backlog, arrival rate, queue and user counts before committing to a method.

### 5. Skills and capacity

- Only add a skill if it changes who gets the work. Exact match filters strictly; closest match orders by skill fit instead of capacity.
- Capacity profiles per channel and per experience level (for example new representatives take fewer concurrent chats). Check that one profile does not block another unintentionally.
- Set up in this order: queues, users as bookable resources, skills, capacity profiles, then roles.

### 6. Hours and overflow

- Operating hours per queue; a queue without them is treated as available around the clock.
- Overflow before queueing (average wait exceeds a limit, too many items, out of hours) and after queueing (customer waits too long): transfer to another queue or external number, callback, voicemail, or end with a message. Route-to-queue rules are a prerequisite for overflow before queueing.

### 7. Context and handoff

- Context variables (names up to 100 characters, values up to 4,000, case-sensitive) carry pre-conversation answers, authenticated identity and agent findings into routing and the representative's session. Do not rename or delete variables used in rules.
- Copilot Studio agents hand off with full history and variables after the agent is connected to Dynamics 365 Contact Center on its **Channels** tab and an escalation path is configured. Use the representative availability APIs to check queue availability before escalating. Link the conversation to a case by passing the record through context variables. Design details are in `copilot-and-agents`.

### 8. Outcomes, rich messages and diagnostics

- **Disposition codes** record the outcome of chat and voice conversations for reporting. Decide the code list, the maximum per conversation (up to 12) and whether a code is required to close the session, globally or per workstream ([configure disposition codes](https://learn.microsoft.com/dynamics365/contact-center/administer/configure-disposition-codes)). Dian Taylor's walkthrough (credited in `../../references/community-credits.md`) adds field gotchas: a required code blocks closing the session tab, not ending the conversation; workstream-specific codes are managed only inside the workstream; and if the section does not appear for representatives, check their privileges on the disposition code tables and the section on the conversation form. Plan the categories up front, because she found they are hard to remove later.
- **Rich messages** (cards, forms, suggested replies) must be published before representatives see them. Taylor notes that assigning a rich message to a workstream makes it exclusive to that workstream, so keep shared templates unassigned. Check channel support on Learn; some rich message types exist only for channels Microsoft has deprecated, such as Apple Messages for Business.
- **Workforce forecasts** in Contact Center need history: Taylor's guide to importing external data shows daily and intraday (15 minute) volume files are separate imports, and channel and queue identifiers must stay stable across imports.
- Routing diagnostics are being removed; use conversation diagnostics in Azure Application Insights, which needs a managed environment and an Azure Monitor subscription.
- Omnichannel agent and supervisor dashboards lose support on December 1, 2026; plan on the inbox and the Omnichannel real-time analytics report.

## Output

1. Channel table (step 1).
2. Routing design table: workstream, channel, queue, type, priority, assignment method, skills, capacity profile, operating hours, overflow, fallback queue.
3. Context variables list with source and use.
4. Open items (carrier decision, number countries, provider accounts, volumes) with owners.
5. Configuration brief for `build-handoff`, naming the Copilot Service admin center pages, and an ADR for the routing model and the telephony decision.
6. Sources: the Learn URLs used, with the date checked.
