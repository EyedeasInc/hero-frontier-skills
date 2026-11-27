---
name: coding-agent-workflows
description: "Run Copilot cloud agent (formerly Copilot coding agent) from issues to pull requests safely: decide which repositories and tasks it may take, write agent ready issues, prepare copilot-setup-steps.yml and the firewall, keep the built-in protections (write access only, one branch, Approve and run workflows, CodeQL, secret scanning, dependency checks), require human review and approval, handle automations and audit. Uses HVE Core's Issue Triage Agent and Backlog Manager for intake. WHEN: assign an issue to Copilot, coding agent, cloud agent, Copilot opened a pull request, agent guardrails, can Copilot merge, approve and run workflows, copilot-setup-steps, agent firewall, automations, agent ready issue, delegate to Copilot."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Copilot cloud agent: issues to pull requests with guardrails

Facts about the cloud agent and its protections are in `../../references/copilot-facts.md` (Copilot cloud agent). GitHub renamed Copilot coding agent to Copilot cloud agent and started a new "Copilot in the cloud" experience on October 28, 2026; use the current name and check the docs when the UI differs from what you expect.

## 1. Where it may act

Allow the cloud agent on a repository only when the readiness file shows, for that repository:

- Headless build and tests that pass on a clean machine (or setup steps that make them pass).
- A ruleset or branch protection on the default branch with required checks and at least one required human approval.
- Code scanning and secret scanning on, or the agent's built-in validation left on.
- CODEOWNERS for sensitive paths, including `.github/` context files and workflows.

Repositories that are Red stay off. Record per repository: allowed or not, who decided, date.

## 2. Which tasks fit

Good first tasks: test gaps, small bugs with a reproduction, dependency updates with failing checks to fix, documentation, refactors with full test coverage, code scanning alerts through security campaigns. Poor tasks: vague features, cross repository changes, anything needing secrets or production access, design decisions nobody has made. The .NET MAUI team's experience (Jonathan Peppers, see credits) showed high merge rates on simpler refactoring and much lower on harder work; start narrow and widen with evidence.

## 3. Agent ready issues

Use `assets/agent-ready-issue.md`. An issue is ready when a newcomer could finish it without asking:

- Goal and acceptance criteria that a test can check.
- Where to look (files, links to docs, the ADR or brief it implements).
- How to verify (exact test or command).
- Out of scope, and "stop and report if blocked" instead of improvising.

HVE Core's `Issue Triage Agent` can classify issues and assess implementation readiness, and `Backlog Manager` can plan and groom work; use them for intake, then apply this checklist before assigning to Copilot. For bigger work, run `research-plan-implement` first and assign the cloud agent one approved plan task at a time.

## 4. Environment and network

- Add `.github/workflows/copilot-setup-steps.yml` (starter in `assets/copilot-setup-steps.example.yml`) to install toolchains, restore packages and do an initial build before the agent starts, so it is not fighting the firewall. Keep it reviewed by CODEOWNERS.
- Keep the firewall on. Add only the domains the work needs (package feeds, Microsoft Learn); record each addition. Disabling the firewall is a decision with an owner.
- MCP servers for the agent follow the organization allowlist (`copilot-setup`).
- Custom instructions, path instructions with `excludeAgent: "code-review"` where needed, custom agents and skills shape its work (`repo-context`).

## 5. Keep the built-in protections

Do not weaken these without a recorded decision and an owner:

| Protection | Default | Keep because |
|---|---|---|
| Only users with write access can trigger; others' comments are hidden from it | On | Limits prompt injection from outsiders |
| One branch (`copilot/` or the pull request branch), simple pushes only | On | Contains the blast radius |
| Cannot mark ready, approve or merge; requester cannot approve | On | Keeps a second human in the loop |
| Workflows wait for **Approve and run workflows** | On, can be relaxed | Stops agent code from running CI with secrets or deploying before review |
| CodeQL, dependency checks, secret scanning, Copilot code review second opinion | On, each can be turned off | Catches common defects before a human sees them |
| Extra approval for pull requests under the agent's own identity | On in rulesets, always in branch protection | Shared automations have no human author |
| Firewall | On | Limits data exfiltration |
| Ruleset bypass for Copilot | Off | Rules apply to agents like developers |

## 6. Review and merge

- A human reviews every agent pull request as if a new colleague wrote it. Read the session log for what it tried and skipped.
- Steer with review comments on the pull request; each steering comment costs credits, so batch them.
- Copilot code review comments are input, not approval. Approval comes from a person who did not request the change.
- When the agent got it wrong, ask what context was missing and fix the instructions in the same pull request.

## 7. Automations and audit

- Prefer personal automations for pilots; shared automations are attributed to Copilot and need an extra review where reviews are required.
- Choose the narrowest tool and resource scope ("Only this issue" rather than "Anything in this repository"). Leave events from users without write access ignored.
- Admins review audit log events and session logs on a schedule; commits are signed and link to their session.

## 8. Cost

Each session and each steering comment consumes AI credits; cloud and Actions compute use the Actions allowance separately. Put agent pilots in a cost center and estimate with `copilot-setup`.

## Output

A per repository enablement table (allowed, conditions, owner, date), the protections table with any deviations as decisions, the setup steps file, and two or three agent ready issues to pilot with.
