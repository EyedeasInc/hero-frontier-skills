---
name: agent-alm
description: "Design application lifecycle management for Copilot Studio agents and declarative agents: environments (development, test, production, Managed Environments), solutions with a custom publisher, environment variables and connection references, managed downstream, pipelines in Power Platform versus GitHub Actions versus Azure DevOps versus the Copilot Studio CLI, source control (Dataverse Git integration, the Visual Studio Code extension), component collections and shared skills, settings that are not solution aware, harness-specific rules, model upgrades as releases, evaluation sets as quality gates, and pro-code declarative agent lifecycle. WHEN: ALM for Copilot Studio, deploy an agent to production, Copilot Studio pipelines, export agent solution, agent source control, environment variables in Copilot Studio, connection references for agents, test agents before release, agent evaluation in CI/CD, promote declarative agent, why did my agent break after import."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Agent ALM

Agents change more often than apps: instructions, knowledge, tools, skills and the model all change behavior. Microsoft's guidance is to treat each of those changes as a release, prove it with evaluations, and promote the same tested version to production ([Copilot Studio ALM guidance](https://learn.microsoft.com/microsoft-copilot-studio/guidance/alm)).

Environment strategy and data policies for the Power Platform estate belong to `power-platform-architect` (`environment-strategy`, `alm-strategy`, `governance-dlp`). This skill covers what is specific to agents.

## Steps

1. **Environments.** At least development, test and production. Development and test as sandbox, production as production type. An Entra security group per environment. Managed Environments on test and production to block unmanaged customizations. Align the **Knowledge sources for agents** setting across stages so a source allowed in test is not blocked in production. Add environments only for a real problem (early release ring, hotfix). Daniel Christian's five tips for custom agents line up with this: decide early whether the agent is internal or external (external needs stronger security and compliance), give it dedicated environments, plan message consumption, build inside solutions and use the reporting tools from day one (credited in `../../references/community-credits.md`).
2. **Golden rules** (Microsoft's): customize only in development; always work in a custom solution set as the preferred solution; custom publisher and prefix; separate solutions only for independent deployment; environment variables for settings and secrets (secret type backed by Azure Key Vault); deploy managed; promote the same artifact; automate as importance grows.
3. **Choose the approach.**

   | Approach | Use when |
   |---|---|
   | Solutions across environments with **pipelines in Power Platform** | Makers deploy without ALM expertise; approvals and pre-deployment steps through pipeline extensions (custom host needed for custom steps); service principal deployment |
   | GitHub Actions for Power Platform | Developer and admin teams across many environments |
   | Azure DevOps with Power Platform Build Tools and Dataverse Git integration | Enterprise teams that need full control |
   | Code-first: Copilot Studio extension for Visual Studio Code, Copilot Studio CLI (preview) | Pro-code teams with pull requests; the CLI has no service principal deployment yet, so use pipelines or Build Tools for unattended releases |

4. **Package the agent.** Add the agent, then **Add required objects** for topics, flows, environment variables and connection references. Import custom connectors before connection references and the agent solution. Avoid periods in topic names (export fails).
5. **Post-deployment checklist** for settings that are not solution aware: Azure Application Insights, manual authentication settings, Direct Line and web channel security, deployed channels (Teams and Microsoft Copilot), sharing with makers and users, and binding connections to connection references. Uploaded SharePoint and OneDrive knowledge does not re-index automatically after import. Topic and node comments, the agent icon and channel details may not carry over. Use the channel display name suffix (preview) to tell environments apart in Teams and Copilot.
6. **Harness rules.**
   - Managed agents on the Microsoft Copilot harness are read-only when the solution does not allow customization; change them in the source environment.
   - Upgrading a standard agent to the Microsoft Copilot harness creates a new agent: add it to a solution, evaluate it against the original's core scenarios, promote through the pipeline.
   - Reuse: component collections on the standard harness; shared skills, workflows, MCP servers and connected agents on the Microsoft Copilot harness. Name the owner and version of each shared component; shared skill updates reach every agent that uses them.
7. **Model upgrades are releases.** When Copilot Studio moves to a new default model, an agent can stay on its current model for up to 30 days. Run the evaluation set against the new model in development and test inside that window.
8. **Quality gates.** Build regression test sets in Agent evaluation (from CSV, generated questions or your own cases; methods such as general quality, compare meaning, capability use, custom classification). Run them as a test user with the target users' access. Results are kept for 89 days, so export them with the release record. Automate through the evaluation API or the Copilot Studio connector, and block releases with the Agent Review Pipeline or pipeline automation from the Copilot Studio Kit. Budget credits for evaluations.
9. **Declarative agents (pro-code).** Source in Git; Work IQ Dev Tools lifecycle commands (validate, provision, package, publish) with its trusted pipeline authentication; separate development and production app registrations; org catalog publishing with admin approval; version and release notes per update. Agent Builder agents have no environments: if they need stages, copy to Copilot Studio.
10. **Monitor.** Copilot Studio analytics, Application Insights where configured, credit consumption per agent, feedback backlog. Define who reviews them and how often.

## Output

An ALM design per agent or portfolio: environment table, solution and publisher, environment variables and connection references list, deployment tool and approvals, post-deployment checklist, harness notes, evaluation gate with pass criteria, monitoring owners, and open items. Offer `architecture-decision-record` for the deployment approach.

## Rules

- Never plan edits in test or production. Never plan Git integration on a non-development environment.
- Mark preview tools (Copilot Studio CLI, channel display name suffix) as preview with the Learn link and date.
- Governance approvals and audit requirements are set by `ai-governance-architect`; this design implements them.
