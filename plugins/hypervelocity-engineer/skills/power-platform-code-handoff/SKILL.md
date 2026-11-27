---
name: power-platform-code-handoff
description: "Apply AI-assisted delivery with GitHub Copilot and HVE Core to Power Platform code: Power Apps code apps (Power Apps CLI, pa app push), PCF code components (pac pcf push), Dataverse plug-ins (pac plugin init, PluginBase, Plug-in Registration tool), generative pages and Dataverse schema, with Microsoft's code-apps-preview, pcf, model-apps, canvas-apps and dataverse plugins doing the build. Turns an architect's build brief into agent ready issues and an RPI plan, keeps credentials out of agent sessions, and routes deployment through solutions and pipelines. WHEN: build handoff in code, code app with Copilot, PCF with Copilot, Dataverse plug-in with Copilot, coding agent for Power Platform, pac CLI with Copilot, Dataverse MCP in Copilot, power-platform-architect handoff to developers, pro code Power Platform team using Copilot."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Power Platform code handoff

This is the delivery partner for an architect's build handoff when the build is in code. Architecture, licensing, environments and ALM decisions come from the architect (for example `power-platform-architect`, or any other Hero architect in this marketplace, and its `build-handoff` briefs). Microsoft's plugins build. This skill wires the two together through the workflow in this plugin: readiness, repo context, RPI with gates, cloud agent guardrails and quality gates.

Ground every product statement in Microsoft Learn (Microsoft Learn MCP server when available). Several of these tools are in preview; check status on Learn before you promise anything to a customer.

## 1. Start from the brief, not from a prompt

For each component brief: read the goal, requirement ID, target environment placeholder (`<devEnvUrl>`), solution and publisher prefix, scope, constraints and acceptance checks. If any is missing, stop and send it back to the architect as an open item. Do not decide licensing, environment topology or security model here.

Turn each brief into:

- An RPI task (`research-plan-implement`) with the brief and ADRs linked as evidence, so `/rpi-research` does not re-decide accepted architecture.
- One or more agent ready issues (`coding-agent-workflows`) for well bounded pieces, with acceptance checks copied from the brief.

## 2. Which Microsoft plugin builds what

