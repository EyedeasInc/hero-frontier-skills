---
name: copilot-and-agents
description: "Decide which Microsoft AI for sales fits: Copilot in Dynamics 365 Sales, the Sales agent in Microsoft 365 Copilot (CRM only or with Microsoft Graph), the Sales Qualification Agent (research only or research and engage), the Sales Opportunity Agent, Sales Research Agent and Recommended Actions Agent, AI-powered data enrichment, the Dynamics 365 Sales MCP server, and custom Copilot Studio or declarative agents. Covers licensing and Copilot Credits, prerequisites (server-side sync, data policies, modern UI, notifications), consent and human review, governance, deprecated agents, and migration from Copilot in Dynamics 365 Sales to the Sales agent. WHEN: Copilot in Dynamics 365 Sales, Sales agent, Microsoft 365 Copilot for sales, Sales Qualification Agent, autonomous lead qualification, Sales Opportunity Agent, Sales MCP server, build a custom sales agent, Copilot Credits for sales agents, should sellers get Microsoft 365 Copilot, AI for sellers, agent rollout plan."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot and agents for Dynamics 365 Sales

Pick the smallest AI that solves a recorded problem, name who reviews its output, and price it before anyone turns it on. Microsoft's sales AI changes fast: check the Learn pages linked here and `../../references/deprecations-and-dates.md` on the day you design.

## The options

