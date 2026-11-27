# Platform facts: Microsoft 365 Copilot extensibility and Copilot Studio

Checked against Microsoft Learn on 2026-11-27. Preview features change fast: re-check status on Learn (use the Microsoft Learn MCP server when available) before you commit a design to one, and never design production work on a preview without an ADR that accepts the risk.

## The ladder: use, extend, build

| Rung | What it is | Who builds | Runs where |
|---|---|---|---|
| 1. Microsoft 365 Copilot as is | Copilot Chat, Copilot in the apps, built-in Researcher and Analyst | Nobody | Microsoft 365 |
| 2. Prebuilt agents | Microsoft and partner agents deployed from the Microsoft 365 admin center (**Agents** > **All agents**) to the Agent Store | Admin | Microsoft 365 |
| 3. Agent Builder | Guided, no-code declarative agents inside Microsoft 365 Copilot; shared or submitted to the org catalog; cannot author external actions; can be copied to Copilot Studio (a snapshot, not a sync) | Business user | Microsoft 365 |
| 4. Declarative agent (pro-code) | Instructions, knowledge, capabilities and API or MCP actions on Copilot's orchestrator and models; Work IQ Dev Tools is Microsoft's recommended pro-code route, Agents Toolkit for existing projects | Developer | Microsoft 365 apps (Teams, Word, Excel, Outlook, PowerPoint) |
| 5. Copilot connectors | Synced (ingest into Microsoft Graph) or federated (real-time through MCP); extend what Copilot and agents can ground on | Admin or developer | Microsoft Graph |
| 6. Copilot Studio agent | Low-code agent on a harness (standard, Microsoft Copilot, Customer Conversation); tools, connectors, flows, triggers, external channels, ALM | Maker | Microsoft 365, Teams, websites, telephony, other channels |
| 7. Custom engine agent | Your own models, orchestration and hosting (Microsoft Foundry, Microsoft 365 Agents SDK); surfaced in Copilot and Teams | Pro developer | Your hosting |

Two cautions from Learn: an API plugin is an action inside a declarative agent, not a standalone package or a Microsoft 365 Copilot API; and Power Platform connectors in Copilot Studio are a different model from Copilot connectors and plugin connectors.

## Declarative or custom engine (Learn's criteria)

Choose a **declarative agent** when the work lives in Microsoft 365 apps, Copilot's model and orchestrator are enough, and you want faster, low-code delivery that inherits Microsoft 365 security, compliance and Responsible AI. Choose a **custom engine agent** when you need custom orchestration and business rules, your own or domain models, group scenarios in a Teams channel or meeting, an existing assistant outside Copilot, reach outside Microsoft 365, or proactive messaging ([compare agents](https://learn.microsoft.com/plugins/agents-overview)).

## Agent Builder or Copilot Studio (Learn's decision guide)

1. External channel such as a public website: evaluate Copilot Studio.
2. External-service actions, workflow logic or dev, test and production environments: evaluate Copilot Studio.
3. Instructions plus supported Microsoft 365 knowledge and capabilities are enough: start with Agent Builder.

Audience size alone does not decide it ([Agent Builder or Copilot Studio](https://learn.microsoft.com/plugins/copilot-studio-experience)).

## Copilot Studio harnesses

| | Standard harness | Microsoft Copilot harness | Customer Conversation harness |
|---|---|---|---|
| Best for | Rule-based agents, structured conversations, agent flows, high-traffic responsive chat | Long-running, reasoning-heavy, multistep processes across tools and files | Customer-facing voice and chat with escalation to people |
| How it runs | Topics with generative or classic orchestration | Reasoning loop (thought, action, observe, decide), skills, memory, files, sandbox | Primary agent with specialized sub-agents |
| Billing | Copilot Studio licensing (credits per feature, Microsoft 365 Copilot inclusion applies) | Usage-based credits from first build, no Microsoft 365 Copilot inclusion | Usage-based credits |
| Reuse | Component collections (topics, knowledge, actions, entities) | Skills, workflows, MCP servers, connected agents | Sub-agents |

Microsoft's guidance: migration to the Microsoft Copilot harness is a business case, not a default upgrade; upgrading creates a new agent; a heavier harness can overwork a simple problem and raise cost and latency ([choose a harness](https://learn.microsoft.com/microsoft-copilot-studio/guidance/choose-harness)).

## Orchestration on the standard harness

- **Generative orchestration** is the default for new agents. It picks topics, tools, knowledge and other agents by their names and descriptions, chains them, asks for missing inputs and writes the reply. Documented limits include five messages per topic or action chain and 128 topics or actions per orchestration ([language understanding guidance](https://learn.microsoft.com/microsoft-copilot-studio/guidance/language-understanding)).
- **Classic orchestration** matches trigger phrases, then falls back to knowledge search, then to the **Fallback** system topic. Options: built-in NLU, NLU+ (needs Dynamics 365 Contact Center licensing), or Azure CLU.
- Mixing generative orchestration with topics that contain generative answers nodes can produce duplicate replies. Use the **A plan completes** trigger and response formatting settings to control the final message.
- Admins can turn generative orchestration off for an environment; agents created from a prebuilt agent inherit its orchestration mode.

## Status notes (as checked)

| Capability | Status |
|---|---|
| Work IQ in Copilot Studio | GA on the Microsoft Copilot harness, added by default, write operations on by default; **Business apps (preview)** workload is preview |
| Work IQ MCP `retrieve` tool | Preview |
| A2A connected agents | GA on the standard harness |
| Connected Foundry, Fabric data and Agents SDK agents | Preview |
| Event triggers and shared autonomous agents on the Microsoft Copilot harness | Preview |
| MCP and A2A publishing channels | Preview |
| Agent's own account (Entra ID, mailbox) and Entra Agent IDs | Preview |
| Computer use | Several models GA (5 credits per step); hosted browser and Cloud PC pool are preview; hosted browser not for production |
| Computer use standalone tools | Preview |
| Copilot Studio CLI | Preview; no service principal deployment from CI/CD yet |
| Channel display name suffix | Preview |
| Agent Builder custom skills | Preview |

## Limits that shape designs

- 500 knowledge sources per agent; 1,000 topics per agent in Dataverse environments; 200 trigger phrases per topic; 100 skills per agent; 5 MB connector payload (450 KB in GCC) ([quotas](https://learn.microsoft.com/microsoft-copilot-studio/requirements-quotas)).
- 25 SharePoint site URLs per agent with generative orchestration.
- Uploaded SharePoint and OneDrive files sync every four to six hours; documents labelled confidential or highly confidential, or password protected, are not indexed.
- File upload knowledge needs Dataverse search turned on and consumes Dataverse file capacity.
- Unstructured data sources need user-level authentication; single credential sign-in is not supported.
- An agent can use only five different source types at a time for unstructured data.
