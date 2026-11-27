---
name: build-handoff
description: "Turn an agreed Microsoft Foundry architecture into build briefs for Microsoft's azure-skills plugins: which skill and sub-skill builds each part (microsoft-foundry for projects, private networking, RBAC, model deployments, quota, prompt, hosted and voice agents, routines, evaluation, tracing and CI/CD; foundry-iq-skills for knowledge bases; azure-ai for Content Understanding and other Foundry Tools; azure-aigateway; entra-agent-id; azure-observability; azure-cost), the build order, what each brief contains, and the install commands. Does not build anything itself. WHEN: hand off to build, which Microsoft skill builds this, start building the Foundry design, build plan, implementation order, create build briefs, what do I run next, install azure-skills."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Hand build work to Microsoft's azure-skills plugins

This plugin decides; Microsoft's plugins build. The map of decisions to official skills, with install commands, is in `../../references/official-plugin-map.md`; tested versions are in `../../upstream.json`.

## Before handing off

Stop and say what is missing if any answer is no:

1. Load-bearing decisions are Accepted, with ADRs (platform, runtime, residency and deployment type, network isolation, knowledge architecture, autonomy, governance owner).
2. Model and deployment table exists with quota checked (`model-selection`).
3. Infrastructure design names the setup type, network mode, identities and roles (`foundry-infrastructure`).
4. Evaluation plan defines the release gate (`evaluation-plan`) and guardrails are designed (`responsible-ai-controls`).
5. The cost estimate is accepted, or its quote-needed lines are recorded as open items (`cost-estimate`).

## Build order

1. **Foundation**: resource and project (`microsoft-foundry`: `project/create` or `private-network`), then roles (`rbac`). Network isolation is set at creation; get it right first.
2. **Models**: deployments, types and capacity (`models/deploy-model`, `quota`).
3. **Knowledge**: Foundry IQ knowledge sources and knowledge bases (`foundry-iq-skills`); Content Understanding analyzers (`azure-ai`).
4. **Tools**: project connections, toolbox, MCP servers, Logic Apps or Functions, identity for tools (`microsoft-foundry`; `entra-agent-id` for custom agent identity flows).
5. **Agents**: prompt, Copilot harness, voice or hosted agents (`create`, `create managed harness`, `create voice`, `create (quick start)`), then `deploy` and `invoke`; routines for scheduled runs (`routine`).
6. **Safety**: guardrails assigned to deployments and agents.
7. **Observability**: Application Insights connection and tracing (`trace`, `azure-observability`).
8. **Evaluation and red teaming**: datasets and evaluation suites (`observe`, `eval-datasets`), red teaming runs.
9. **CI/CD**: pipeline with evaluation gate (`cicd`; `azd pipeline config`).
10. **Gateway** if designed: API Management AI gateway (`azure-aigateway`).

## What each build brief contains

One brief per component, in the architecture file or `build/<component>.md`:

- **Goal** with the requirement ID it serves.
- **Official skill and sub-skill to run**, and the install command if missing.
- **Target**: subscription, resource group, Foundry resource and project placeholders (`<subscriptionId>`, `rg-contoso-ai-dev`, `contoso-foundry-dev`), region.
- **Scope**: deployments, agent definitions (instructions, model, tools), knowledge sources, connections, exactly as decided.
- **Identity and access**: which identity runs it, roles and scopes.
- **Network**: inbound and egress mode, private endpoints and DNS zones.
- **Guardrail and approvals**: which guardrail, which tools require approval.
- **Acceptance checks**: for example "agent answers the 30 gold questions with Task Completion at or above the agreed threshold", "public endpoint refuses calls from outside the virtual network", "the delete tool always pauses for approval".
- **Out of scope**.

## Rules

- Do not reimplement what an official skill does. If no official skill covers a need, say so and record an open item.
- Respect each skill's workflow: the `microsoft-foundry` skill runs a dependency check first and reads its own sub-skill documents before acting.
- After each component is built, record what was built and any deviation; raise a superseding ADR if a deviation changes a decision.
- Low-code agents go to `copilot-agents-architect`; Fabric data goes to `fabric-powerbi-architect`; AI governance policy goes to `ai-governance-architect`.
- When the build is in code (hosted agents, the app around the agent, Functions, infrastructure as code), point the team to `hypervelocity-engineer` for the delivery workflow (repository context, Research, Plan, Implement, Review with human gates, quality gates, cloud agent guardrails) alongside the azure-skills that build each part.