| Component | Microsoft plugin and entry | Key facts to respect |
|---|---|---|
| Power Apps code app (React, Vite or another framework) | `code-apps-preview` (`/code-apps-preview:create-app`, add connector, add Dataverse, deploy) | Built and published with the Power Apps CLI (`pa`); `pa app push` places the app in a solution, `--solution-id` takes a GUID (or `PA_CLI_SOLUTION_ID` in CI). An admin turns on **Enable code apps** per environment. End users need Power Apps Premium, pay-as-you-go, an App Pass, auto-claim or a qualifying Dynamics license. Code apps do not support Power Platform Git integration, so source control is your Git repository and deployment goes through solutions and pipelines. The SAS IP binding setting does not apply; restrict by location with Conditional Access. |
| PCF code component | `pcf` (`/pcf`) | Microsoft's skill runs manifest and host lint, source checks, lint, unit tests and a production build, then deploys with `pac pcf push` and verifies registration. `pac pcf push` is for development environments; production gets the control through a managed solution. |
| Dataverse plug-in (C#) | No Microsoft agent skill authors plug-ins today. Use Microsoft Learn: `pac plugin init` (generates `PluginBase`), `pac plugin push`, `pac tool prt` for the Plug-in Registration tool | Plug-in classes are stateless; pick one `PluginBase` variant (CLI or Visual Studio tools) and stick to it; use `--skip-signing` for plug-in packages with dependent assemblies. Record the missing official skill as a known gap rather than improvising unsupported registration steps. |
| Dataverse tables, columns, solutions, roles | `dataverse` (`dv-connect`, `dv-metadata`, `dv-solution`, `dv-security`) | Preview. Interactive auth signs in as the user and cannot exceed their permissions; the agent confirms the target environment and asks before stateful actions. |
| Generative pages, model-driven apps | `model-apps` (`/genpage`, `/model-apps:app-builder`) | Needs an authenticated PAC CLI profile; connector and Custom API support for pages is preview |
| Canvas apps | `canvas-apps` | The app must exist in Power Apps Studio with coauthoring on before the coding agent connects |

Install from the Microsoft marketplaces, alongside HVE Core:

```text
/plugin marketplace add microsoft/power-platform-skills
/plugin install code-apps-preview@power-platform-skills
/plugin install pcf@power-platform-skills
/plugin marketplace add github/awesome-copilot
/plugin install dataverse@awesome-copilot
```

The Dataverse plugin's Learn page lists the install command for each client (for example `dataverse@claude-plugins-official` in Claude Code); use the one for yours.

## 3. Repository context for Power Platform

Keep the whole solution in one monorepo: solution source, plug-ins, PCF controls, the code app, configuration data and pipelines. Tomas Prokop's code-first and AI-assisted full stack workshops make the point that a single repository lets the agent see every layer it changes, and lets specifications written for people double as context for the agent (credited in `../../references/community-credits.md`).

Put validation and security-sensitive business rules on the server (plug-ins or custom APIs), not only in the code app or a canvas formula. Client checks improve the experience but can be bypassed; server logic runs inside the Dataverse transaction. Prokop stresses this in his full stack sessions, and it is the boundary to review hardest when an agent writes both sides.

Add path instructions (see `repo-context`, and `../repo-context/assets/path-instructions.example.md` for plug-ins):

- `src/Plugins/**`: stateless plug-ins, tracing, no environment constants, unit tests without a live org.
- `src/Controls/**` (PCF): follow the template the `pcf` skill pins; no direct Web API calls where the framework provides one.
- `src/CodeApp/**`: data access only through the generated services and connection references; no hard coded environment IDs.
- `solutions/**`: unpacked solution source is reviewed by a code owner; never hand edit generated XML without a reason in the pull request.
- Playwright UI tests: Microsoft Learn documents custom instructions for Power Platform Playwright tests (scope canvas locators to the app iframe, longer waits for Dataverse backed galleries, use grid and form helpers for model-driven apps).

## 4. Credentials and environments

- **No Power Platform credentials in agent sessions.** Copilot cloud agent works in GitHub's sandbox; do not give it a service principal secret to deploy. It writes code and opens pull requests; deployment happens in CI with a service principal held in GitHub environment secrets behind **Approve and run workflows** and environment protection rules.
- Local agent sessions (VS Code, Copilot CLI) use the developer's own interactive PAC CLI and Dataverse auth against a development environment only.
- The Dataverse MCP server needs tenant admin consent and the client (for example **Microsoft GitHub Copilot**) allowed per environment. Allow it in development environments; decide production separately and record it.
- Placeholders only in code and docs: `<envUrl>`, `https://contoso.crm.dynamics.com`.

## 5. ALM path

Development environment (agent and developers) to Git (pull request with `quality-gates`) to build (pack the solution, run plug-in and PCF tests) to test and production through Pipelines in Power Platform or GitHub Actions with managed solutions.

Patterns from the public agentic Power Platform development lab that NETWORG publishes ([TALXIS/lab](https://github.com/TALXIS/lab), with Tomas Prokop as its main contributor) that fit this path:

- Branch protection from day one, so every change, including the agent's, reaches `main` through a pull request with a build check.
- Development and test environments that the repository can recreate, so the agent works against a disposable environment rather than a shared one.
- GitHub Actions deployments that sign in with OpenID Connect federated credentials instead of a stored client secret. Microsoft documents the setup in [OIDC/FIC authentication with GitHub Actions for Power Platform](https://learn.microsoft.com/power-platform/alm/tutorials/github-actions-oidc-fic).
- Configuration data moved with the solution, and plug-in unit tests (with an in-memory Dataverse fake) plus behavior-level UI tests as separate pipeline stages.

Optional community tooling: NETWORG's open source TALXIS DevKit CLI ([TALXIS/tools-cli](https://github.com/TALXIS/tools-cli), MIT), led by Prokop, scaffolds Dataverse components locally so an agent does not round-trip every change through a live environment, and runs Package Deployer and the Configuration Migration Tool on Linux and macOS. Its README says it is still in development and not ready for production, so treat it as an option to evaluate, not a default; Microsoft's `pac` CLI and plugins remain the baseline. Managed environments licensing rules apply to every user of a managed environment; that is the architect's call, already in the brief.

## 6. Hand back

When a component is built, update the architect's file with what was built, deviations from the brief, and links to the pull requests and RPI review records. A deviation that changes a decision needs an ADR (HVE Core's `ADR Creator` or the architect's ADR skill).

## Output

Per component: the Microsoft plugin and command to run, the RPI task and agent ready issues, path instructions to add, the credential and environment plan, and the ALM path, with open items for anything the brief left undecided.
