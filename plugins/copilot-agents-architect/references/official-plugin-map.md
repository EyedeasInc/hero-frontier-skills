# Handing build work to Microsoft's official plugins

This plugin decides what to build, on which rung and harness, and what it costs. Microsoft's plugins build it. Versions are in `upstream.json` with the date they were tested.

Install the marketplaces once, then the plugins you need:

```text
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin marketplace add microsoft/copilot-studio-plugin
/plugin marketplace add microsoft/work-iq
/plugin marketplace add microsoft/agent365-skills
```

| Decision this plugin made | Official plugin or tool | Start with |
|---|---|---|
| Standard harness Copilot Studio agent (topics, tools, knowledge, child agents, triggers) | `copilot-studio` (skills-for-copilot-studio) | Its author, manage, test and advisor sub-agents; skills such as `/new-topic`, `/add-knowledge`, `/add-action`, `/add-other-agents`, `/edit-triggers`, `/validate`, `/create-eval-set`, `/run-eval` |
| Microsoft Copilot harness agent, or migrating a standard agent to it | `mcs-assistant` (copilot-studio-plugin) or the Copilot Studio MCP server | `/create-agent`, `/add-knowledge`, `/add-skill`, `/push-agent`, `/publish-agent`; `@microsoft/copilot-studio-mcp` for agents, workflows and consumption |
| Pro-code declarative agent, API or MCP plugin, Teams app | Work IQ Dev Tools first; `microsoft-365-agents-toolkit` for Toolkit projects | `/declarative-agent-developer`, `/m365-agent-evaluator`, `/install-atk` |
| Work IQ context for a coding agent or a pro-code agent | `workiq` | `/workiq` |
| Agent with its own Entra identity, observability, Purview DLP | `agent365` | `/make-a365-agent`, `/add-workiq-tools`, `/instrument-observability`, `/purview-dlp-integration` |
| Agent Builder agent | No plugin: built in Microsoft 365 Copilot by the business owner | Hand the agent design card to the owner |
| Copilot connector (synced or federated) | Microsoft 365 admin center or pro-code connector project | Follow Learn's connector guidance; record owner and permissions |
| Environments, data policies, Dataverse capacity, Power Apps or Power Automate | `power-platform-architect` (this marketplace) | `environment-strategy`, `governance-dlp`, `estimate-licensing` |
| Pro-code agent with your own models and hosting | `foundry-agents-architect`, with Microsoft's `azure` plugin and the Foundry MCP server | Hand over the agent design card and the ADR |
| Governance, security, Responsible AI review depth | `ai-governance-architect` | Hand over the design, data map and risk list |
| Delivery workflow for any part built in code | `hypervelocity-engineer` (this marketplace), alongside the Microsoft plugin that builds it | Hand over the build brief |

## How to hand off

1. Finish the decision first. Record it in the decision log or an ADR with the requirement it serves.
2. Write a build brief (see the `build-handoff` skill): rung and harness, instructions, knowledge, tools, triggers, channels, identity and authentication, environment and solution, acceptance checks and evaluation set.
3. Name the official skill and tell the user to run it with that brief. Give install commands if the plugin is missing.
4. Do not reimplement what the official plugin does. If it cannot do something the design needs, record an open item instead of improvising an unsupported workaround.
