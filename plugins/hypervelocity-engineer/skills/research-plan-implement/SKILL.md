---
name: research-plan-implement
description: "Run AI-assisted changes through the Research, Plan, Implement, Review workflow with human review gates and saved phase artifacts, using HVE Core's RPI Agent and its rpi, rpi-research, rpi-plan, rpi-plan-critique, rpi-implement, rpi-review, rpi-refine and rpi-challenger skills. Decides when RPI is worth it, which autonomy mode fits, who owns each gate, what each gate checks, and how artifacts in .copilot-tracking are kept and reviewed. Falls back to the same gates when HVE Core is not installed. WHEN: RPI workflow, research plan implement, plan before coding with Copilot, agent wrote plausible but wrong code, review gates for AI changes, how to use RPI Agent, autonomy mode, resume an RPI session, complex change with Copilot, HVE Core workflow."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Research, Plan, Implement, Review with gates

HVE Core's RPI lifecycle separates investigating from implementing so the agent optimizes for verified evidence instead of plausible code. HVE Core runs the phases; this skill decides when to use it, where people must decide, and what each gate checks. Names and artifact paths are in `../../references/hve-core-map.md`. If HVE Core is not installed, offer to install it (`copilot plugin install hve-core@hve-core` after adding the `microsoft/hve-core` marketplace) or run the same gates by hand with the artifact layout below.

## 1. Is RPI worth it for this task?

Agree a complexity threshold with the team and record it as a decision. A practical default:

| Use RPI (`RPI Agent` or `/rpi`) | Skip to a direct change with normal review |
|---|---|
| Touches several components, a contract, a schema or security | One file, obvious fix, covered by tests |
| New pattern, new dependency or external integration | Dependency bump with passing checks |
| Unclear requirements or a decision someone must own | Text, docs or config with no behavior change |
| Production critical repository | Throwaway spike |

Arindam Choudhury's review of HVE Core makes the same point: define when the full workflow is required, because it carries context and time cost (see credits). Always reuse evidence that already exists; `/rpi-research` runs only for a demonstrated gap.

## 2. Pick the autonomy mode

`RPI Agent` asks how to work unless told. Map the choice to risk and record it:

| Mode | Fits |
|---|---|
| One phase at a time, decisions with the user | First weeks of adoption, critical repositories, unfamiliar code |
| Research and planning with the user, then stop before implementation | Default for production work: people own the plan, the agent implements after approval |
| Automatic with check ins | Well tested repositories, routine changes, experienced team |
| End to end | Sandboxes and spikes only |

Decision participation per phase can be `user-retained` or `agent-owned`. Keep planning decisions `user-retained` for anything that changes a contract, data model, security or cost.

## 3. Gates and who owns them

| Gate | After | Owner | Passes when |
|---|---|---|---|
| G0 Readiness | Task intake | Task owner | Acceptance criteria are written; evidence exists or a research gap is named; repo is Green or Amber for this kind of work (`readiness-assessment`) |
| G1 Research | `/rpi-research` (if run) | Task owner | Findings cite files and sources (Microsoft Learn, GitHub Docs, the repo); assumptions are separated from evidence; open questions have owners |
| G2 Plan | `/rpi-plan` with `/rpi-plan-critique` | Tech lead | Critique is `Pass`, or `Revise` items are resolved; every task has requirements and verification; tests and checks from `quality-gates` are in the plan; scope fences listed; no secrets or tenant identifiers |
| G3 Implement | `/rpi-implement` | Agent, watched by task owner | Checkboxes change only with evidence; departures from the plan are recorded and dependent work paused until the plan is updated |
| G4 Review | `/rpi-review`, optionally `/rpi-refine` | Reviewer who did not plan it | Acceptance record reconciles requirements, plan, changes and validation; status and outcome are separate; follow ups routed |
| G5 Merge | Pull request | Human approver | All `quality-gates` checks green; a human approves (Copilot review comments are not approval) |

Use `/rpi-challenger` at G0 or G2 when a decision feels assumed rather than agreed. Never skip G2 critique for production work; HVE Core lets you pass `critique=skip`, so record a decision if anyone does.

## 4. Artifacts and where they live

HVE Core writes dated files under `.copilot-tracking/`: research, plans, plan critiques, changes and review logs. Decide and record:

- **Keep or commit?** HVE Core gitignores them by default. For regulated or audited work, attach the plan, critique and review record to the pull request (or commit them to a docs branch) so the decision trail survives.
- **Resume, do not restart.** After `/clear` or a new chat, resume with the same task ID and point at the dated files. A context reset is not a reason to redo research.
- **Review the plan as a document.** The plan has stable `Pxx` and `Pxx-Txx` IDs; reviewers comment on IDs, not chat messages. Where the host shows canvases, the RPI Workflow canvas lets people answer decisions and suggest edits beside the chat.

Without HVE Core, keep the same files by hand: `research.md`, `plan.md` (with a critique section), `changes.md` and `review.md` in a task folder linked from the pull request.

## 5. Good practice

- Give the agent the acceptance criteria and links to the evidence (issue, ADR, Learn page) up front.
- One task identity per change. Split when the plan grows past what one reviewer can hold.
- Prefer a fresh context per phase on long tasks; the artifacts carry the state.
- When research finds the requirement is wrong, stop and route back to the owner instead of planning around it.
- When the build came from a Hero architect handoff (for example `power-platform-architect` `build-handoff`), link its brief and ADRs in the research artifact and do not reopen accepted decisions without an ADR.

## Output

For a new task: the threshold decision, the chosen mode, the gate table with named owners, and the exact next command (`/rpi-research ...`, `/rpi-plan ...` or `RPI Agent`). For a finished task: a gate checklist with evidence links, ready for the `delivery-reviewer` agent.
