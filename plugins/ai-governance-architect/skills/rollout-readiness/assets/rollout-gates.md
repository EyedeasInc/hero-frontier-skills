# Rollout gates: <wave>

| | |
|---|---|
| Wave | <for example Copilot for Finance, 240 users> |
| Scope | Microsoft 365 Copilot / Copilot Chat / named agents |
| Target date | YYYY-MM-DD |
| Wave owner | |
| Decision | Go / Go with conditions / No go |
| Decided by, date | |

Result values: Pass (evidence attached), Fail, Waived (risk owner, expiry, compensating control), Unknown (treated as Fail).

| # | Gate | Critical | Evidence expected | Microsoft control or source | Result | Evidence and date | Owner |
|---|---|---|---|---|---|---|---|
| G1 | Accountable owner and approver for the wave are named | Yes | Decision log entry | Assessment A1 | | | |
| G2 | Licenses assigned for the wave, and Agent 365 posture decided for owners, sponsors and admins | Yes | License report; estimate | `estimate-licensing`, Microsoft 365 admin center **Billing** > **Licenses** | | | |
| G3 | Purview Audit on | Yes | Audit status | Purview **Audit** | | | |
| G4 | Oversharing discovered for sites the wave can reach | Yes | Data access governance reports; DSPM for AI data risk assessment | SharePoint admin center reports; DSPM | | | |
| G5 | High risk sites contained or remediated | Yes | List with Restricted Content Discovery or Restricted Access Control status, or remediation done | **Restrict content discovery**; **Access control** | | | |
| G6 | Label taxonomy published and applied to the sensitive sites in scope | Yes | Label policy; labeling coverage | Purview Information Protection | | | |
| G7 | DLP for Copilot: labeled content rule and prompt rule configured, simulation reviewed | Yes | Policy names, mode, simulation results | DLP location **Microsoft Copilot, Copilot Chat, and Copilot Cowork** | | | |
| G8 | Agent settings decided: agent and plugin access, sharing, user access for this wave | Yes | Settings export or screenshot reference | **Agents** > **Settings** | | | |
| G9 | Agents in scope approved, each with owner, sponsor and a responsible AI review | Yes (if agents in scope) | Registry entries; RAI records | Agent registry; `responsible-ai-review` | | | |
| G10 | Agent identities in scope covered by Conditional Access (report-only reviewed or on) | Yes (if autonomous agents) | Policy names and state | Entra **Conditional Access** | | | |
| G11 | Threat protection on for agents in scope | Yes (if agents in scope) | **Security for AI Agents** toggle; real-time protection rules | Defender portal | | | |
| G12 | Retention for AI interactions set per records policy | No | Retention policy name and period | **Data Lifecycle Management** > **Retention Policies** | | | |
| G13 | Insider risk Risky AI usage policy on (if licensed) | No | Policy status | Insider Risk Management | | | |
| G14 | Knowledge sources for Copilot Studio agents restricted by data policy | No | Data policy for the environment group | Power Platform admin center | | | |
| G15 | Users trained on safe use and how to report bad output | No | Training completion; feedback channel | Adoption plan | | | |
| G16 | Support and incident path ready (who blocks an agent, who disables an identity) | No | Runbook | `threat-protection` runbooks | | | |
| G17 | Cost owner and alerts set | No | Spending policy or Copilot Credit cap | Agent 365 Cost Management; Copilot hub | | | |

## Conditions

| Condition | Owner | Due |
|---|---|---|

## Pause criterion

| Trigger | Who decides | How users are told |
|---|---|---|
