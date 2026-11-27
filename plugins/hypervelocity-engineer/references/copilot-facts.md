# GitHub Copilot facts used by this plugin

Checked on 2026-11-27 against GitHub Docs. GitHub changes Copilot often (billing moved to AI credits in 2026, coding agent is now Copilot cloud agent, and a new "Copilot in the cloud" experience started October 28, 2026). Before you state any of this to a customer, re-check the linked page and say the date you checked. When GitHub Docs and this file disagree, GitHub Docs win.

## Plans and published prices

Source: https://docs.github.com/en/copilot/get-started/plans and https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises

| Plan | Published price (USD) | Included AI credits per month | For |
|---|---|---|---|
| Copilot Business | $19 per granted seat per month | 1,900 per user, pooled | Organizations with central management and policy control |
| Copilot Enterprise | $39 per granted seat per month | 3,900 per user, pooled | Enterprises on GitHub Enterprise Cloud |
| Copilot access | $0 for licensed GitHub Enterprise Cloud users; $10 per user per month for Copilot Standalone | None; metered usage billed separately | Eligible enterprises |
| Copilot Pro | $10 per month | 1,500 (1,000 base plus 500 flex) | Individuals |
| Copilot Pro+ | $39 per month | 7,000 (3,900 base plus 3,100 flex) | Individuals |
| Copilot Max | $100 per month | 20,000 (10,000 base plus 10,000 flex) | Individuals with sustained heavy use |
| Copilot Free, Copilot Student | Free | An allowance; amount not stated on the plans page | Individuals, verified students |

- Copilot is not available for GitHub Enterprise Server.
- Enterprise agreements, discounts and Azure billed arrangements are not published. Ask for the customer's quote.

## AI credits (usage based billing)

- **1 AI credit = $0.01 USD.**
- Credits included with Business and Enterprise seats are **pooled** at the organization or enterprise. Example from GitHub: 100 Copilot Business users share 190,000 credits. Unused credits do not carry over. The counter resets at 00:00:00 UTC on the first day of each month.
- **Consume credits:** Copilot Chat, Copilot CLI, Copilot cloud agent, Copilot Spaces, Spark and third party coding agents. Each interaction is priced by input, output and cached tokens at the model's rate, then converted to credits (model rates: https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing).
- **Do not consume credits:** inline code completions and next edit suggestions. They stay unlimited even with a $0 budget.
- **Policy:** "AI credits paid usage" is enabled by default for Business, Enterprise and Copilot access. When the pool runs out, usage either continues at published per credit rates or is blocked until the next cycle. To stop spend beyond included credits on Business and Enterprise, an admin must disable that policy.
- **Budgets** are set in USD ($10 = 1,000 credits) at user, cost center, organization and enterprise level. User level budgets always hard stop; a $0 user budget blocks credit consuming features. Spending limits are only enforced with "Stop usage when budget limit is reached" turned on. Budgets never remove seats.
- **Premium requests are legacy.** They still apply to Pro and Pro+ subscribers on an existing annual plan who stayed on request based billing after June 1, 2026 ($0.04 per additional premium request). Do not use premium request math for Business or Enterprise estimates. Source: https://docs.github.com/en/copilot/concepts/billing/copilot-requests

## Copilot code review

Source: https://docs.github.com/en/copilot/concepts/agents/code-review

- Runs when Copilot is assigned as a reviewer, or automatically when a user setting or a ruleset turns automatic review on. A ruleset that turns on push or draft reviews overrides personal settings.
- **Reviews are comments by default and do not count toward required approvals.** If Copilot approvals are enabled, an approving review can satisfy the required approval rule; a new push dismisses it. Plan the human approval requirement on purpose.
- Reads `.github/copilot-instructions.md`, `.github/instructions/**/*.instructions.md`, `AGENTS.md` and `.github/skills/` from the **head branch** of the pull request. Custom instructions for review can be turned off in repository settings.
- Skips dependency manifests (for example `package.json`), log files and SVG files.
- **Cost:** consumes AI credits, and its agentic capabilities use GitHub Actions minutes (self hosted runners do not use Actions minutes). GitHub publishes estimated averages per review: Lite about $0.25, Balanced about $1.50, Max about $10. Treat these as GitHub's estimates, not quotes.
- Organization members without a Copilot license can use code review on GitHub.com when an owner enables it with the AI credits paid usage policy and its sub policy for members without licenses (off by default). Not available in IDEs for them.
- The GitHub MCP server and the Playwright MCP server are enabled by default for code review.

## Copilot cloud agent (formerly Copilot coding agent)

Sources: https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent and https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations

