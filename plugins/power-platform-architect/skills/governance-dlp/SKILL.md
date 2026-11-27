---
name: governance-dlp
description: "Design Power Platform governance: data policies (DLP) with Business, Non-business and Blocked connector groups, custom connector URL rules, advanced connector policies (default deny allowlists), tenant versus environment policies, the default environment policy, managed environment controls (sharing limits, solution checker, IP firewall, customer managed keys), AI feature switches, and the CoE operating model now that the CoE Starter Kit is no longer maintained and its core scenarios live in the admin center (Inventory, Usage, Monitor, Actions). WHEN: DLP policy, data loss prevention, connector policy, block HTTP connector, advanced connector policies, governance plan, CoE, Center of Excellence, CoE Starter Kit, secure the default environment, sharing limits, govern makers, Power Platform admin, agent governance."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Governance and data policies

Governance should make the safe path the easy one: makers can build quickly where risk is low, and the controls tighten as data sensitivity and audience grow. Microsoft's baseline: [data policy strategy](https://learn.microsoft.com/power-platform/guidance/adoption/dlp-strategy), [secure the default environment](https://learn.microsoft.com/power-platform/guidance/adoption/secure-default-environment) and [managed environments](https://learn.microsoft.com/power-platform/admin/managed-environment-overview).

## Inputs

From the assessment: existing data policies and compliance needs (D1), governance capacity and maker policy (D3), connectors chosen in `select-components`, and environment groups from `environment-strategy`. If the customer has policies today, get them exported (Power Platform admin center or PowerShell) instead of assuming.

## Data policies: facts to design with

- No data policy exists until someone creates one. Policies apply at tenant or environment level, never per user. An environment policy cannot loosen a tenant policy, and when several apply the most restrictive combination wins.
- Connectors sit in exactly one group: **Business**, **Non-business** or **Blocked**. An app or flow can combine connectors from one group only. The names are just labels; the grouping is what matters.
- Microsoft-owned standard connectors and a few core connectors cannot be blocked. Keep **Non-business** as the default group for new connectors, as Microsoft recommends, and classify new ones after review.
- **HTTP connectors** can be classified. Child flows depend on the HTTP connector internally, so blocking it in an environment can break child flows; blocking HTTP also blocks Copilot Studio HTTP nodes.
- **Custom connectors** are classified by name in environment policies and by host URL pattern in tenant policies, with an ordered allow and deny list ending in a `*` rule.
- Policies are enforced at design time and run time: makers see an error, and a non-compliant flow is suspended until fixed. Plan a support path before you tighten a policy on an environment with live assets.

Sources: [data policy strategy](https://learn.microsoft.com/power-platform/guidance/adoption/dlp-strategy), [connector classification](https://learn.microsoft.com/power-platform/admin/dlp-connector-classification), [impact on apps and flows](https://learn.microsoft.com/power-platform/admin/dlp-impact-policies-apps-flows).

### Advanced connector policies

[Advanced connector policies](https://learn.microsoft.com/power-platform/admin/advanced-connector-policies) replace the three groups with a default-deny allowlist, down to individual actions, applied per environment or environment group. They currently cover **certified connectors only**; custom and HTTP connectors still need classic data policies. Start in mixed mode (both evaluated, most restrictive wins) and move to ACP-only once migrated. Recommend ACP for high-sensitivity environment groups where a strict allowlist is worth the admin effort.

## Recommended baseline

1. **Tenant-wide policy** that blocks connectors the organization never allows, and keeps everything else in Non-business by default.
2. **Default environment policy:** following Microsoft's guidance, put unblockable connectors in Business, block every blockable connector, and block all custom connector URL patterns unless a specific internal API is approved.
3. **Per environment group policies** that open the connectors each solution needs, recorded against the requirement that needs them.
4. **Managed environment controls** on environments that host premium solutions: sharing limits, solution checker enforcement, usage insights, maker welcome content; IP firewall, customer managed keys and Lockbox where the assessment requires them. Remember the licensing rule: every active user of a managed environment needs a qualifying premium license (see `environment-strategy`).
5. **AI switches** set deliberately per environment group: AI prompts, preview and experimental models, external models (which also need allowing in the Microsoft 365 admin center), and cross-region data movement. A feature that works in development and fails in production is often one of these ([administer AI Builder](https://learn.microsoft.com/ai-builder/administer)).

## Operating model

- The CoE Starter Kit is **no longer actively maintained**; Microsoft maps its core scenarios to the Power Platform admin center: **Inventory** for apps, flows and agents, **Usage** for adoption, **Monitor** for operational health, and **Actions** for recommendations ([transition note](https://learn.microsoft.com/power-platform/guidance/coe/starter-kit)). Recommend those first; use the kit only for gaps the customer accepts supporting themselves.
- Microsoft's `powercat-governance` plugin provides governance reports (for example the developer environment deprecation report); hand off to it for tenant analysis.
- Give every app, flow and agent an owner, and a process to retire what nobody owns. For agents across Microsoft 365, Microsoft positions Agent 365 for registry and lifecycle governance ([AI agent adoption strategy](https://learn.microsoft.com/azure/cloud-adoption-framework/ai-agents/technology-solutions-plan-strategy)). Agent 365, agent identity, Purview and responsible AI depth go to `ai-governance-architect`.
- Scale the controls to each solution's risk rather than applying one rule set to everything. Tomas Prokop's lessons from governance strategy projects describe this as bi-modal IT: fast lanes for low risk makers, oversight for critical systems, and executive buy-in for the model before the controls arrive.
- Write down who approves a new connector, a new environment and a production deployment, and how long it takes. Governance that blocks without a path pushes makers to shadow IT.

## Output

Add a **Governance** section to the architecture file:

1. Data policy table: policy name, scope (tenant, environment, group), Business connectors, Blocked connectors, custom connector rules, owner.
2. Managed environment settings per environment group.
3. AI feature settings per environment group.
4. Operating model: roles, approval paths, admin center tools used, review cadence.
5. Conflicts found: any connector the design needs that a current policy blocks, with the decision needed. Record each as an open item or ADR.

Do not change policies yourself. This skill designs them; an admin applies them in the Power Platform admin center.
