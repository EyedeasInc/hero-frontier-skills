# Contributing

Thanks for helping. Hero Skills improves when practitioners share what they have learned on real projects.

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

## Repository layout

```text
hero-skills/
├── marketplace.json                  # open plugin catalog
├── .claude-plugin/marketplace.json   # Claude Code and Copilot catalog
├── .agents/plugins/marketplace.json  # Codex catalog
├── plugins/<plugin>/
│   ├── .claude-plugin/plugin.json
│   ├── skills/<skill>/SKILL.md       # plus references/, scripts/, assets/ as needed
│   ├── agents/  hooks/  references/
│   └── README.md
├── knowledge/                        # shared community knowledge used by several plugins
└── scripts/validate.mjs
```

## Adding a new plugin

1. Create `plugins/<plugin>/` with `.claude-plugin/plugin.json` and at least one skill.
2. Add the plugin to all three catalogs: `marketplace.json`, `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`.
3. Add a row to the plugin table in `README.md` and an owner line in `CODEOWNERS`.
4. Run `node scripts/validate.mjs`.