- Works in the background on a GitHub hosted repository: researches, plans, edits, runs tests and linters, and opens a pull request. Started from the Copilot home page, the Copilot panel on a file, issue or pull request, the dashboard, the repository **Agents** tab, or by assigning an issue. Security campaigns can assign code scanning alerts to it.
- One branch per task (a new `copilot/` branch, or the pull request branch when mentioned with `@copilot` on a pull request). One pull request per task. GitHub Actions based sessions stop after 59 minutes.
- Only users with **write access** can trigger it; comments from users without write access are never shown to it.
- It cannot mark a pull request "Ready for review", approve or merge. The person who requested the work cannot approve that pull request.
- Workflows do not run on its pull requests until a user with write access selects **Approve and run workflows**, unless the repository opts in to running them automatically. Keep the default for repositories with deployment workflows.
- Built in validation is on by default (no GitHub Advanced Security license needed): CodeQL, dependency checks against the GitHub Advisory Database, secret scanning and a Copilot code review second opinion. Each can be turned off in agent settings; record a decision if anyone does.
- Internet access is restricted by a firewall that can be customized or disabled. Hidden characters (for example HTML comments) are filtered from issue and comment text.
- Commits are authored by Copilot with the requester as co-author, signed, and link to session logs. Admins see session logs and audit log events.
- Customization: custom instructions, MCP servers, custom agents, agent skills, hooks and a configured development environment (`.github/workflows/copilot-setup-steps.yml`). Rulesets apply to it like any developer; admins can grant a bypass, which should be a recorded decision.
- Cloud and Actions compute draw on the account's Actions allowance, separately from AI credits.

## Repository context

Sources: https://docs.github.com/en/copilot/concepts/prompting/response-customization and https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions

| File | Scope | Notes |
|---|---|---|
| `.github/copilot-instructions.md` | Whole repository | Read by chat, code review, cloud agent, CLI and IDEs |
| `.github/instructions/NAME.instructions.md` | Files matching `applyTo` glob (comma separated) | `excludeAgent: "code-review"` or `"cloud-agent"` hides the file from one of them. On GitHub.com only cloud agent and code review use path instructions |
| `AGENTS.md` (anywhere), or one `CLAUDE.md` or `GEMINI.md` at the root | Agents | The nearest `AGENTS.md` in the tree wins |
| Organization instructions | Business and Enterprise | Apply on GitHub.com (cloud sessions) and code review, not local clients |
| Personal instructions | One user | Highest precedence on GitHub.com chat |

Precedence on GitHub.com chat: personal, then path specific, repository wide and agent instructions, then organization. CLI, VS Code and Visual Studio combine files without a general order.

### Custom agents

Source: https://docs.github.com/en/copilot/reference/custom-agents-configuration

- Defined at repository, organization or enterprise level; the lowest level wins on a name clash. The filename without `.md` or `.agent.md` is the identity. Versions follow the Git commit of the profile.
- Frontmatter: `description` (required), `name`, `target` (`vscode` or `github-copilot`, default both), `tools` (list; `[]` for none), `model`, `disable-model-invocation`, `user-invocable`, `mcp-servers` and `metadata` (not used in IDEs). `infer` is retired. `argument-hint` and `handoffs` are ignored on GitHub.com.
- Tool aliases: `execute`, `read`, `edit`, `search`, `agent`, `web` (not in cloud agent), `todo` (not in cloud agent).
- Supported in the GitHub Copilot app, Copilot CLI, cloud agent and IDEs (VS Code, Visual Studio, JetBrains and Xcode in public preview, Eclipse).

### Prompt files

`.github/prompts/*.prompt.md` with optional `description`, `name`, `argument-hint`, `agent`, `model`, `tools`. They run only in VS Code's Local harness, which VS Code documents as deprecated and removed in February 2027; VS Code recommends converting them to agent skills. Source: https://code.visualstudio.com/docs/copilot/customization/prompt-files

## MCP governance

Source: https://docs.github.com/en/copilot/concepts/mcp-management

- The **"MCP servers in Copilot"** policy decides whether MCP servers run at all. GitHub recommends keeping it on and restricting to an approved list.
- **Allowlist methods:** a managed settings file (`managed-settings.json`, generally available, enterprise wide, matches by name, URL or `stdio` command, users cannot override) is the strong control. A custom MCP registry with **"Restrict MCP access to registry servers"** set to **"Registry only"** is public preview, matches only by name or ID, and can be bypassed by editing config files.
- `strictKnownMarketplaces` limits plugin marketplace sources on supported clients; `strictPluginOnlyCustomization` with `mcp` blocks standalone user and project MCP configuration.
- Workspace MCP config is read from `.mcp.json` (project) and `~/.copilot/mcp-config.json` (user). VS Code also forwards `.vscode/mcp.json`.

## Content exclusion

Source: https://docs.github.com/en/copilot/concepts/context/content-exclusion

- Business and Enterprise. Set by repository admins, organization owners and enterprise owners.
- Excluded files get no inline suggestions, do not inform suggestions or responses, and are not reviewed by code review. Honored in chat and agents in Visual Studio, VS Code, JetBrains, Copilot CLI, the Copilot app, Copilot in the cloud and code review; not in Xcode or Eclipse chat.
- **It is not a security boundary.** Agents may reach files indirectly; third party MCP servers may ignore it; IDE semantic information (types, hovers, build config) can leak in; symlinks and remote filesystems are not covered. Secrets belong in a secret store, not behind content exclusion.

## Usage metrics

Source: https://docs.github.com/en/copilot/concepts/copilot-usage-metrics/copilot-metrics

- Dashboards: usage metrics (adoption and engagement), code generation (user and agent code), impact (adoption depth against pull request output, cohorts, ROI estimates), repository insights (pull request activity and code review outcomes, server side data).
- Usage metrics APIs give enterprise and organization reports with repository and user detail, plus NDJSON exports. Data for a day is available within two full UTC days.
- GitHub's own caveats: metrics are not a complete record, organization totals overlap (do not add them up for an enterprise), cohort comparisons show association not causation, and no single number is a productivity measure.
