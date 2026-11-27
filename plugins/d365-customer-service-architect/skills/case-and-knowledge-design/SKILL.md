---
name: case-and-knowledge-design
description: "Design case management, service terms and knowledge in Dynamics 365 Customer Service: case types and lifecycle, parent and child cases, automatic record creation from email and other channels, SLA KPIs, SLAs and SLA items (applicability, success, pause, warning and failure, business hours, Power Automate actions), entitlements and entitlement templates (cases or hours, channels, products, contacts), knowledge article lifecycle, templates, approval, search and portal publishing, and what the Customer Knowledge Management Agent changes. Flags deprecated patterns (standard SLAs, contracts, KbArticle). WHEN: design cases, SLA design, first response and resolve by KPIs, pause SLA when waiting on customer, entitlements for support contracts, number of cases or hours, knowledge base design, knowledge approval process, publish articles to the portal, case to knowledge, migrate contracts, migrate standard SLAs."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Case, service terms and knowledge design

Read the assessment (B3, B4, D1) and the solution fit first. Entitlements and knowledge authoring need Customer Service Enterprise; Case and SLA writes need Professional or Enterprise ([restricted tables](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-restricted-entities)). If the chosen license cannot do what you are about to design, stop and go back to `solution-fit`.

## Cases

1. **Case types.** List contact reasons and group them by process difference, not by product name. A new case type is justified when the stages, required data, SLA or team differ.
2. **Lifecycle.** For each type, write the stages and who acts at each one. Use a business process flow only where stages genuinely gate the work.
3. **Relationships.** Decide when to use child cases (one customer issue with several work streams), merge (duplicates), and handoff to Field Service work orders if Field Service is in scope.
4. **Creation.** Decide how cases are created per channel: by representatives, from email and other activities by automatic record creation rules (configured in Copilot Service admin center and run through Power Automate), from conversations, from the support portal, by a Copilot Studio agent, or by the Case Management Agent. Define duplicate detection and how a case links to the customer and the conversation.
5. **Customization.** Add columns to the Case table in a solution with your publisher prefix (hand to the `dataverse` plugin). Use **PrimaryContactId** for the case contact; **ResponsibleContactId** is deprecated for new work.
6. **Who touches cases.** List every role and integration that creates or updates cases. Anyone who updates or resolves cases created by others needs a Customer Service license.

## SLAs

Use enhanced SLAs configured in Copilot Service admin center (**Service terms**). Standard SLAs are deprecated, and SLAs created in the old web client are read-only in Unified Interface.

1. **Write the promise first.** For each commitment, one sentence: what, for whom, how fast, measured in which hours, warning when. Mo Faheem recommends this discipline before any configuration (credited in `community-credits.md`).
2. **SLA KPIs.** One per measured point (for example First Response By, Resolve By), each with a lookup column on the target table pointing to the SLA KPI Instance, and **Applicable From** set to the right start (for example Created On for first response). Failure, warning and applicable from columns must be date and time, not date only.
3. **SLA items.** For each SLA, items with:
   - **Applicable When**: who the promise applies to. Avoid columns that change often; if the condition stops being true, the KPI instance is canceled, not failed. An empty condition applies to every record, so leave it empty only on purpose.
   - **Success Conditions**: preferably not on the same column as Applicable When.
   - **Allow Pause and Resume** and pause conditions: decide before saving, because the setting cannot be changed after the item is first saved. Pausing then resuming cancels the instance and creates a new one.
   - **Warn and Fail Duration**, and **Business Hours** from a customer service schedule (without one, all hours count).
   - Microsoft recommends no more than 15 items per SLA for performance.
4. **Actions.** Nearing noncompliance, succeeded and noncompliant actions run in a predefined Power Automate flow; add actions in the flow but do not edit or delete the predefined steps. Keep notifications for situations a person must act on; use the timer control on the form for everyday awareness.
5. **Priority changes.** If priority is part of Applicable When, decide who can change it, since a change can cancel a running KPI and quietly drop a commitment.
6. **Apply SLAs** by entitlement, by a default SLA, or by rules, and document which wins.

## Entitlements

Contracts, contract lines and contract templates are not supported; use entitlements.

- **Allocation Type**: number of cases or number of hours. **Decrease Remaining On**: case creation or case resolution (hours can only decrease on resolution, from activity durations).
- **Entitlement channels** split terms by channel (for example phone 80 hours, email 20 hours). **Products** and **Contacts** narrow who and what the entitlement covers; with none, it covers all products and all contacts of the customer.
- **Restrict based on entitlement terms**: blocks case creation when terms run out. Decide what representatives do then (sell more, escalate, override).
- **Entitlement templates** for standard offers; attach the SLA to the template.
- Plan how entitlements are created: by representatives, from the ERP or contract system through an integration, or from templates.

## Knowledge

1. **Sources.** Decide which knowledge lives in Dynamics 365 knowledge articles (KnowledgeArticle; the old KbArticle tables are not supported) and which stays in other sources such as SharePoint that Copilot and agents can also use. One trusted source per topic.
2. **Lifecycle.** Draft, review, approve, publish, expire, with versions and translations. Name who authors and who approves; authors need Customer Service Enterprise to create and update articles.
3. **Templates** for common article types so articles stay consistent.
4. **Search.** Dataverse search must be on, and the Quick Find view for knowledge articles needs the columns Learn lists. Turn on the knowledge pane in experience profiles for Copilot Service workspace.
5. **Customers.** Publish to the support site (Power Pages customer self-service template; see `build-handoff`). Decide internal versus external articles and languages.
6. **Verbatim answers.** Where exact wording matters (compliance statements, safety instructions, policies, approved scripts), mark the article with the `doNotSummarize` keyword or mark single sections as verbatim, and turn on **Deterministic response** for the Customer Support agent in Copilot Service admin center ([verbatim responses](https://learn.microsoft.com/dynamics365/contact-center/administer/knowledge-verbatim)). Verbatim applies to **Ask a question** on Dynamics 365 knowledge articles only, not to Copilot Studio knowledge. Dian Taylor's guidance (credited in `../../references/community-credits.md`): be selective, keep summaries for how-to and FAQ content, and remember that verbatim repeats a wrong article word for word, so the approval lifecycle matters more, not less.
7. **AI.** Copilot answers and self service agents are only as good as the articles. The Customer Knowledge Management Agent drafts and updates articles from closed cases and uses Copilot Credits; keep human approval on anything customers will see. AI-suggested keywords and descriptions are deprecated; use Copilot form fill assistance instead.

## Output

1. Case type table: type, stages, required data, SLA, team, creation channels.
2. SLA table: promise sentence, KPI, applicable when, success, pause, warning, failure, business hours, actions.
3. Entitlement design: allocation, decrease on, channels, products, contacts, restriction, templates, source system.
4. Knowledge design: sources, lifecycle and roles, templates, publishing, languages, AI use.
5. Migration notes for any deprecated pattern found (standard SLAs, contracts, KbArticle).
6. Open items with owners, and ADRs for SLA and entitlement policy if contested.
7. Sources: the Learn URLs used, with the date checked.
