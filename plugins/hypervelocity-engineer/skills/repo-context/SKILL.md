---
name: repo-context
description: "Design and review the Copilot context in a repository: .github/copilot-instructions.md, path-specific .github/instructions/*.instructions.md with applyTo and excludeAgent, AGENTS.md, custom agents in .github/agents, agent skills in .github/skills, the prompt file deprecation path, .mcp.json, and the HVE Core team settings file. Says which Copilot surface reads which file, keeps files short and owned, and treats them as code with review. Defers to HVE Core's hve-builder for authoring and review. WHEN: write copilot-instructions, set up custom instructions, path instructions, AGENTS.md, create a custom agent, agent skills layout, prompt files, Copilot ignores my instructions, context for the coding agent, organize .github for Copilot, install HVE Core for the team."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Repository context for Copilot

Copilot does better work when the repository tells it how the team works. The goal is a small, owned, reviewed set of files, each with one job, and nothing that only one surface reads by accident. File rules and precedence are in `../../references/copilot-facts.md` (Repository context). HVE Core's authoring skill is `/hve-builder`; use it to draft or review instruction, agent and skill files, and use this skill to decide what goes where.

## Layout

```text
.github/
  copilot-instructions.md          # repo wide: what this is, how to build and test, non negotiables
  instructions/
    <area>.instructions.md         # applyTo: "src/api/**/*.cs" ; optional excludeAgent
  agents/
    <role>.agent.md                # custom agents: description required, tools scoped
  skills/
    <workflow>/SKILL.md            # repeatable multi step workflows, user invocable slash commands
  copilot/settings.json            # optional: offer HVE Core to everyone who opens the repo
  workflows/copilot-setup-steps.yml  # cloud agent environment (see coding-agent-workflows)
AGENTS.md                          # agent instructions; nearest one in the tree wins
.mcp.json                          # project MCP servers, only allowlisted ones
```

Starter files are in `assets/`: `copilot-instructions.template.md`, `path-instructions.example.md`, `read-only-reviewer.agent.md` and `copilot-settings.hve-core.json`.

## What goes where

| Put this | Here | Why |
|---|---|---|
| Project purpose, structure, exact build, lint and test commands, definition of done, things never to do | `.github/copilot-instructions.md` | Read by chat, CLI, IDEs, code review and cloud agent |
| Conventions for one area (API layer, Dataverse plug-ins, PCF, infrastructure) | `.github/instructions/<area>.instructions.md` with `applyTo` | Loads only for matching files; on GitHub.com used by cloud agent and code review |
| Rules a review should not apply, or the agent should not see | `excludeAgent: "code-review"` or `"cloud-agent"` | Keeps review comments focused |
| The same guidance for several agent tools | `AGENTS.md` | Many tools read it; nested files override for subfolders |
| A specialist role with limited tools (reviewer, docs writer) | `.github/agents/<role>.agent.md` | Selectable in IDEs, CLI and cloud agent; repo level overrides org and enterprise |
| A repeatable workflow with steps and resources | `.github/skills/<name>/SKILL.md` | Works in the Copilot harness; replaces prompt files |
| Cross cutting org rules | Organization custom instructions | GitHub.com and code review only |

## Rules

1. **Keep repo wide instructions short and factual.** Commands that actually work on a clean machine, the folder map, and the few rules that matter. Long essays cost context on every request and get ignored. Ask Copilot for a first draft, then cut it (a tip from Jonathan Peppers on the .NET MAUI team; see credits).
2. **Every path instruction file has an `applyTo`.** Without one it is noise. Test the glob against real paths.
3. **One fact, one place.** Do not repeat the build command in five files. Link instead.
4. **Scope custom agent tools.** A reviewer gets `read` and `search`, not `edit` or `execute`. `mcp-servers` and `metadata` are ignored in IDEs; `handoffs` and `argument-hint` are ignored on GitHub.com. Set `target` when a profile only makes sense in one place.
5. **Prompt files are on a deprecation path.** `.github/prompts/*.prompt.md` runs only in VS Code's Local harness, documented as removed in February 2027. HVE Core already retired its prompt files. Convert reusable prompts to skills.
6. **Treat context files as code.** Pull request review, CODEOWNERS for `.github/instructions/`, `.github/agents/`, `.github/skills/` and `AGENTS.md`. Code review reads instructions from the head branch, so a pull request can change the rules it is reviewed by: require a code owner on those paths.
7. **Fix context, not just code.** When Copilot gets something wrong in review, ask whether a missing instruction caused it, and fix the instruction in the same pull request.
8. **No secrets or tenant identifiers** in any context file. Use placeholders such as `<envUrl>` and `https://contoso.crm.dynamics.com`.
9. **MCP config only for allowlisted servers.** `.mcp.json` is committed and reviewed; personal servers stay in the user's own config.

## HVE Core in the repository

Choose one route per team and record it:

- **Offer the plugin to everyone**: commit `.github/copilot/settings.json` from `assets/copilot-settings.hve-core.json`. It tracks HVE Core's `main` branch.
- **Own a copy**: run the `hve-core-installer` skill from a pinned HVE Core version; it copies components into `.github/` and writes `.hve-tracking.json`. Review the collisions before writing.
- **VS Code extension** (`ise-hve-essentials.hve-core`): release gated channels, but its instructions may not reach Copilot sessions.

Do not mix routes; agents appear twice. Remove retired HVE Core identities first.

## Review checklist (use for any context pull request)

- Build and test commands run on a clean machine exactly as written.
- No contradictions between `copilot-instructions.md`, path files and `AGENTS.md`.
- Every path file has a tested `applyTo`; `excludeAgent` used where review noise would result.
- Custom agents have a clear `description` and the narrowest tool list.
- No secrets, personal data or real tenant identifiers.
- Owners set in CODEOWNERS for context paths.
- Total always loaded text stays small enough to read in two minutes.
