---
name: knowledge-and-grounding
description: "Design what an agent may read and how answers stay accurate and permission trimmed: Work IQ (MCP tools, A2A, REST, workloads, write operations, usage billing), SharePoint and OneDrive (connector versus uploaded files, sync, labels), Dataverse and Business Applications in Work IQ, Copilot connectors (synced versus federated), public and scoped web, Azure AI Search, tenant graph grounding, user authentication, oversharing checks, content quality and ownership. Produces a grounding map per agent. WHEN: knowledge sources for an agent, ground an agent on SharePoint, Work IQ, Work IQ MCP, Copilot connectors, federated connector, Dataverse knowledge, permission trimming, oversharing before Copilot, why does the agent give wrong answers, stale answers, tenant graph grounding, data readiness for Copilot."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Knowledge and grounding

An agent is only as good as what it reads. Most "the agent is wrong" reports trace back to content that is stale, contradictory, overshared or out of scope, not to the model. This skill decides each source with its owner, freshness, permission model and cost, and checks the content is fit before the agent goes live.

Read `../../references/platform-facts.md` (limits) and `../../references/licensing-facts.md` (who pays for grounding).

## Step 1: Review the data (AB-100 asks for this, and so should you)

For each candidate source, record: **accuracy** (who verifies it), **relevance** (in scope for this agent), **timeliness** (last reviewed, required freshness), **cleanliness** (duplicates, contradictions, old versions), **availability** (reachable by the agent and the users). A source without an owner who will keep it accurate is not ready.

## Step 2: Choose the mechanism per source

| Source | Mechanism | Permission model | Notes |
|---|---|---|---|
| Microsoft 365 work context (mail, calendar, files, people, chat, sites) | **Work IQ**: in Microsoft experiences for licensed users; Work IQ MCP tools in Copilot Studio (Microsoft Copilot harness) and pro-code agents; A2A and REST for apps | User scoped; every request runs as the user, plus a policy engine and admin controls in the Microsoft 365 admin center | Usage billed in Copilot Credits for custom agents; write operations are on by default in Copilot Studio, narrow workloads to what the agent needs |
| Microsoft 365 knowledge in a declarative agent (SharePoint, OneDrive, email, people, Teams messages and meetings) | Agent knowledge capabilities | User's own permissions | Email, people, Teams need Microsoft 365 Copilot licenses |
| SharePoint in Copilot Studio, real time | SharePoint knowledge source (connector) | User needs at least Read; supports sensitivity labels and filters | 25 site URLs per agent with generative orchestration |
| SharePoint or OneDrive files, deep semantic search | **Upload files** > SharePoint or OneDrive (copied into Dataverse) | Checked against SharePoint at query time | Syncs every four to six hours; consumes Dataverse file capacity; confidential, highly confidential or password protected files are not indexed; needs Dataverse search; not ALM aware (re-index after import) |
| Uploaded documents | File upload | Everyone who can use the agent | Use only for content every user may see |
| Structured business records | Dataverse knowledge, or Business Applications in Work IQ (some workloads preview) | Dataverse security roles | Basic User access and table read permissions apply |
| External systems (ServiceNow, Salesforce, Confluence, Jira, others) | **Copilot connector, synced** (indexed into Microsoft Graph) or **federated** (real time through MCP); or Copilot Studio real-time connectors | Connector-defined ACLs (synced) or the source system (federated) | Synced connectors also participate in Work IQ when the user has enabled them; not every connector is available through Work IQ |
| Public web | Web search, scoped web search, public websites, Bing Custom Search | Public | Scope to named sites |
| Your own search index | Azure AI Search | Index-defined | Pro-code ownership; hand to a developer team |

Prefer real-time and permission-trimmed mechanisms for anything sensitive. Never use file upload for content that only some users may see.

## Step 3: Permission and oversharing check

Agents respect permissions; they do not fix them. Before go-live:

1. List every site, library and connector the agent reads, with who has access today.
2. Flag broad access groups on sensitive content. Microsoft's Copilot deployment guidance points to SharePoint Advanced Management and Microsoft Purview for oversharing remediation; Microsoft 365 Copilot licenses include SharePoint Advanced Management.
3. Decide whether the agent uses **Authenticate with Microsoft** (required for tenant graph grounding and user-level access).
4. Record any regulated or labelled content and hand the review to an AI governance architect.

## Step 4: Grounding cost

- Tenant graph grounding: 10 credits per message unless the user holds Microsoft 365 Copilot and acts as themselves.
- Generative answers: 2 credits.
- Copilot Chat users need usage-based billing for SharePoint, connectors, embedded files and Dataverse grounding in declarative agents.
- Work IQ API: no published per-call rate; ask for a Copilot Credit Estimator figure and label it as an estimate.

Pass these drivers to `copilot-credits-estimate`.

## Step 5: Keep it accurate

- Each source has an owner and a review date in the grounding map.
- Admins can restrict knowledge source types per environment in the Power Platform admin center (**Knowledge sources for agents**); align test and production so an agent that passed testing is not blocked in production.
- Track unanswered and low-rated questions; feed them back to content owners.

## Output: grounding map

| Agent | Source | Mechanism | Scope | Permission model | Freshness | Owner | Review date | Cost driver | Risk |
|---|---|---|---|---|---|---|---|---|---|

Add open items for every source without an owner or with unresolved oversharing.

## Rules

- Verify Work IQ workload and tool status on Learn; some are preview.
- Never recommend copying sensitive content into a less protected store to make grounding easier.
- Security, compliance, labels and DLP decisions belong to an AI governance architect; record the requirement and hand it off.
