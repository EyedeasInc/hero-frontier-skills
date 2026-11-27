# Contributing

Thanks for helping. Hero Frontier Skills improves when practitioners share what they have learned on real projects.

## Ways to contribute

- **Report a mistake or outdated guidance.** Open an issue with the plugin and skill name, what is wrong, and a link to the source that shows the correct behavior.
- **Add a pattern or gotcha.** Open a pull request that adds it to the relevant skill or reference file, with the source credited.
- **Become a specialist for a product area.** Open an issue to introduce yourself and the area you know. Specialists review changes to their area and are listed in `CODEOWNERS` and the plugin's credits.

## Before you open a pull request

1. Read [KNOWLEDGE_POLICY.md](KNOWLEDGE_POLICY.md). Paraphrase, credit and link every community source.
2. Keep changes inside one plugin where possible.
3. If you change a skill's behavior, bump the plugin version in `.claude-plugin/plugin.json`.
4. Run the validator and fix anything it reports:

   ```bash
   node scripts/validate.mjs
   ```

5. If you add or change a credit, keep the credits table columns as `Name | Type | Status | What we drew on | Source | License | Checked` (Type is Person, Team, Organization, Project or Maintainer; Status holds only MVP or employer details the source states), then regenerate the community page, the root README roll and the plugin README community sections:

   ```bash
   node scripts/community.mjs
   ```

   The plugin README phrase for each credit is cut from "What we drew on" automatically. If it reads badly, add a hand-worded phrase to `scripts/community-summaries.json` under `"<plugin>/<Name>"`.

6. If you change a plugin's `upstream.json`, regenerate its README "Install alongside" section. Add `--refresh` when you add a repository that is not yet in `scripts/upstream-marketplaces.json`; it reads that repository's `.claude-plugin/marketplace.json` so the install command uses the confirmed marketplace name:

   ```bash
   node scripts/companions.mjs
   ```

## Checking upstream versions

`node scripts/upstream-drift.mjs` prints each plugin's Microsoft dependencies with the tested and latest versions (`--json` for JSON, `--markdown <file>` for a report). It needs network access and honours `GITHUB_TOKEN`. The **Upstream drift** workflow runs it every Monday and opens or updates a single "Upstream drift report" issue when something is newer or cannot be found.

## Running the evals

Every skill has graded test prompts in `evals/<plugin>/<skill>/evals.json`. The runner turns them into cases for Claude Code's built-in `claude plugin eval` (one LLM grader per expected point, one for the `must_not` list) and runs them against the plugin:

```bash
node scripts/evals/run.mjs --plugin frontier-engineer --skill roi-and-tco
```

Each run is a real Claude session billed to your own credential, so start with one plugin or skill. Useful options: `--runs <n>`, `--case "<skill>--<id>"`, `--bash` (lets skills that ship scripts run them), `--ablation` (adds a no-plugin baseline and reports the score delta), `--max-cost-usd <n>` and `--all`. Reports land in `evals/reports/<timestamp>/` (summary.md plus a JSON and HTML report per plugin). The `claude` CLI must be signed in (`claude auth login`) or have `ANTHROPIC_API_KEY` set. Maintainers can also start the **Evals** workflow by hand in GitHub Actions.

`node scripts/evals/build.mjs --check` confirms every evals.json converts cleanly without calling Claude; CI runs it on every push.

## Repository layout

```text
hero-frontier-skills/
├── marketplace.json                  # open plugin catalog
├── .claude-plugin/marketplace.json   # Claude Code and Copilot catalog
├── .agents/plugins/marketplace.json  # Codex catalog
├── plugins/<plugin>/
│   ├── .claude-plugin/plugin.json    # Claude Code
│   ├── .plugin/plugin.json           # Open Plugins (VS Code, Cursor)
│   ├── plugin.json                   # Copilot CLI
│   ├── upstream.json                 # official Microsoft plugins and MCP servers it builds on
│   ├── AGENTS.md  README.md
│   ├── skills/<skill>/SKILL.md       # plus references/, scripts/, assets/ as needed
│   └── agents/  hooks/  references/  # references/community-credits.md is required
├── evals/<plugin>/<skill>/evals.json # graded test prompts for every skill
├── knowledge/                        # shared community knowledge used by several plugins
└── scripts/                          # validate.mjs, community.mjs, companions.mjs, upstream-drift.mjs, evals/
```

## Adding a new plugin

1. Create `plugins/<plugin>/` with the three manifest copies (`.claude-plugin/plugin.json`, `.plugin/plugin.json`, `plugin.json`) kept identical in name, version and description, an `upstream.json` that lists the official Microsoft plugins and MCP servers it was tested against, `AGENTS.md`, `README.md`, `references/community-credits.md` and at least one skill.
1. Add `evals/<plugin>/<skill>/evals.json` for every skill: at least two realistic prompts, each with the points a good answer must contain (`expected_points`) and, where useful, what it must not do (`must_not`).
2. Add the plugin to all three catalogs: `marketplace.json`, `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`.
3. Add a row to the plugin table in `README.md` and an owner line in `CODEOWNERS`.
4. Run `node scripts/validate.mjs`.