Sources: [agents in Dynamics 365 Sales](https://learn.microsoft.com/dynamics365/copilot/ai-get-started#dynamics-365-sales), [Copilot in Dynamics 365 Sales FAQ](https://learn.microsoft.com/dynamics365/sales/sales-copilot-faq), [Sales agent](https://learn.microsoft.com/microsoft-sales-copilot/use-sales-chat).

| Option | What it does | Who can use it | Watch for |
|---|---|---|---|
| **Copilot in Dynamics 365 Sales** | Side pane in Sales Hub: summaries of accounts, opportunities and leads, meeting preparation, account news (Bing), questions about sales data, email assist | Sales licenses per the Licensing Guide comparison | No chat history across sessions; full-screen view and some prompts are deprecated; custom topics need rebuilding for the Sales agent |
| **Sales agent in Microsoft 365 Copilot** | In Teams, Outlook, Word, Excel and Sales Hub: account and meeting summaries, email drafts grounded in CRM, meeting takeaways, CRM updates from the flow of work; also works with Salesforce | Microsoft 365 Copilot plus Sales access: CRM and Graph data. Sales Enterprise or Premium without Microsoft 365 Copilot: CRM data only | Microsoft says it will become the preferred way to get Copilot help in Sales. Saving emails and meetings needs server-side synchronization. Hidden if all Microsoft 365 Copilot agents are disabled for the tenant. |
| **Sales Qualification Agent** | Researches leads, checks fit against a target customer profile, drafts or sends outreach, engages and hands over qualified leads | Needs a Copilot Studio license and Copilot Credits | Two modes, research only or research and engage; only one mode per organization. Needs server-side synchronization to email, modern UI, in-app notifications and data policies that allow its connectors ([set up](https://learn.microsoft.com/dynamics365/sales/configure-sales-qualification-agent)). |
| **Sales Opportunity Agent** | Researches open opportunities, flags risks and promising deals | Copilot Credits | Powers record banners when on |
| **Sales Research Agent** | Natural language analysis of sales data for complex questions | Copilot Credits per Learn and the Licensing Guide | Check current availability on Learn |
| **Recommended Actions Agent**, **AI-powered Data Enrichment** | Prioritized seller actions; opportunity fields filled from email interactions | Per Learn | Check data quality rules with sales operations |
| **Dynamics 365 Sales MCP server** | Sales research, summaries, opportunity insights and Dataverse record operations as tools for your own agents ([MCP overview](https://learn.microsoft.com/dynamics365/sales/model-context-protocol-sales-overview)) | Agents you build | Each tool call consumes credits (mostly Text and generative AI tools basic; summaries and document answers as generative answers). Two SharePoint tools are deprecated from August 2026. |
| **Custom agents** | Copilot Studio (standard harness) or declarative agents that extend the Sales agent | Makers with Copilot Studio | Billed in Copilot Credits; build with `copilot-studio` or `mcs-assistant` |

Removed or retiring: the **Sales Close Agent** takes no new instances from September 30, 2026 and existing ones are removed October 30, 2026; Microsoft points to the Sales Development agent in Microsoft Agent 365. Do not propose the Sales Close Agent.

## Decide in this order

1. **The problem.** Data entry from email and meetings, slow lead follow-up, deal risk visibility, forecasting questions, research before calls. Write the requirement ID next to each AI choice.
2. **Where sellers work.** If they live in Outlook and Teams and hold Microsoft 365 Copilot, lead with the Sales agent. If they live in Sales Hub, Copilot in Dynamics 365 Sales plus agent banners. Plan the move to the Sales agent anyway; customizations do not all carry over (summary fields must be reconfigured, custom topics rebuilt as declarative agents, welcome cards are fixed).
3. **Autonomy.** For autonomous agents, start in research only mode with sellers sending every email, measure quality and credits, then decide on research and engage. Record who reviews agent output and who answers a customer complaint about an agent email.
4. **Licensing and credits.** Run `licensing-estimate`. Autonomous runs are billed even for Microsoft 365 Copilot users. Some Sales licenses include monthly credits that do not carry over; allocate them to the Sales environment so other agents cannot spend them. Link a pay-as-you-go plan as overflow for agents that must not stop. Treat credits per run as assumptions until a pilot measures them in the Power Platform admin center.
5. **Governance.** Data policies must allow Microsoft Dataverse, Microsoft Copilot Studio, Direct Line channels in Copilot Studio and the knowledge connectors the agent uses, grouped together; Copilot stops working when they are blocked. Copilot answers only from records the signed-in user can access, so the security model from `data-model-and-process` is also the AI boundary. Account news uses Bing and needs admin consent.
6. **Consent and compliance.** Agent outreach is email to real people: confirm the lawful basis per country, use the agent's built-in opt-out handling, align it with marketing consent (`integration-patterns`), and check customer-managed keys and Lockbox needs ([agent reference architecture](https://learn.microsoft.com/dynamics365/guidance/reference-architectures/sales-qualification-agent)).

## Field notes

- Each sales agent provisions several Copilot Studio agents in the environment (research, competitor, readiness, outreach, engage and others) ([provisioned agents](https://learn.microsoft.com/dynamics365/sales/ai-agents-apps)). Do not edit or delete them as part of cleanup, and include them in your inventory and data policy reviews.
- If Copilot stops responding after setup, Learn's first two checks are a failed first publish of the **Copilot in Dynamics 365 Sales** agent in Copilot Studio (republish it) and data policies blocking Dataverse or Direct Line channels.
- The **Copilot in Dynamics 365 Sales** app registration exists in every Sales environment and cannot be removed; leave it in place.
- Credit consumption for agents doing knowledge work is hard to predict, and the industry is still working out who pays for autonomous agents (a point Jukka Niiranen makes, credited in `../../references/community-credits.md`). Put a monthly credit owner and a review date in the decision log.

## Output

1. **AI map:** problem, chosen option, users, mode, reviewer, requirement ID, Learn source.
2. **Licensing and credits:** from `licensing-estimate`, with assumptions labelled.
3. **Prerequisites checklist:** server-side synchronization, modern UI, notifications, data policies, credit allocation, Microsoft 365 Copilot agent settings.
4. **Rollout plan:** pilot group, research only first, measures (time to first touch, qualified lead rate, credits per lead), go or no-go date.
5. **Risks and open items:** consent, accuracy, budget, deprecations.
6. **Build handoff:** configuration checklist for Microsoft's agents; `copilot-studio` or `mcs-assistant` for custom agents; the Sales MCP server for tools.
