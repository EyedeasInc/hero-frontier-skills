---
name: responsible-ai-controls
description: "Design responsible AI and security controls for a Foundry app or agent: guardrails and controls at the four intervention points (user input, tool call, tool response, output), content safety severity levels, Prompt Shields for user prompt and indirect (document) attacks, Spotlighting, PII and protected material controls, task adherence, network egress controls for hosted agents, prompt injection defenses for MCP and retrieved content including text embedded in images, tool access limits and approvals, and the evidence a governance owner needs. Hands policy depth to an AI governance architect by role. WHEN: guardrails, content filters, content safety, prompt injection, jailbreak, indirect prompt injection, XPIA, Prompt Shields, spotlighting, PII redaction, protected material, responsible AI, safety controls for agents, egress control, AI security."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Responsible AI controls

Design the controls that keep the solution within its intended use. Read D1 (risks and harms), B3 and B4 (actions and autonomy) first. This skill designs technical controls; AI policy, risk acceptance and regulatory mapping go to an AI governance architect by role. Record who that is in the assessment.

Agent guardrails are preview. Check status on https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview before you commit a control.

## 1. Threat and harm inventory

From D1, list for each harm: who is affected, how it could happen (user input, retrieved content, tool result, model output, autonomous action), severity, and the control that addresses it. Include indirect prompt injection whenever the agent reads emails, web pages, uploaded files, MCP tool output or images with embedded text.

## 2. Guardrails at intervention points

A guardrail is a named set of controls; each control is a risk, an intervention point and an action. An agent's guardrail overrides its model's guardrail. https://learn.microsoft.com/azure/foundry/guardrails/intervention-points

| Intervention point | Typical controls |
|---|---|
| User input | Hate, sexual, self-harm, violence; user prompt attacks (Prompt Shields, on by default); PII |
| Tool call (preview, agents) | Harm categories on the data the agent is about to send; PII leaving the boundary |
| Tool response (preview, agents) | Indirect attacks (document attack detection); harm categories |
| Output | Harm categories; protected material for text and code; PII; task adherence (preview) |

Rules to state:
- Tool call and tool response controls take effect only for tools that support moderation (Foundry IQ, Azure Functions, OpenAPI, SharePoint grounding, Fabric data agent, Bing grounding and custom search, browser automation). For other tools, including most MCP servers, add your own checks in the runtime or toolbox and say so.
- Document attack detection is **off by default**; turn it on for any agent that reads untrusted content.
- **Spotlighting** (preview) marks documents as lower trust but works only with Chat Completions, raises token count and can make responses mention encoding. It is not available for agents.
- Each intervention point adds about 50 to 100 ms; start with the essential controls for high-throughput paths and measure.
- Microsoft Default guardrails cannot be edited; create custom guardrails. Groundedness detection (preview) in Azure OpenAI retires April 30, 2027; plan groundedness checks through evaluators instead.
- Prompt Shields are trained mainly on English; evaluate them in every language you support.

## 3. Prompt injection defenses beyond filters

- Limit tools: MCP `allowed_tools` as a non-empty list, least-privilege agent identity, no admin keys.
- Treat tool descriptions and results from remote MCP servers as untrusted input; review a server again when its operator or tools change.
- Require human approval for irreversible or external actions, enforced by the runtime (see `agent-design`).
- Keep the system prompt out of documents and user content, and do not put secrets in instructions.
- For multimodal input, scan images for embedded instructions (Content Understanding or OCR before the model, plus document attack detection) and test it in red teaming.

## 4. Network egress controls

Hosted agents support network egress controls in the same guardrail (generally available, except Transform rules in preview); prompt agents on the Copilot harness (preview) support them too. Use an allow list of destinations for agents that browse or call external APIs. https://learn.microsoft.com/azure/foundry/agents/how-to/add-hosted-agent-guardrails

## 5. Data protection

- PII control (preview) for redaction or blocking where personal data must not reach the model or leave in outputs.
- Memory: exclude sensitive categories with `user_profile_details`, set TTL, honor forget requests.
- Retention of traces and conversations agreed with the governance owner.

## 6. Evidence

The governance owner needs: the harm inventory, guardrail configuration per agent and deployment, red teaming results with Attack Success Rate by category, evaluation results for safety evaluators, approval logs, and the incident runbook. Map controls to the Microsoft cloud security benchmark AI controls where the customer uses it (for example AI-7, continuous AI red teaming). https://learn.microsoft.com/security/benchmark/azure/mcsb-v2-artificial-intelligence-security

## Output

A controls section with: harm inventory, guardrail table per agent and deployment, injection defenses, egress allow list, data protection settings, evidence list, owner of AI governance, open items. Red teaming scope goes into `evaluation-plan`. Build work goes to Microsoft's `microsoft-foundry` skill, and for an API Management AI gateway in front of models, the `azure-aigateway` skill.
