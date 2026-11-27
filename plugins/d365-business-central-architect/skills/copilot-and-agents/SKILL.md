---
name: copilot-and-agents
description: "Plan Copilot and AI agents in Dynamics 365 Business Central online: which Copilot features are included with the license, the billable agents (Sales Order Agent, Payables Agent, Expense Agent preview) and their Copilot Credit cost per event, billing setup (prepaid Copilot Credit packs through a linked Power Platform environment, or pay-as-you-go through an Azure subscription), prerequisites such as shared mailboxes and the Configure All Agents permission, human review and permissions, what happens when credits run out, custom agents built with the agent designer and AL, and external agents through the Business Central MCP server and Copilot Studio. WHEN: Copilot in Business Central, is Copilot free, Sales Order Agent, Payables Agent, Expense Agent, agent cost, Copilot Credits for Business Central, set up agent billing, connect Copilot Studio to Business Central, MCP server Business Central, build our own agent, agent security, AI in Business Central."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot and agents in Business Central

Separate three things the customer will hear as one word "Copilot", because they cost and behave differently. Facts and rates are in `../../references/licensing-facts.md` and `../../references/platform-facts.md`; check Learn for anything newer, because this area changes every release.

| Kind | Examples | Cost |
|---|---|---|
| Copilot features in the client | Summaries, suggestions and other assistive features | Included with the Business Central license today. Microsoft notes fair use policies, quotas or pricing might be introduced later ([Copilot FAQ](https://learn.microsoft.com/dynamics365/business-central/copilot-overview)). |
| Business Central agents | Sales Order Agent, Payables Agent, Expense Agent (preview) | Copilot Credits per event, through prepaid packs or pay-as-you-go ([Manage consumption-based billing](https://learn.microsoft.com/dynamics365/business-central/dev-itpro/administration/tenant-admin-center-manage-consumption-billing)). |
| External and custom agents | Copilot Studio or other MCP hosts calling the Business Central MCP server; agents you design and code in AL | Billed by the host (for example Copilot Studio Copilot Credits); custom agent billing events for the AI development toolkit (preview) are still to be announced. |

## 1. Choose agents by process and volume

For each candidate process, record: monthly volume, what a wrong draft costs, who reviews, and whether the country and language are supported ([feature availability by country and language](https://learn.microsoft.com/dynamics365/business-central/copilot-agents-region-language-availability)).

- **Sales Order Agent** reads customer emails from a shared mailbox, identifies the customer by contact email, checks availability, drafts quotes and orders, and drafts replies for a reviewer to confirm. Typical cost per request from Microsoft's example: 2 (analyze) + 5 (availability) + 5 (quote or order) + 2 (reply), plus 5 per attachment with sales data. Clean contact email addresses first, or every request needs a person.
- **Payables Agent** processes PDF vendor invoices and credit notes from a mailbox into purchase document drafts for review: 50 Copilot Credits per invoice plus 5 per line. Trial mode processes the first 50 invoices free.
- **Expense Agent (preview)** processes receipts into expense reports: 25 per expense with a receipt and 15 per expense under an approval policy, from November 2026. Expense users who never sign in to Business Central need no Business Central license.

Estimate volumes with the calculator in `licensing-estimate` (the `agents` block), or with Microsoft's Agent usage estimator.

## 2. Set up billing before anyone turns an agent on

1. Choose prepaid capacity, pay-as-you-go, or both (prepaid is consumed first).
2. **Prepaid:** buy Copilot Credit packs (Microsoft 365 admin center, or the reseller in Partner Center). Without extra setup, Business Central environments draw from the default Power Platform environment. To ring-fence, allocate capacity to a Power Platform environment and link the Business Central environment to it in the Business Central admin center (internal admin only).
3. **Pay-as-you-go:** the reseller links an Azure subscription to the Power Platform environment; the internal admin links the Business Central environment to it. Budgets in Azure Cost Management cap spend.
4. Monitor in the Power Platform admin center, in each agent's **Cost** section, and through AI consumption telemetry in Application Insights.
5. Decide what happens when credits run out. Agents stop processing but stay scheduled, then work through the backlog when credits return. Deactivate agents you do not need and clear stale mailbox items before reactivating.

## 3. Prerequisites, permissions and review

- Configuring agents needs the **Configure All Agents** permission (ID 9665) or **Can Configure** on the agent's user access list.
- Mailbox agents need a Microsoft 365 user or shared mailbox; the person who activates needs **Read and manage (Full Access)** (and **Send as** for the Sales Order Agent). The agent runs as a background task in that user's context. Exchange permission propagation can take hours.
- In sandboxes, turn on **Allow HttpClient Requests** for the agent extension.
- Agents create drafts for people to review; keep posting with people unless the customer has explicitly decided otherwise and recorded it.
- Stefano Demiliani's security advice, which fits Microsoft's model: give each agent its own identity and owner, enforce least privilege in Business Central permission sets rather than in instructions, treat incoming documents as untrusted input that can carry prompt injection, show approvers the evidence next to the draft, and make sure you can stop the agent, trace what it did and restore before go-live (credited in `../../references/community-credits.md`).
- Copilot data stays within the user's permissions; check [data movement across geographies](https://learn.microsoft.com/dynamics365/business-central/ai-copilot-data-movement) for the environment's region and record the customer's consent decision.

## 4. External and custom agents

- **Business Central MCP server** (`https://mcp.businesscentral.dynamics.com`): admins with **MCP - Admin** create configurations on the **Model Context Protocol (MCP) Server Configurations** page. The default configuration is read-only discovery over API pages and queries the user may use. Writes need **Unblock Edit Tools** and per-object **Allow Create**, **Allow Modify**, **Allow Delete** or **Allow Actions**. Copilot Studio requires the environment and company headers and has a 70-tool limit, which dynamic tool mode works around. Hand the Copilot Studio side to Microsoft's `copilot-studio` plugin.
- **Custom agents in Business Central:** the in-client agent designer (preview) shapes and simulates instructions, permissions and review; Arend-Jan Kauffmann explains that it is not a deployment tool and that production agents are built as AL extensions from the exported definition (credited). Treat them as extensions under `extension-strategy`.

## Output format

1. **Agent plan:** process, agent, monthly volume, Copilot Credits per month, reviewer, country and language check.
2. **Billing setup:** model, linked Power Platform environment, capacity allocation, budget, owner.
3. **Controls:** permissions, mailboxes, review steps, stop and restore plan.
4. **External agents:** MCP configurations with allowed operations per API object.
5. **Open items and sources** with Learn URLs and the date checked.
