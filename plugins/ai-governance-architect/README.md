# AI governance architect

AI skills that help an organization observe, govern and secure every AI app, Copilot and agent it runs, whatever it was built with: Microsoft 365 Copilot, Agent Builder, Copilot Studio, Microsoft Foundry, Power Platform, SharePoint agents or a third-party platform. The plugin runs a governance assessment, designs the agent registry and lifecycle on Microsoft Agent 365, identity and access with Microsoft Entra Agent ID, data security with Microsoft Purview and SharePoint Advanced Management, threat protection with Microsoft Defender, observability and records, a policy pack mapped to Microsoft controls, responsible AI reviews and Copilot rollout gates, prices it from Microsoft published prices, and hands configuration to administrators and Microsoft's official plugins.

> Community-authored, led by [Zero to Hero](https://fromzerotoheroes.com). Not a Microsoft product. Grounded in Microsoft Learn; community sources are paraphrased and credited in [references/community-credits.md](references/community-credits.md).

<!-- community:plugin -->
## Community knowledge in this plugin

This plugin builds on public work that these people and projects chose to share. Thank you.

- [Mamdouh Ibrahim](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint): The interview and decision log pattern.
- [Tony Redmond](https://office365itpros.com/2025/03/20/dlp-policy-for-microsoft-365-copilot/): Practical testing of the DLP policy for Microsoft 365 Copilot; Restricted Content Discovery as a key pre-Copilot control next to DLP.
- [Amy Babinchak](https://petri.com/copilot-didnt-overshare-your-data-your-permissions-did/) (MVP): Oversharing framed as a permissions problem that Copilot reveals.

Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).
<!-- /community:plugin -->

## What makes it different

- **It never guesses.** The assessment keeps a decision log in which every statement is a decision, assumption, constraint or open item with an owner and a date. "We don't know how many agents we have" is recorded as a finding, not filled in.
- **Every policy points at a control.** The policy pack and the control map name the admin surface, the exact UI label, the release status (GA, preview, retiring) and the license for each control.
- **It is honest about change.** It flags the July 1, 2026 move of Defender agent security to Agent 365 licensing, the retirement of Restricted SharePoint Search, preview features such as agent risk, and the deprecated MCP Server for Enterprise endpoint.
- **It never quotes prices from memory.** A calculator reads only prices Microsoft publishes (Agent 365, Microsoft 365 E7, Copilot Credits) and asks for the customer's quote for everything else.
- **It is read-only toward tenants.** It can read Entra posture through the Microsoft MCP Server for IT Admins when you allow it, and it never makes changes.

## AI skills

| Skill | What it does |
|---|---|
| `/governance-assessment` | Discovery interview across mandate, estate, identity and data, operations and rollout, with a decision log kept across sessions. |
| `/agent-inventory-and-registry` | One registry for every platform, agent settings, request to retirement, ownerless agents, tools and MCP server allowlist. Includes `inventory_gaps.py` for inventory exports. |
| `/agent-identity-and-access` | Entra Agent ID blueprints, identities and sponsors, Conditional Access for agents (allow only approved agents, agent risk), access packages and reviews. |
| `/data-security-for-ai` | Oversharing remediation before Copilot, labels, DLP for Copilot and agents, third-party AI sites, Purview for non-Microsoft AI, Copilot Studio knowledge sources, DSPM. |
| `/threat-protection` | Defender Security for AI after the July 1, 2026 change, real-time protection, advanced hunting, Defender for AI Services, threat models and SOC runbooks. |
| `/observability-and-audit` | Usage insights, Agent 365 observability, audit, eDiscovery, retention, insider risk, cost control, audit trails for models and data. |
| `/policy-pack` | A starter set of governance policies, each mapped to a Microsoft control, mode, license, owner and review date. |
| `/responsible-ai-review` | Impact assessment style review against the six Microsoft Responsible AI principles, with evidence and a named decision. |
| `/rollout-readiness` | Evidence-based gates for each Copilot or agent rollout wave, with a pause criterion. |
| `/estimate-licensing` | Agent 365 by role group, E7 comparison with quoted prices, Copilot Credits, metered items, and the licensing rules. |
| `/architecture-decision-record` | Numbered ADRs with options, consequences, release status and Microsoft Learn sources. |
| `/build-handoff` | Configuration order and briefs for administrators and Microsoft's official plugins, plus hand offs to `copilot-agents-architect`, `foundry-agents-architect`, `power-platform-architect` and, for code changes, `hypervelocity-engineer`. |

Agents: `governance-auditor` (read-only second opinion on a design, policy pack, gate sheet or inventory export) and `risk-analyst` (AI risk register).

Scripts:

- `skills/estimate-licensing/scripts/calc_licensing.py`: Agent 365 licenses per role group after existing coverage, optional E7 comparison with quoted E5 and Copilot prices, Copilot Credit cost, metered items as quote needed, and rule checks.
- `skills/agent-inventory-and-registry/scripts/inventory_gaps.py`: reads an agent inventory CSV and lists ownerless, high risk, unsponsored, unapproved, identity-less and stale agents by severity.

Both run with `--help` and `--example`, use only the Python standard library, and send nothing anywhere.

## Builds on

Listed with tested versions in [upstream.json](upstream.json): Microsoft's `agent365` plugin (agent365-skills), `copilot-studio` (skills-for-copilot-studio), `powercat-governance` (power-cat-skills), the Microsoft Learn MCP server and the Microsoft MCP Server for IT Admins, with companions `power-platform-architect` and `frontier-engineer` from this marketplace.

Install commands for the plugins, and links for the MCP servers, are in [Install alongside](#install-alongside).

## Install

### Claude Code

```text
/plugin marketplace add EyedeasInc/hero-frontier-skills
/plugin install ai-governance-architect@hero-frontier-skills
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add EyedeasInc/hero-frontier-skills
copilot plugin install ai-governance-architect@hero-frontier-skills
```

<!-- companions -->
## Install alongside

Generated from [upstream.json](upstream.json), which records the version each one was tested with.

**Microsoft plugins.** In Claude Code:

```text
/plugin marketplace add microsoft/agent365-skills
/plugin install agent365@agent365-skills
/plugin marketplace add microsoft/skills-for-copilot-studio
/plugin install copilot-studio@skills-for-copilot-studio
/plugin marketplace add microsoft/power-cat-skills
/plugin install powercat-governance@power-cat-skills
```

**MCP servers:**

- `microsoft-learn`: [learn.microsoft.com/api/mcp](https://learn.microsoft.com/api/mcp)
- `mcp-admin`: [mcp.svc.cloud.microsoft/admin](https://mcp.svc.cloud.microsoft/admin)

**Hero companion plugins** from this marketplace:

```text
/plugin install power-platform-architect@hero-frontier-skills
/plugin install frontier-engineer@hero-frontier-skills
/plugin install copilot-agents-architect@hero-frontier-skills
/plugin install foundry-agents-architect@hero-frontier-skills
/plugin install hypervelocity-engineer@hero-frontier-skills
```
<!-- /companions -->

## Try it

- "Start an AI governance assessment for Contoso. We have Microsoft 365 Copilot for 800 people, makers building in Copilot Studio, and a team running agents on Amazon Bedrock."
- "Here is our agent registry export as CSV. Which agents are ownerless, risky or stale?"
- "Design Conditional Access so only approved autonomous agents can reach finance resources."
- "We want to roll out Copilot to HR next month. Are we ready?"
- "Should we still use Restricted SharePoint Search for the Copilot pilot?"
- "Our SOC used Defender for Cloud Apps for Copilot Studio agent alerts. What changed in July?"
- "Write a starter AI policy pack mapped to Microsoft controls for a bank with E5."
- "Run a responsible AI review for an autonomous invoice approval agent."
- "Estimate Agent 365 licensing: 120 makers, 35 sponsors, 2,400 employees using agents. Compare E7 for the sponsors."

## Evals

Graded test prompts for every AI skill are in [`evals/ai-governance-architect/`](../../evals/ai-governance-architect).

## License

MIT. Community authors keep the rights to their own published work; this plugin only paraphrases and links to it.
