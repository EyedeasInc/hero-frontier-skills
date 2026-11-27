---
name: build-handoff
description: "Turn an agreed Copilot or agent design into build briefs for Microsoft's official plugins: copilot-studio (skills-for-copilot-studio) for standard harness agents, mcs-assistant or the Copilot Studio MCP server for Microsoft Copilot harness agents, Work IQ Dev Tools or microsoft-365-agents-toolkit for pro-code declarative agents and plugins, workiq for Work IQ context, agent365 for agents with their own identity and observability, and the business owner for Agent Builder. Sets the build order, what each brief must contain, install commands, and the hand offs to other plugins (ai-governance-architect, foundry-agents-architect, power-platform-architect, and hypervelocity-engineer for the delivery workflow when the build is in code). Does not build anything itself. WHEN: hand off to build, which Microsoft plugin builds this agent, start building the agent, build plan for Copilot Studio, create build briefs, what do I run next, install the Copilot Studio plugins."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand build work to Microsoft's official plugins

This plugin decides; Microsoft's plugins build. The map of decisions to plugins and skills, with install commands, is in `../../references/official-plugin-map.md`. Tested versions are in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no:

1. The rung and, for Copilot Studio, the harness are Accepted (`extend-or-build`, ADR).
2. The agent design card or design document is complete (`declarative-agent-design` or `copilot-studio-agent-design`).
3. Every knowledge source has an owner and passed the permission check (`knowledge-and-grounding`).
4. The credit estimate is accepted by the budget owner, or the gap is recorded (`copilot-credits-estimate`).
5. Environments, solution and publisher prefix exist or are decided (`agent-alm`; platform questions to `power-platform-architect`).
6. Connectors and knowledge source types are allowed in the target environment's policies.
7. Governance and security review is booked with `ai-governance-architect` for anything autonomous, external, or touching sensitive data.

## Build order

1. **Grounding foundations:** content clean-up, permission fixes, Copilot connectors, Work IQ enablement, Dataverse tables if needed.
2. **Tools:** custom connectors, MCP servers, API definitions, agent flows or workflows.
3. **The agent:** topics, instructions, knowledge, tools, triggers, child and connected agents.
4. **Evaluation set** loaded and passing in development.
5. **Pipeline and post-deployment checklist** (`agent-alm`).
6. **Channels, sharing and approval** (Agent Store, org catalog, Teams, website).
7. **Adoption steps** from `adoption-plan`.

## Which plugin for which design

| Design | Run | Notes |
|---|---|---|
| Standard harness agent | `copilot-studio`: author, manage, test and advisor sub-agents; `/new-topic`, `/add-knowledge`, `/add-action`, `/add-other-agents`, `/edit-triggers`, `/validate`, `/create-eval-set`, `/run-eval` | Works on cloned agent YAML; pushes to a development environment |
| Microsoft Copilot harness agent or migration | `mcs-assistant`: `/create-agent`, `/add-knowledge`, `/add-skill`, `/push-agent`, `/publish-agent`; or `@microsoft/copilot-studio-mcp` | Credits are consumed while building and testing |
| Pro-code declarative agent, API or MCP plugin | Work IQ Dev Tools; `microsoft-365-agents-toolkit` `/declarative-agent-developer` and `/m365-agent-evaluator` for Toolkit projects | Sideloading must be allowed in the developer tenant |
| Work IQ context in a coding agent | `workiq` `/workiq` | Usage billed |
| Agent with Entra agent identity, observability, Purview DLP | `agent365` `/make-a365-agent`, `/add-workiq-tools`, `/instrument-observability`, `/purview-dlp-integration` | Pair with the governance review |
| Agent Builder agent | The business owner in Microsoft 365 Copilot | Give them the design card; admin approves org catalog submission |
| Custom engine agent with own models | `foundry-agents-architect` | Hand over the design card, ADR and credit estimate |
| Environments, data policies, Dataverse, Power Automate | `power-platform-architect` | |
| Any part built in code (pro-code declarative agent or API plugin project, MCP server, custom connector code, Azure code) | Microsoft's plugin above for the build, with `hypervelocity-engineer` for the delivery workflow (repository context, Research, Plan, Implement, Review with human gates, quality gates) | Hand over the brief; it turns it into agent ready issues |

## What each brief contains

One brief per agent or component, as `build/<agent>.md`:

- **Goal** in one sentence, with the use case and requirement IDs.
- **Plugin and skill to run**, with install commands if missing.
- **Target:** environment placeholder (`<devEnvUrl>`), solution, publisher prefix, harness.
- **Scope:** instructions, topics, knowledge sources with scope, tools with descriptions and credentials, triggers, connected agents, channels, authentication, model.
- **Constraints:** licensing fit per user group, credit budget and monthly limit, data policies, preview features accepted by ADR.
- **Acceptance checks:** the evaluation set and its pass criteria, permission tests with two users, failure behavior of each external system.
- **Out of scope.**

## Rules

- Do not reimplement what an official plugin does. If no official plugin covers a need, record an open item.
- Respect each plugin's workflow (for example, the Copilot Studio plugins work on cloned agent files and push to the cloud draft; publishing is a separate step).
- After each build, record deviations from the brief in the design file and raise an ADR if a decision changed.
