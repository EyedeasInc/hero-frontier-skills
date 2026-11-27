---
name: alm-strategy
description: "Design application lifecycle management for a Power Platform solution: solution and publisher strategy, single versus multiple solutions, managed solutions downstream, connection references and environment variables, Git integration in developer environments, choosing between Pipelines in Power Platform, Azure DevOps Build Tools, GitHub Actions and pac CLI, quality gates (solution checker in CI and at import, tests, delegated deployment approvals), cross-tenant promotion, and service principals. WHEN: ALM plan, how do we deploy Power Platform solutions, pipelines vs Azure DevOps vs GitHub Actions, source control for Power Apps, Git integration, managed vs unmanaged solutions, connection references, environment variables, solution checker, release gates, CI/CD for Power Platform."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# ALM strategy

Good ALM on Power Platform means every change lives in a solution, source control holds the truth, and the same managed artifact moves through test to production with checks on the way. Microsoft's baseline: [ALM basics](https://learn.microsoft.com/power-platform/alm/basics-alm) and [Scenario 0: ALM for a new project](https://learn.microsoft.com/power-platform/alm/new-project-alm).

## Inputs

From the assessment: who builds and supports (D2), release cadence and approvals (D2), tenants (C2), DevOps tooling already in use (D2), and the components chosen in `select-components`. The environment chain comes from `environment-strategy`.

## Decisions to make, in order

### 1. Solution and publisher

- Create a custom publisher with a short, meaningful prefix; never build in the default solution or with the default publisher ([solution concepts](https://learn.microsoft.com/power-platform/alm/solution-concepts-alm)).
- Start with one solution per product unless parts have different owners or release cycles; split by layer (for example data model, apps, automation) only when that is true. See [organize solutions](https://learn.microsoft.com/power-platform/alm/organize-solutions).
- Deploy **managed** solutions to test and production. Keep unmanaged only in development. Community practice matches Microsoft here: Benedikt Bergmann's guidance on moving downstream environments to managed solutions explains the cleanup path for teams that started unmanaged (credited in `../../references/community-credits.md`).

### 2. Configuration that changes per environment

- Every connection used by apps and flows goes through a **connection reference** in the solution.
- Every URL, ID, threshold or feature flag that differs by environment is an **environment variable**; secrets use environment variables backed by Azure Key Vault.
- Supply target values at deployment (pipelines prompt for them; Build Tools and GitHub Actions use a deployment settings file). Never commit test or production values to the repository.

### 3. Source control

- Use [Git integration](https://learn.microsoft.com/power-platform/alm/git-integration/overview) for makers and fusion teams, bound to **developer environments only**. Binding needs a managed environment, System Administrator and an unmanaged solution.
- Pro-code teams can instead export and unpack solutions with `pac solution` in their own pipeline.
- Code apps and PCF controls live in a normal repository; code apps do not support Git integration yet ([ALM for code apps](https://learn.microsoft.com/power-apps/developer/code-apps/how-to/alm)).
- Decide whether the team is environment-centric (development environment is the truth) or source-centric (the repository is the truth and builds produce artifacts). Bergmann's comparison of the two is a good discussion starter; whichever you pick, Microsoft's guidance is that solutions should never live only in an environment.

### 4. Delivery tooling

| Tool | Pick when | Crosses tenants | Gates |
|---|---|---|---|
| [Pipelines in Power Platform](https://learn.microsoft.com/power-platform/alm/pipelines) | Makers and admins release; one tenant; you want in-product promotion with preflight checks | No | Pre-export step, delegated deployment with approval, pre-deployment step ([extend pipelines](https://learn.microsoft.com/power-platform/alm/extend-pipelines)) |
| [Build Tools for Azure DevOps](https://learn.microsoft.com/power-platform/alm/devops-build-tools) | The organization runs on Azure DevOps; DevOps engineers release | Yes | Azure Pipelines approvals and checks |
| [GitHub Actions for Power Platform](https://learn.microsoft.com/power-platform/alm/devops-github-actions) | Code-first repositories, developers release | Yes | Environment protection rules, required reviewers |
| `pac` CLI | Local checks and scripting glue under the others | Yes | None built in |

Microsoft recommends pipelines for core deployment and extending them when you need other CI/CD tools. Use a **service principal** for automated deployments; username and password connections do not support multifactor authentication.

### 5. Quality gates

- **Solution checker twice:** in CI on every pull request (`pac solution check`, the Azure DevOps checker task, or the GitHub action), and at import through managed environment enforcement. Common settings: Block for production and the default environment, Warn for developer and test ([solution checker enforcement](https://learn.microsoft.com/power-platform/admin/managed-environment-solution-checker)). Use the same ruleset in both places.
- **Human review** on every pull request, including changes an AI agent made.
- **Tests:** UI tests with the Power Platform Playwright samples (Test Engine is deprecated; confirm current guidance on Learn), and Copilot Studio evaluations for agents.
- **Approval** before production through delegated deployment or your pipeline's approvals.
- Treat AI-generated deployment notes as drafts to review, not records.

## Output

Add an **ALM** section to the architecture file:

1. Publisher, prefix and solution list with owners.
2. Environment chain per solution (from `environment-strategy`) and who may deploy to each stage.
3. Source control approach and branching (trunk-based or release branches).
4. Delivery tool with the reason, and the gates at each stage.
5. Connection references and environment variables to create.
6. Open items (for example "confirm service principal ownership with security").

Offer an ADR for the delivery tool choice. For build work, hand off: `dataverse` `/dv-solution` for solution setup, `power-pages` `/plan-alm` and `/setup-pipeline` for Power Pages sites.
