# Sources and community credits

This plugin follows the repository [knowledge policy](../../../KNOWLEDGE_POLICY.md). GitHub Docs (for GitHub Copilot) and Microsoft Learn (for the Microsoft stack) come first, then Microsoft's open source HVE Core, then community practitioners. Community techniques are paraphrased, never copied, and credited below with the date we last checked the source. When community advice and the official docs disagree, the plugin follows the docs and says so.

## Microsoft open source (the base layer)

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| HVE Core | Project | Microsoft ISE | The Research, Plan, Implement, Review and Follow-up lifecycle; dated phase artifacts in `.copilot-tracking/`; plan critique before implementation; decision participation and autonomy modes; one manifest that defines what ships; the principle that AI carries the rules and people keep the judgment; team adoption in phases (instructions, then agents and skills, then shared distribution). This plugin names HVE Core's agents and skills and sends users to them. It does not copy any HVE Core prompt, instruction or skill text; everything here is our own wording. | [microsoft/hve-core](https://github.com/microsoft/hve-core) version 3.2.2, commit `b4c08a5`, and [documentation](https://microsoft.github.io/hve-core/) | MIT (OWASP derived skills in HVE Core are CC BY-SA 4.0; we do not use their content) | 2026-11-27 |
| Power Platform skills | Project | Microsoft | The build tooling for code apps, PCF, model-driven apps, canvas apps and Dataverse that `power-platform-code-handoff` hands to. | [microsoft/power-platform-skills](https://github.com/microsoft/power-platform-skills) | MIT | 2026-11-27 |
| Dataverse skills | Project | Microsoft | The build tooling for code apps, PCF, model-driven apps, canvas apps and Dataverse that `power-platform-code-handoff` hands to. | [microsoft/Dataverse-skills](https://github.com/microsoft/Dataverse-skills) | MIT | 2026-11-27 |

## Community practitioners

| Name | Type | Status | What we drew on | Source | License | Checked |
|---|---|---|---|---|---|---|
| Arindam Choudhury | Person |  | An independent practitioner review of HVE Core: treat it as a governed lifecycle rather than a prompt catalog; keep plans and evidence in files, not chat; make decision rights and autonomy explicit and keep material decisions with people; adopt in layers with a pinned version; set a complexity threshold for when the full workflow is required; measure your own baseline (defect escape, review cycle time) before mandating it; watch the context and surface area cost. Used in `research-plan-implement`, `readiness-assessment` and `measure-impact`. | ["Who keeps the judgment when AI carries the rules? Microsoft HVE Core in practice"](https://pnp.github.io/blog/post/microsoft-hve-core-governed-agentic-engineering/), Microsoft 365 and Power Platform Community blog, November 6, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Jonathan Peppers | Person |  | Running the coding agent on a large repository: a trimmed, maintained `copilot-instructions.md`; setup steps that restore and build before the firewall applies; a narrow firewall allow list for documentation and package feeds; issues written so a newcomer could follow them, with a stop and report instruction; treating a wrong result as a context gap and fixing the instructions in review; merge rates that fall sharply on harder tasks. Used in `coding-agent-workflows` and `repo-context`. | ["How the .NET MAUI Team uses GitHub Copilot for Productivity"](https://devblogs.microsoft.com/dotnet/maui-team-copilot-tips/), .NET Blog, July 9, 2025 | No license stated (paraphrased, linked) | 2026-11-27 |
| Eldrick Wega | Person |  | Usage metrics show adoption, not impact; join Copilot usage with CI/CD, incident and review data; start from DORA measures and define deployments and incidents deliberately; compare outcomes across adoption tiers; keep metric calculations inspectable; treat sample results as illustrations. Used in `measure-impact`. | ["Measuring actual AI Impact for Engineering with Apache DevLake"](https://devblogs.microsoft.com/all-things-azure/measuring-actual-ai-impact-for-engineering-with-apache-devlake/), All things Azure blog, February 26, 2026 | No license stated (paraphrased, linked) | 2026-11-27 |
| Tomas Prokop | Person | Microsoft MVP, Business Applications; co-founder of NETWORG | Behavior-level UI testing with AI: an agent with the Playwright MCP server explores the app and drafts Gherkin scenarios, a coding agent turns approved scenarios into Playwright code that runs in the pipeline without AI, agents propose fixes for failures, and scenarios written from the specification before the code act as the gate. Code-first full stack delivery: one monorepo so the agent sees every layer, specifications that serve people and agents, validation and security rules kept on the server. Lab patterns: branch protection from the first commit, development and test environments recreated from the repository, OIDC federated deployment credentials, configuration data and tests as pipeline stages. Used in `quality-gates` and `power-platform-code-handoff`. | Session abstracts ["Can LLMs finally solve testing?"](https://sessionize.com/s/prokopus/can-llms-finally-solve-testing/159297), ["AI-assisted full stack development on Power Platform"](https://sessionize.com/s/prokopus/ai-assisted-full-stack-development-on-power-platfo/159296), ["Full stack solutions with Code Apps"](https://sessionize.com/s/prokopus/full-stack-solutions-with-code-apps/159298) and ["Code-first low-code developer workflow with VS Code, CLI, MSBuild and DevOps"](https://sessionize.com/s/prokopus/code-first-low-code-developer-workflow-with-vs-cod/64385); NETWORG's [TALXIS/lab](https://github.com/TALXIS/lab) (main contributor); status from his [Sessionize profile](https://sessionize.com/prokopus) | No license stated (paraphrased, linked) | 2026-11-27 |
| TALXIS DevKit CLI | Project | NETWORG; main contributor Tomas Prokop | Local-first scaffolding of Dataverse components for coding agents and cross-platform Package Deployer and Configuration Migration Tool runs, named as optional tooling to evaluate (its README says it is not ready for production). Used in `power-platform-code-handoff`. | [TALXIS/tools-cli](https://github.com/TALXIS/tools-cli) | MIT | 2026-11-27 |
| Mamdouh Ibrahim | Person |  | The interview and decision log pattern: frame, ask a few questions, probe, record, save; classify statements as decision, assumption, constraint or open item; never invent answers; flag load-bearing decisions. Adapted for Copilot readiness in `readiness-assessment` (we added an evidence type for what is observed in repositories). | [`d365-solution-blueprint` skill](https://github.com/github/awesome-copilot/tree/main/skills/d365-solution-blueprint), github/awesome-copilot | MIT | 2026-11-27 |
| Zero to Hero Academy | Maintainer |  | Field notes on combining Copilot with Power Platform code first work (code apps, PCF, Dataverse plug-ins) and the Hero architects' build handoff. Only facts Microsoft or GitHub document publicly are included, each linked. | [fromzerotoheroes.com](https://fromzerotoheroes.com) | MIT (this repository) | 2026-11-27 |

## GitHub Docs (authoritative for Copilot)

- Plans: https://docs.github.com/en/copilot/get-started/plans
- Usage based billing for organizations and enterprises: https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
- Models and pricing: https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing
- Premium requests (legacy): https://docs.github.com/en/copilot/concepts/billing/copilot-requests
- Response customization: https://docs.github.com/en/copilot/concepts/prompting/response-customization
- Repository custom instructions: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
- Custom agents: https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-custom-agents
- Custom agents configuration: https://docs.github.com/en/copilot/reference/custom-agents-configuration
- About Copilot cloud agent: https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent
- Cloud agent risks and mitigations: https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations
- Copilot code review: https://docs.github.com/en/copilot/concepts/agents/code-review
- MCP management: https://docs.github.com/en/copilot/concepts/mcp-management
- Content exclusion: https://docs.github.com/en/copilot/concepts/context/content-exclusion
- Usage metrics: https://docs.github.com/en/copilot/concepts/copilot-usage-metrics/copilot-metrics
- VS Code prompt files: https://code.visualstudio.com/docs/copilot/customization/prompt-files

## Microsoft Learn (authoritative for the Microsoft stack)

- Exam GH-300 study guide (coverage checklist): https://learn.microsoft.com/credentials/certifications/resources/study-guides/gh-300
- Code apps overview: https://learn.microsoft.com/power-apps/developer/code-apps/overview
- Build a code app with GitHub Copilot: https://learn.microsoft.com/power-apps/developer/code-apps/how-to/quickstart-github-copilot
- ALM for code apps: https://learn.microsoft.com/power-apps/developer/code-apps/how-to/alm
- Dataverse plugin for AI agents (preview): https://learn.microsoft.com/power-apps/developer/data-platform/agents-plugin/
- Use the Dataverse plugin with coding agents: https://learn.microsoft.com/power-apps/developer/data-platform/agents-plugin/coding-agents
- Connect Dataverse MCP with GitHub Copilot: https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-mcp-vscode
- Write a plug-in: https://learn.microsoft.com/power-apps/developer/data-platform/write-plug-in
- pac plugin: https://learn.microsoft.com/power-platform/developer/cli/reference/plugin
- Create and register a plug-in package using PAC CLI: https://learn.microsoft.com/power-platform/developer/howto/cli-create-package
- Generative pages with AI code generation tools: https://learn.microsoft.com/power-apps/maker/model-driven-apps/generative-page-external-tools
- Canvas apps with AI code generation tools: https://learn.microsoft.com/power-apps/maker/canvas-apps/create-canvas-external-tools
- Custom instructions for Power Platform Playwright tests: https://learn.microsoft.com/power-platform/developer/playwright-samples/ai-custom-instructions
- Managed environments licensing: https://learn.microsoft.com/power-platform/admin/managed-environment-licensing
- Pipelines in Power Platform: https://learn.microsoft.com/power-platform/alm/pipelines

*Not a Microsoft or GitHub product. Thanks to the authors above, whose public work made this plugin sharper. If you are one of them and want your credit changed or removed, open an issue.*
