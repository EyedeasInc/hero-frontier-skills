---
name: environment-strategy
description: "Design a Power Platform environment strategy: what the default environment is for, environment routing to personal developer environments, environment groups and rules, managed environments and their licensing impact, environment types (production, sandbox, developer, trial), regions and data residency, and the development, test and production chain per solution. Grounded in Microsoft's tenant environment strategy guidance. WHEN: environment strategy, how many environments, dev test prod, default environment, environment routing, environment groups, managed environments, where should makers build, sandbox vs production, region for environments, tenant governance zones."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Environment strategy

An environment strategy answers three questions: where do people build, where do things run, and which rules apply in each place. Microsoft's guidance is the baseline: [Develop a tenant environment strategy](https://learn.microsoft.com/power-platform/guidance/adoption/environment-strategy). Read it, or search it with the Microsoft Learn MCP tools, before you recommend anything that contradicts it.

## Inputs

From the assessment: tenants (C2), regions and residency (C2, D1), who builds (D2), existing estate and default environment use (C1, D3), and the licensing model (C1). If the current estate is unknown, ask the admin to export the environment list from the Power Platform admin center or check **Inventory**, rather than guessing.

## Baseline design

Recommend these unless the assessment gives a reason not to, and record the reason if you deviate.

1. **Move makers out of the default environment.** Turn on [environment routing](https://learn.microsoft.com/power-platform/admin/default-environment-routing) so makers land in their own developer environment, and point routing at an environment group so those environments are governed from the start. Routed developer environments are managed, and Microsoft preconfigures sharing limits (five individuals, no security groups), solution checker on Warn and usage insights.
2. **Keep the default environment for personal productivity only.** Apply a restrictive data policy there (see `governance-dlp`) following [Secure the default environment](https://learn.microsoft.com/power-platform/guidance/adoption/secure-default-environment).
3. **Give every solution that matters its own chain.** At minimum development, test and production; Microsoft recommends at least three ([environment strategy for ALM](https://learn.microsoft.com/power-platform/alm/environment-strategy-alm)). Use sandbox environments for development and test, production for production. Add UAT or a build environment when the release process needs it.
4. **Group environments by purpose and apply rules to groups.** Typical groups: personal developer environments, team or departmental solutions, enterprise solutions. [Environment groups](https://learn.microsoft.com/power-platform/admin/environment-groups) let you set sharing limits, solution checker enforcement, AI feature settings and backup retention once for many environments.
5. **Place environments in the region the data must stay in.** Confirm data residency requirements before creating production environments. Moving an environment to another region later is a [geo-to-geo migration](https://learn.microsoft.com/power-platform/admin/geo-to-geo-migrations): Microsoft describes support as limited, it goes through your account team or support, takes days, and is not available for default, developer or trial environments.
6. **Separate tenants only when the business requires it.** Pipelines in Power Platform and Git integration do not cross tenants, so a separate test tenant means Azure DevOps or GitHub Actions for promotion (see `alm-strategy`).

## The managed environment decision

Managed environments unlock environment groups, sharing limits, data policy visibility, pipelines, solution checker enforcement, IP firewall, customer managed keys and more ([overview](https://learn.microsoft.com/power-platform/admin/managed-environment-overview)). They also change licensing: **every active user in a managed environment needs a qualifying premium license or meter, even for standard apps, and from February 2027 unlicensed users cannot open apps there** ([managed environments licensing](https://learn.microsoft.com/power-platform/admin/managed-environment-licensing)).

Microsoft's own guidance points two ways here, so make the trade-off explicit:

- The [default environment guidance](https://learn.microsoft.com/power-platform/guidance/adoption/secure-default-environment) recommends managed environment features for security and governance.
- The licensing page means that making the default environment managed requires every active user there to hold a premium license.

Recommend managed environments for every environment that hosts premium solutions (where users are licensed anyway). For the default environment, present both options with the license count from `estimate-licensing`, and let the customer decide. Record the decision with an ADR.

## Environment types, briefly

| Type | Use for | Note |
|---|---|---|
| Default | Personal productivity with Microsoft 365 data | Everyone in the tenant can make there; cannot be deleted |
| Developer | One maker's own build space | Created by routing or by makers; managed when routed. Unmanaged developer environments are being suspended from December 15, 2026 |
| Sandbox | Development, test, UAT, training | Can be copied, reset and restored |
| Production | Live solutions | Backups and full support |
| Trial | Short evaluations | Expires; never for real data |

Confirm current behavior on the [environments overview](https://learn.microsoft.com/power-platform/admin/environments-overview) before you rely on a detail.

## Output

Add an **Environment strategy** section to the assessment or architecture file:

1. A table of environment groups: purpose, environments in it, managed or not, region, rules applied, data policy.
2. The chain for each solution in scope: environment names (use placeholders such as `contoso-fieldservice-dev`), type, owner, who may deploy.
3. Routing configuration: on or off, which makers, which group.
4. The default environment decision with its license impact and the ADR reference.
5. Open items, for example "confirm residency requirement with the data protection officer".

Hand the ALM details to `alm-strategy` and the data policies to `governance-dlp`.
