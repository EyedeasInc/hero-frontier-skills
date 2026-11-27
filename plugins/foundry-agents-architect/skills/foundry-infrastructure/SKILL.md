---
name: foundry-infrastructure
description: "Design the Microsoft Foundry infrastructure for an AI app or agent: Foundry resource and project layout per environment, basic or standard agent setup with your own Storage, Foundry IQ and Cosmos DB, network isolation (public, private endpoint, BYO virtual network injection or managed virtual network) for inbound and agent egress, keyless authentication with managed identity and Entra ID, least-privilege RBAC with the renamed Foundry roles and agent-scope assignments, agent identity and on-behalf-of access to tools, customer-managed keys, and infrastructure as code. WHEN: Foundry project setup, private networking, VNet injection, managed virtual network, private endpoint, network isolation for agents, keyless auth, managed identity, disable local auth, RBAC for Foundry, Foundry User role, Foundry Agent Consumer, agent identity, standard agent setup, Bicep or Terraform for Foundry."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Foundry infrastructure

Design where the solution runs and who and what can reach it. Read C1 to C3 of the assessment first. Network isolation and the agent setup type are chosen when the Foundry resource is created, so settle them before anyone provisions anything.

Ground every statement in Learn and record the URL and date. `../../references/foundry-facts.md` has the starting facts.

## 1. Resource and project layout

- One Foundry resource per environment (dev, test, prod) is the usual pattern, with projects inside it per application or team. Projects share the resource's model deployments and network settings, so put workloads with different residency or isolation needs in different resources.
- Decide where model deployments live. Agents that call deployments in another Foundry resource bill those calls to that resource, which breaks per-agent cost views (https://learn.microsoft.com/azure/foundry/how-to/view-subscription-costs).
- Classic hub-based projects and classic agents are on a retirement path (classic agents retire March 31, 2027). New work uses Foundry projects and the new Agent Service.

## 2. Agent setup type

| Setup | Agent data (conversations, files, vector stores) | When |
|---|---|---|
| Basic | Platform-managed | Prototypes, fastest start |
| Standard with public networking | Your own Storage, Foundry IQ and Cosmos DB | Data must stay in your tenant; customer-managed keys |
| Standard with private networking | Your own resources, inside your virtual network | Full isolation and no public egress |

Source: https://learn.microsoft.com/azure/foundry/agents/environment-setup

## 3. Network isolation: two decisions

Decide egress first, because it determines isolation and the inbound options (https://learn.microsoft.com/azure/foundry/agents/concepts/networking-options):

| Goal | Option | Template (foundry-samples) |
|---|---|---|
| Fastest working agent, no isolation | Public, platform-managed data | quickstart |
| Data in your resources, no isolation | Public, standard setup | `41-standard-agent-setup` |
| Restrict callers, public egress acceptable | Private endpoint only | `10-private-network-basic` |
| Full isolation, you control the network, your own data resources | BYO virtual network, standard setup | `15-private-network-standard-agent-setup` |
| Full isolation, platform-managed data | BYO virtual network, basic | `11-private-network-basic-vnet` |
| Full isolation without managing IP ranges, or overlapping IP space | Managed virtual network | `18-managed-virtual-network` |

Rules to state:
- **A private endpoint secures inbound only.** Agent egress needs virtual network injection or a managed virtual network. Practitioners report designs that assumed otherwise (rgarofalo, credited).
- BYO virtual network injection needs a subnet delegated to `Microsoft.App/environments`, /27 or larger, set at creation. Private endpoints to your Storage, Foundry IQ and Cosmos DB are not created for you.
- Managed virtual network has outbound modes (allow internet outbound, allow only approved outbound, disabled) that cannot be relaxed later, and is available only in listed regions. The Foundry resource's managed identity needs rights to approve managed private endpoints (the Azure AI Enterprise Network Connection Approver role is Microsoft's shortcut). https://learn.microsoft.com/azure/foundry/how-to/managed-virtual-network
- Private DNS: every required zone must be linked to the virtual network, or traffic can silently go public. Test from inside and outside the network.
- Toolboxes and tools behind a virtual network have their own setup: https://learn.microsoft.com/azure/foundry/agents/how-to/tools/toolbox-network-isolation
- Hosted agents also support network egress controls in guardrails (see `responsible-ai-controls`).

## 4. Keyless authentication

- Applications and agents call Foundry with Microsoft Entra ID: managed identity in Azure, workload identity federation in CI/CD. Prefer `ManagedIdentityCredential` in production over `DefaultAzureCredential`, which Learn notes can probe unintended credentials.
- Plan to disable local (key) authentication on the Foundry resource once every client uses Entra ID, and enforce it with Azure Policy where the customer has a policy owner. Confirm the property name and policy definition on Learn before writing it into a brief.
- Downstream credentials for tools live on project connections, not in agent code. For delegated user access, use toolbox connections with OAuth identity passthrough; OpenAPI tools do not support passthrough. https://learn.microsoft.com/azure/foundry/agents/how-to/tools/tool-authentication

## 5. RBAC

Use the Foundry roles (renamed; role IDs unchanged, so scripts should use the GUID). https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry

| Principal | Role | Scope |
|---|---|---|
| Developers building agents | Foundry User | Project or resource |
| Project managed identity | Foundry User | Foundry resource |
| Apps or users that only call agents | Foundry Agent Consumer | Project or a single agent (assign agent scope with Azure CLI) |
| Project leads who publish agents and grant Foundry User | Foundry Project Manager | Project |
| Platform team managing resources and models | Foundry Account Owner | Resource |
| CI/CD identity for hosted agent code deployment | Foundry User plus Contributor on the project (container deployment needs more) | Project |
| Quota viewers | Cognitive Services Usages Reader | Subscription |

Do not use Cognitive Services roles (other than Usages Reader) or Azure AI Developer for Foundry projects. Viewing cost in the portal needs Cost Management Reader, which Foundry roles do not include. Note that a principal with agent write permission can invoke model deployments through the project Responses endpoint.

## 6. Agent identity

Each published or hosted agent can have its own Entra identity. Grant that identity only the roles its tools need, and re-grant after publishing, because development permissions do not carry over. For custom agents that need Entra Agent ID blueprints or token exchange, Microsoft's `entra-agent-id` skill builds it. https://learn.microsoft.com/azure/foundry/agents/concepts/agent-identity

## 7. Infrastructure as code

Use the Bicep or Terraform templates in microsoft-foundry/foundry-samples, or azd with `azd ai agent init` for hosted agents. Keep network, identity and data resources in the platform team's pipeline and agent versions in the app team's pipeline (see `observability-and-operations`).

## Output

An infrastructure section with: resource and project map per environment, setup type, egress and inbound choice with template, DNS zones, identity and role table, keyless plan, and open items. Write an ADR for network isolation (load-bearing). Hand the build to Microsoft's `microsoft-foundry` skill: `project/create` or `private-network`, then `rbac`.
