---
name: quality-gates
description: "Define the quality gates every AI-assisted change must pass before merge: tests that prove the acceptance criteria, lint and build, GitHub code scanning, secret scanning with push protection, dependency review, Copilot code review as a first pass, HVE Core's Code Review, Security Reviewer and Dependency Reviewer agents where they fit, and a required human approval. Sets rulesets and required checks, decides whether Copilot review approvals may count, and keeps humans accountable. WHEN: quality gates for Copilot code, merge checklist, required checks, Copilot code review setup, automatic code review ruleset, does Copilot review count as approval, security scanning for AI code, test coverage for agent changes, definition of done, PR review rules."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Quality gates for AI-assisted changes

AI raises the volume of change; gates keep the quality bar where it was. A gate is something a ruleset or required check enforces, not a line in a wiki. Copilot facts are in `../../references/copilot-facts.md`; HVE Core agents are in `../../references/hve-core-map.md`.

## The gate set

| # | Gate | Enforced by | Notes |
|---|---|---|---|
| Q1 | Build and lint pass | Required status check | Same commands as `.github/copilot-instructions.md` |
| Q2 | Tests prove the acceptance criteria | Required check plus reviewer | New behavior has tests that fail without the change; no tests deleted or skipped to pass |
| Q3 | Code scanning has no new high or critical alerts | Code scanning required check (CodeQL or other) | The cloud agent also runs CodeQL on its own work by default; that does not replace the repository check |
| Q4 | No secrets | Secret scanning with push protection | Content exclusion is not a substitute |
| Q5 | Dependencies reviewed | Dependency review check; `Dependency Reviewer` or `SSSC Reviewer` from HVE Core for supply chain posture | New dependency needs a stated reason |
| Q6 | AI first pass review | Copilot code review (automatic through a ruleset) and, for larger changes, HVE Core's `Code Review` agent | Comments are input to the human, not approval |
| Q7 | Security review for sensitive changes | HVE Core `Security Reviewer` (or `Security Planner` at design time) on paths that handle identity, data or secrets | Findings tracked as issues with owners |
| Q8 | Human approval | Ruleset required approvals, CODEOWNERS | Approver did not request or write the change |
| Q9 | RPI evidence for RPI tasks | Reviewer checks the plan, critique and review record | See `research-plan-implement` |

Pick the subset per repository by criticality, record it as a decision, and write it into the repository's definition of done.

## Copilot code review decisions

- **Automatic reviews**: turn on through a ruleset for the default branch so personal settings cannot switch them off. Decide whether to review drafts and every push (more credits) or only when ready.
- **Effort level**: Lite, Balanced or Max. Higher effort costs more (GitHub publishes average estimates; see `copilot-setup`). Use Max for critical paths, not everywhere.
- **Approvals**: by default Copilot reviews are comments and do not count toward required approvals. Keep that default unless there is a recorded decision; if Copilot approvals are enabled, require at least one human approval in addition.
- **Instructions**: review reads instructions and skills from the head branch, so protect `.github/instructions/`, `.github/copilot-instructions.md`, `.github/skills/` and `AGENTS.md` with CODEOWNERS. Use `excludeAgent: "code-review"` on files that would make review noisy.
- **Blind spots**: review skips dependency manifests, logs and SVGs, and excluded content. Q5 and human review cover those.
- **Members without a license** can get Copilot code review on GitHub.com if an owner enables the sub policy; decide whether that is in scope and budget for it.

## Tests with Copilot

- Ask for tests that encode the acceptance criteria before or with the change; review the assertions, not only the pass.
- Watch for tests that assert the implementation rather than behavior, mocked away logic, and snapshot tests updated to match a bug.
- Power Platform: unit test Dataverse plug-ins without a live environment; run PCF quality gates through Microsoft's `pcf` skill; for app UI tests, Microsoft Learn documents custom instructions for Playwright tests on Power Platform apps (canvas iframe scoping, longer gallery waits, model-driven grid helpers). See `power-platform-code-handoff`.

## Accountability

- The person who merges is accountable for the change, whoever wrote it.
- Record any gate waived for a release as a decision with an owner and an expiry.
- Track escaped defects from AI-assisted changes separately for the first quarter; feed findings into instructions and gates (`measure-impact`).

## Output

A gate table per repository (criticality, gates on, enforcement, owner), the ruleset settings to apply (required checks, approvals, code owners, automatic Copilot review), and a pull request template checklist that mirrors Q1 to Q9.
