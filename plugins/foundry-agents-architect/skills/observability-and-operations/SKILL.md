---
name: observability-and-operations
description: "Design observability, operations and CI/CD for a Foundry app or agent: tracing with OpenTelemetry and Application Insights (server-side traces for prompt agents, hosted agents and workflows; client-side tracing; external agents), the Agent Monitoring Dashboard (token usage, latency, run success, evaluation and red teaming results), alerts, audit logging of tool calls and approvals, cost views and cost controls, model and index health, incident runbooks, and CI/CD for Foundry with azd, GitHub Actions or Azure DevOps, evaluation gates and gradual production rollout of hosted agent versions. WHEN: tracing, observability, monitor the agent, token analytics, latency breakdown, Application Insights, alerts, audit log, agent operations, runbook, CI/CD for Foundry, GitHub Actions for agents, azd pipeline config, deploy agent to production, rollback agent version."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Observability, operations and CI/CD

Design how the team sees what the solution does, controls what it costs, and ships changes safely. Read D3 (audit), C4 (availability) and E2 (environments) first.

## 1. Tracing

- Connect an Application Insights resource to each Foundry project (several projects can share one). Foundry then records **server-side traces** for prompt agents, hosted agents and workflows without code changes, kept for 90 days in the portal. https://learn.microsoft.com/azure/foundry/observability/how-to/trace-agent-setup
- Add **client-side tracing** with OpenTelemetry and the Azure SDK when your app's own spans (retrieval, business logic) must appear in the same trace. Include the agent reference in Responses calls so traces correlate to the agent.
- Agents running outside Foundry can be registered as external agents and send OpenTelemetry traces that follow the generative AI semantic conventions, so they appear in Foundry and can be evaluated. https://learn.microsoft.com/azure/foundry/control-plane/register-custom-agent
- Decide what content traces may hold. Prompts and responses can contain personal data: set retention, restrict Log Analytics access, and use protected tables where needed (readers then need Privileged Monitoring Data Reader).

## 2. Monitoring and alerts

The Agent Monitoring Dashboard shows token usage, latency, run success rate, evaluation scores and red teaming results, and hosts recurring evaluations, scheduled red teaming (preview) and evaluation alerts (preview). https://learn.microsoft.com/azure/foundry/observability/how-to/how-to-monitor-agents-dashboard

Define alerts with owners for: run success rate below target, latency above target, token usage spikes, 429 throttling against quota, guardrail block rate changes, evaluation score drops, red team findings, ingestion failures and index freshness for Foundry IQ.

## 3. Audit

For each tool call and approval, log who or what acted (user, agent identity), the tool, arguments, result status and the approver. Keep provenance for retrieved content (source and citation) with the response. Agree retention with the governance owner; depth on AI governance policy goes to an AI governance architect by role.

## 4. Cost operations

- The Foundry portal shows cost by subscription, project, agent and model deployment, 8 to 24 hours after usage. During preview, agent cost covers model calls only; tools, hosted agent compute and dependent resources appear only in Azure Cost Management. Provisioned throughput reservations do not appear on Foundry cost pages. https://learn.microsoft.com/azure/foundry/how-to/view-subscription-costs
- Cost controls (preview) can alert or block; Azure budgets alert but do not block. Choose per environment.
- Viewing cost needs Cost Management Reader; Foundry roles do not include it.

## 5. Operations runbook

Write: how to stop an agent (disable routine, revoke identity roles, route traffic to the previous version), how to roll back a model upgrade, how to handle a content incident (who reviews blocked content, who tells users), quota exhaustion steps, model retirement notices, and key contacts. For hosted agents, include session management (stop idle sessions, idle timeout) because idle sessions bill until suspended.

## 6. CI/CD for Foundry

Separate the **platform pipeline** (Foundry resource, networking, identities, data resources) from the **application pipeline** (agent definitions, hosted agent code, toolbox versions, evaluation gates).

- Hosted agents: `azd ai agent init`, `azd provision`, `azd deploy`; `azd pipeline config` generates GitHub Actions or Azure Pipelines with OIDC. The CI identity needs Foundry User and Contributor on the project for code deployment; container deployment needs more. Install the azd Foundry extensions on the runner. https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli
- Prompt agents: keep the definition in source control (SDK, REST or `azd` with `azure.yaml`) and create a new agent version per release.
- Promote the same commit through development, test and production with environment protection rules or approvals, and roll out a new hosted agent version gradually, routing traffic back if a problem appears. https://learn.microsoft.com/azure/foundry/agents/how-to/deploy-hosted-agent-production
- Gate each stage on the evaluation plan (ai-agent-evals GitHub Action, preview) and a smoke test.
- Practitioner tips for azd in GitHub Actions (Ronald Bosma, credited): let azd reuse the Azure CLI OIDC session, keep client, tenant and subscription IDs in secrets, give each pull request its own azd environment, validate templates and run tests before provisioning, pass azd outputs between jobs, and tear down test environments with purge.
- Serialize production deployments across all tools that write the same agent.

## Output

An operations section with: tracing design and data handling, dashboard and alert table with owners, audit fields and retention, cost views and controls, runbook outline, CI/CD pipeline stages and identities, open items. Build work goes to Microsoft's `microsoft-foundry` skill (`trace`, `troubleshoot`, `insights`, `cicd`, `observe`) and `azure-observability`.
