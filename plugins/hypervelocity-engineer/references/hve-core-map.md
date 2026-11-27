# HVE Core map: what to run, and what this plugin adds

HVE Core (Hypervelocity Engineering Core) is Microsoft's open source agentic SDLC framework for GitHub Copilot: agents, instructions and skills that carry engineering standards into the workflow while people keep the judgment. This plugin installs alongside it. When HVE Core has an agent or skill for the job, this plugin names it and sends the user there; it adds the readiness, policy, cost, gate and measurement judgment around it.

Checked against `microsoft/hve-core` version 3.2.2, commit `b4c08a58c480417709d73c47fcbb16a03a6d5e76`, on 2026-11-27. Docs: https://microsoft.github.io/hve-core/ (license MIT; a few OWASP derived skills are CC BY-SA 4.0 and say so in their frontmatter).

## Facts to state correctly

- **One plugin, one extension.** HVE Core now ships a single `hve-core` plugin and a single VS Code extension (`ise-hve-essentials.hve-core`). Thirteen earlier package identities (domain collections such as `hve-ado` and `hve-coding-standards`, and `hve-core-all`) are retired. If a team still has a retired identity installed, remove it before installing `hve-core`. Source folders such as `project-planning` and `security` are now only folders, not installable collections.
- **The plugin tracks `main`.** There are no stable or prerelease plugin channels. The extension has Stable and PreRelease channels built from reviewed release branches with SBOM and provenance attestations. Teams that need a reproducible, release gated source use the extension or a pinned clone, not the plugin.
- **HVE Core calls itself a source of patterns, not a production dependency.** Its README cautions that interfaces may change without backward compatibility and suggests adapting patterns into an SDLC the team owns (`/hve-builder` helps). Record this as a risk in the readiness assessment.
- **Prompt files are retired in HVE Core.** The Copilot harness does not load prompt files, so HVE Core ships its slash commands as user invocable skills. In VS Code, prompt files (`.github/prompts/*.prompt.md`) still run in the Local harness, which VS Code documents as deprecated and removed in February 2027.
- **Use one install route per team.** Copilot keeps copies that arrive by different routes, so agents appear twice. HVE Core's team pattern is a committed `.github/copilot/settings.json` that adds the `microsoft/hve-core` marketplace and enables `hve-core@hve-core`; each person can still turn it off.
- **Instructions may not reach Copilot sessions from the extension.** Use the plugin when you rely on path specific instructions.
- **Durable artifacts live in `.copilot-tracking/`.** Research, plans, critiques, change logs and reviews are dated Markdown files, so a session can be resumed after a context reset.

## Install

```bash
copilot plugin marketplace add microsoft/hve-core
copilot plugin install hve-core@hve-core
```

In VS Code: **Chat: Open Customizations**, **Browse**, **Configure Marketplaces**, add `microsoft/hve-core`, install `hve-core`. Skills appear with the plugin prefix, for example `/hve-core:rpi-research`.

## Defer to these (names exactly as HVE Core ships them)

| Need | HVE Core agent or skill | What this plugin adds |
|---|---|---|
| Run the whole lifecycle for one task | `RPI Agent` (agent picker) or `/rpi` | When RPI is worth it (complexity threshold), which autonomy mode to pick, which gates a human owns, where artifacts are kept and reviewed (`research-plan-implement`) |
| Close an evidence gap | `/rpi-research` | Readiness check: reuse evidence first; Microsoft Learn and GitHub Docs as primary sources |
| Write a plan with critique | `/rpi-plan`, `/rpi-plan-critique` | Plan gate checklist mapped to quality gates and acceptance criteria |
| Implement an approved plan | `/rpi-implement` | Scope fences, test first expectations, what stops implementation |
| Accept or refine finished work | `/rpi-review`, `/rpi-refine` | Merge gate: what must be true before a human approves |
| Challenge an assumption | `/rpi-challenger` | Used at the readiness and plan gates |
| Understand code before changing it | `/rpi-walkthrough` | Onboarding step for brownfield repos |
| Review a pull request or branch | `Code Review` agent, `/code-review` skill | How it sits beside Copilot code review and required human approval (`quality-gates`) |
| Security assessment of a codebase | `Security Reviewer`, `Security Planner` | Where it runs in the gate sequence; GitHub code scanning and secret scanning as the enforcing controls |
| Supply chain posture | `SSSC Reviewer`, `SSSC Planner`, `Dependency Reviewer` | Dependency review and pinning as a gate |
| Architecture decisions | `ADR Creator`, `System Architecture Reviewer` | Link ADRs to the Hero architects' ADRs when the build came from a handoff |
| Issue triage and backlog | `Issue Triage Agent`, `Backlog Manager`, `Functional Planner`, `PRD Builder` | What makes an issue ready for Copilot cloud agent (`coding-agent-workflows`) |
| Pull requests and commits | `/pull-request`, `/git-commit` | PR template and review rules |
| Author or review Copilot customizations | `/hve-builder` | Repo context standards and review of instruction files (`repo-context`) |
| Install HVE Core into a repo | `hve-core-installer` skill | Choosing plugin versus repo copy versus extension in the readiness decision log |
| Copilot telemetry on your own machine or fleet | `/copilot-otel-metrics` (experimental) | Which signals answer which outcome question (`measure-impact`) |

## Where this plugin goes beyond HVE Core

- Org and enterprise **readiness** (plans, policies, identity, data handling) with a decision log.
- **Cost**: seats and pooled AI credits from GitHub published prices, with a calculator, and quotes asked for where GitHub publishes nothing.
- **Policies**: MCP allowlists, content exclusion and its limits, cloud agent guardrails, code review policies.
- **Measurement** that ties GitHub's usage metrics to delivery outcomes and avoids vanity metrics.
- **Power Platform**: how the same workflow applies to code apps, PCF and Dataverse plug-ins, with Microsoft's own plugins doing the build.
