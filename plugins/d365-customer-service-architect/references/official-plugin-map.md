# Handing build work to Microsoft's official plugins

This plugin decides what to build and why. Microsoft's official plugins build it, and much of Customer Service itself is configured in Copilot Service admin center rather than built. Versions below are the ones listed in `upstream.json`; check that file for the date they were tested.

Install the Microsoft marketplaces once, then the plugins you need:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin marketplace add microsoft/copilot-studio-plugin
/plugin install dataverse@power-platform-skills
/plugin install model-apps@power-platform-skills
/plugin install power-automate@power-platform-skills
/plugin install power-pages@power-platform-skills
```

The Dataverse plugin is listed in the `power-platform-skills` marketplace and lives in `microsoft/Dataverse-skills`.

## What builds what

| Decision this plugin made | Where it gets built | Start with |
|---|---|---|
| Solution, publisher, custom columns on Case, Account, Contact, Knowledge Article; custom tables; security roles | `dataverse` | `/dv-connect`, then `/dv-solution`, `/dv-metadata`, `/dv-security` |
| Custom model-driven app or generative page beside Copilot Service workspace (for example a back office or supervisor page) | `model-apps` | `/app-builder` for a whole app, `/genpage` for a page in an existing app |
| Custom Power Apps build when Customer Service is not the fit (custom tables, not the restricted Case table) | `dataverse` then `model-apps` (and `canvas-apps` if needed) | As above |
| SLA action flows, case creation and update flows, integration flows | `power-automate` | `/setup`, then `/build-flow`; `/debug-flow` when a run fails |
| Customer support site: case submission, case status, knowledge base, sign-in | `power-pages` | `/create-site`, `/setup-datamodel`, `/setup-auth`, `/security-review`, `/deploy-site` |
| Record-level work on an existing non-SPA support site, Power Pages licensing estimate | `power-pages-architect` (this marketplace) | `pp-licensing`, then the matching `pp-*` skill |
| Self service agent on the standard harness (topics, knowledge, actions, Escalate and transfer to a representative) | `copilot-studio` (skills-for-copilot-studio) | its author, manage, test and advisor sub-agents |
| Employee facing agent on the Microsoft Copilot harness | `mcs-assistant` | `/create-agent` |
| Environment strategy, ALM, data policies, Power Platform licensing outside Customer Service | `power-platform-architect` (this marketplace) | `/environment-strategy`, `/alm-strategy`, `/governance-dlp`, `/estimate-licensing` |
| Delivery workflow when a component is built in code (Dataverse plug-ins, PCF, code apps, SPA support site, Azure Functions) | `hypervelocity-engineer` (this marketplace), alongside the Microsoft tool that builds it | `power-platform-code-handoff` |
| Copilot Studio or Microsoft 365 Copilot agent design beyond the prebuilt agents, Copilot Credits, agent ALM | `copilot-agents-architect` (this marketplace) | `extend-or-build`, `copilot-studio-agent-design` |
| Pro-code agents on Microsoft Foundry over this product's data | `foundry-agents-architect` (this marketplace) | `assessment-interview`, `agent-design` |
| Agent governance, agent identity, Purview data security, responsible AI review | `ai-governance-architect` (this marketplace) | `governance-assessment`, `responsible-ai-review` |
| Reading cases and knowledge in an existing environment during discovery, or giving a Copilot Studio agent case tools | Dynamics 365 CX MCP Server - Service | Configure it through Agent 365 Tooling Gateway as Learn describes; admin consent comes first |

## Configured in the product, not by a plugin

No official plugin configures these today. The build brief lists the exact settings and a person applies them in Copilot Service admin center (or the Azure portal for telephony), then records what was done:

- Channel provisioning (chat, voice, SMS, social, Microsoft Teams, custom messaging) and the chat widget.
- Workstreams, queues, classification and assignment rules, skills, capacity profiles, operating hours, overflow.
- Experience profiles, Copilot features, productivity pane, session templates.
- SLA KPIs, SLAs and SLA items, customer service schedules and holidays, entitlements and entitlement templates.
- Knowledge management settings, knowledge article templates, approval and publishing.
- Customer Service agents (Case Management Agent, Customer Intent Agent, Customer Knowledge Management Agent, Quality Evaluation Agent).
- Azure Communication Services resource, phone numbers, direct routing and the Session Border Controller.
- Handoff from a Copilot Studio agent: connect the agent to Dynamics 365 Contact Center on the agent's **Channels** tab, then route it with a workstream.

Configuration that must move between environments goes through solutions and the configuration migration steps Learn documents for unified routing; plan it with `alm-strategy` in `power-platform-architect`.

## How to hand off

1. Finish the decision first. Record it in the decision log or an ADR (`architecture-decision-record`) with the requirement it serves.
2. Write a short build brief per component (see `build-handoff`).
3. Name the official skill and tell the user to run it with that brief, or name the admin center page for configuration work.
4. Do not reimplement what an official plugin does, and do not script configuration that Microsoft expects in the admin center unless Learn documents a supported API for it. If nothing covers a need, record an open item.
