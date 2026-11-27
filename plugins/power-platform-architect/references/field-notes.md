# Field notes

Practitioner patterns that add judgment on top of Microsoft Learn. Each note says where it came from and is paraphrased, not copied. Where a note and Microsoft Learn disagree, Learn wins and the note says so. Full credits are in `community-credits.md`.

## Choosing the app surface

- **Start from who uses it and where.** Inside the company, at a desk, working through lots of related records: model-driven. Inside the company, a focused task, a tailored screen, or many data sources: canvas. A front end that canvas and model-driven cannot express, built by developers who want a repo and React: code app. Work away from a desk that needs the camera, location or offline: native mobile app. People outside the organization: Power Pages. Source: Microsoft Learn product overviews; the "who and where" framing follows Tim Hanewich's component cheat sheet (MIT), extended here to code and native apps.
- **Canvas building with an agent is a coauthoring loop, not a headless build.** Microsoft's canvas plugin edits an app that a person has open in Power Apps Studio with coauthoring on, and the person creates the app, adds data sources and saves. Plan for a human at both ends of every change. Source: the canvas-apps plugin README; Zero to Hero field experience.
- **Code apps need an admin switch and premium licenses.** An admin turns on code apps for the environment, and every user needs Power Apps Premium (or an equivalent option). Missing connection references build fine and fail at run time. Source: [code apps overview](https://learn.microsoft.com/power-apps/developer/code-apps/overview); Zero to Hero field experience.
- **Code apps and native apps are one family with different runtimes.** A code app is a browser app; a native app runs on the phone with device access and offline profiles. Pick native only when the job needs the device. Source: the code-apps-preview and mobile-app plugin READMEs.
- **Code apps do not support Dataverse Git integration yet.** Plan their source control in a normal repo and deploy them inside a solution. Source: [ALM for code apps](https://learn.microsoft.com/power-apps/developer/code-apps/how-to/alm).

## Agents and prompts

- **Pick the Copilot Studio tooling by harness.** The standard harness (topics) is authored with `skills-for-copilot-studio`; the Microsoft Copilot harness is authored with the `mcs-assistant` plugin or the Copilot Studio MCP server. Starting with the wrong one wastes the first day. Source: the three repositories' READMEs; Zero to Hero field experience.
- **Live handoff to a person needs an engagement hub.** Without Dynamics 365 Contact Center or a similar hub, "escalation" can only create a task or notify a Teams channel. Say so in the design. Source: [hand off to a live agent](https://learn.microsoft.com/microsoft-copilot-studio/advanced-hand-off).
- **Publishing is a separate step.** Agent changes stay in draft until published again. Source: Copilot Studio documentation.
- **Environment switches decide whether AI features run.** AI prompts, preview models, external models (which need allowing in the Microsoft 365 admin center), cross-region data movement and DLP all differ by environment. A feature that works in development and fails in production is usually one of these. Source: [administer AI Builder](https://learn.microsoft.com/ai-builder/administer); Zero to Hero field experience.
- **Prompt limits shape the design.** Documents over roughly 50 pages or 25 MB should be split; prompt knowledge reads Dataverse rows, not files; process files in a flow before handing them to a prompt used as an agent tool. Source: AI Builder prompt documentation on Microsoft Learn; Zero to Hero field experience. Re-check the current limits on Learn before you rely on a number.
- **AI output that drives a decision needs a person in the loop.** Put an approval or review step after any AI step that can affect a customer. Source: Microsoft responsible AI guidance for Power Platform.
- **Choose the agent builder by owner, channel and growth.** Ask who will build and support the agent, where users will reach it, how much logic it needs, and whether it may outgrow simple questions and answers; that usually decides between Agent Builder in Microsoft 365 Copilot, Copilot Studio and Microsoft Foundry. Source: Elliot Margot, Microsoft 365 and Power Platform Community (PnP) blog, May 21, 2026; Microsoft's own split is in the [Cloud Adoption Framework AI agent strategy](https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/technology-solutions-plan-strategy).

## ALM

- **Bind Git to developer environments only.** Deploy builds downstream with pipelines. Binding needs a managed environment, the System Administrator role and an unmanaged solution. Source: [Git integration overview](https://learn.microsoft.com/power-platform/alm/git-integration/overview).
- **Pipelines in Power Platform do not cross tenants.** Neither does Git binding. Cross-tenant promotion needs Azure DevOps or GitHub Actions with the Power Platform Build Tools. Source: [pipelines overview](https://learn.microsoft.com/power-platform/alm/pipelines).
- **Use a service principal for automated deployments.** Username and password connections do not support multifactor authentication. Source: Build Tools documentation on Microsoft Learn.
- **Run the same solution checker rules in CI and at import.** Managed environments enforce solution checker at import with None, Warn or Block; Block is the common setting for production and default environments, Warn for developer and test. Source: [solution checker enforcement](https://learn.microsoft.com/power-platform/admin/managed-environment-solution-checker).
- **Move to managed solutions downstream and keep connection references and environment variables in the solution.** Unmanaged customizations in test or production make the next deployment unpredictable. Source: Benedikt Bergmann (MVP), posts on moving to managed solutions (February 4, 2025) and working with connection references (October 7, 2024); consistent with [ALM basics](https://learn.microsoft.com/power-platform/alm/basics-alm).
- **Decide early whether your ALM is environment-centric or source-centric.** Environment-centric promotes what is in the development environment; source-centric treats the repository as the truth and builds artifacts from it. The choice drives tooling and branching. Source: Benedikt Bergmann (MVP), "Environment vs. Source code centric ALM approach", March 26, 2024.
- **Test Engine is deprecated.** Use the Power Platform Playwright samples for UI tests. Source: Microsoft Learn testing documentation. Check the current status before recommending a test tool.

## Canvas app quality

- **Agree coding standards before the first screen.** Naming for controls and variables, comments, error handling, theming, form and gallery patterns and performance rules make a canvas app reviewable by someone other than its author. Source: Matthew Devaney, "Power Apps Coding Standards for Canvas Apps" (2024 edition). Microsoft's own checklist is in the [canvas apps coding guidelines](https://learn.microsoft.com/power-apps/guidance/coding-guidelines/overview).

## Assessment discipline

- **A blueprint full of invented answers is worse than one with open items.** Record each statement as a decision, assumption, constraint or open item; give every decision a named owner and a date; never let an assumption read like a decision. Source: Mamdouh Ibrahim, `d365-solution-blueprint` skill in github/awesome-copilot (MIT, August 14, 2026). This plugin borrows the pattern for Power Platform.
- **Ask, probe the constraint, then surface the option the customer has not considered.** When people describe a solution, work back to the requirement; when they describe a requirement, offer options. Source: same.
