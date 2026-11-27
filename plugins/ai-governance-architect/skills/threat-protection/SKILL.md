---
name: threat-protection
description: "Design threat protection for AI agents and AI workloads with Microsoft Defender: Security for AI in the Defender portal (agent discovery, posture, threat detection, real-time protection) now licensed through Microsoft Agent 365 since July 1, 2026, the single Security for AI Agents toggle, redefining real-time protection block rules, advanced hunting with AgentsInfo and BehaviorInfo, Copilot Studio real-time protection through Defender for Cloud Apps, Defender for AI Services for Foundry Models (Prompt Shields, jailbreak and data leakage alerts), AI security posture in Defender CSPM, prompt injection and tool misuse threat modeling, and SOC runbooks. WHEN: Defender for AI, AI threat protection, agent security alerts, prompt injection, jailbreak, real-time protection for agents, Security for AI, AIAgentsInfo, AgentsInfo, Defender for Cloud AI, Foundry security, SOC for agents, threat model an agent."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Threat protection for AI

Agents add new attack paths: prompt injection through grounding data, tool misuse, credential theft, data exfiltration through actions, and compromised sponsors. This AI skill designs detection and response for them. Facts and status: `../../references/control-map.md` section 5. The licensing changed on July 1, 2026; state it in every design.

## Inputs

Assessment D1, the inventory (which platforms), identity design (autonomous agents and tools), and the SOC's current tooling. Ask whether hunting queries or workbooks reference `AIAgentsInfo`.

## What changed on July 1, 2026

From Microsoft's [transition notice](https://learn.microsoft.com/defender-xdr/security-for-ai/transition-agent-security-to-agent-365):

- Agent discovery, posture, threat detection and real-time protection for **Copilot Studio** agents (previously Defender for Cloud Apps) and **Foundry** agents (previously Defender for Cloud CSPM and Defender for AI Services) require an Agent 365 license. Tenants without one lost them.
- Security for AI settings consolidated under one **Security for AI Agents** toggle; when it is off, everything is off.
- Agent 365 real-time protection rules set to **Block** stopped enforcing and must be redefined under **Settings** > **Security for AI** > **Policies & rules** > **Real-time protection**. Legacy rule alerts became behaviors in the `BehaviorInfo` table.
- Advanced hunting moves from `AIAgentsInfo` to `AgentsInfo`.
- Copilot Studio real-time protection through Defender for Cloud Apps is unchanged.
- Defender for AI Services still protects Foundry **Models** (for example Azure OpenAI); agent-level alerts moved to Agent 365 observability logs. Defender CSPM still discovers Foundry accounts and projects, but agent-level posture needs Agent 365.

If the customer's design predates this, list each affected capability and the action to restore it.

## Design steps

1. **Threat model each agent class** (use the risk-analyst agent for a structured pass): entry points (prompts, grounding data, email, documents, tools), assets (data, actions, credentials), abuse cases (indirect prompt injection, over-permissioned tools, exfiltration through connectors, impersonation of a sponsor), and the control that detects or prevents each.
2. **Turn on and scope**: confirm the **Security for AI Agents** toggle, Agent 365 licensing, and that agent observability logs are flowing (auto-enabled on license provisioning).
3. **Real-time protection**: define which tool invocations to block versus audit; start in audit, review behaviors, then block. Record each rule with owner and review date.
4. **Model workloads**: enable Defender for AI Services on subscriptions hosting Foundry Models (Owner or Contributor needed). It works with Azure AI Content Safety Prompt Shields; text tokens only. Plan the 30 day trial (capped at 75 billion tokens) and estimate cost with the Defender for Cloud cost calculator. AI model scanning is preview.
5. **Posture**: Defender CSPM AI security posture and attack paths for Azure AI resources; Agent 365 posture for agent misconfigurations and exposure.
6. **Identity signals**: ID Protection agent risk and Conditional Access block policies (see `agent-identity-and-access`); a policy for all agents at risk also limits damage from a compromised sponsor.
7. **Data signals**: Insider Risk Management agent template and **Risky AI usage** (see `observability-and-audit`), whose signals feed Defender XDR.
8. **SOC runbooks**: for each alert type, triage steps, who can block the agent (AI Administrator in the registry), who can disable the identity or blueprint (Entra), and who tells the sponsor. Update hunting queries to `AgentsInfo`.

## Output

A **Threat protection** section: threat model table per agent class, enabled capabilities with licenses, real-time protection rules (audit or block, owner), Defender for AI Services scope and cost basis (quote or calculator, never a guessed price), SOC runbook list, and the transition checklist if relevant.

This AI skill designs. A security administrator enables plans and rules in the Defender portal and Azure portal.
