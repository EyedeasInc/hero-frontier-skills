# Licensing facts for AI governance

Checked 2026-11-27. Only prices that Microsoft publishes are used; everything else needs the customer's quote. The calculator (`skills/estimate-licensing/scripts/calc_licensing.py`) reads `pricing.json`, which records each figure with its source URL.

## Published prices (US list, annual commitment, paid yearly)

| Item | Price | Source |
|---|---|---|
| Microsoft Agent 365 | $15.00 user/month | [Agent 365 plans and pricing](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing) |
| Microsoft 365 E7 (includes Agent 365, Microsoft 365 E5, Microsoft Copilot, Entra Suite) | $99.00 user/month | Same page |
| Microsoft 365 E7 (No Teams) | $90.45 user/month | Same page |
| Microsoft 365 Copilot (enterprise add-on) | $30.00 user/month | [Microsoft 365 Copilot enterprise pricing](https://www.microsoft.com/en-us/copilot/pricing/enterprise) (same figure as the other plugins in this marketplace) |
| Copilot Credit, pay-as-you-go | $0.01 per credit | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters) (same figure as the other plugins in this marketplace) |

## Quote needed

Microsoft 365 E3 and E5, Entra ID P1 and P2, Entra Suite, Purview Suite, Defender Suite, SharePoint Advanced Management standalone, Purview pay-as-you-go meters (Azure pricing page, usage based), Defender for AI Services and Defender CSPM (Azure pricing page, usage based), Security Copilot SCUs, and any enterprise agreement price. The calculator keeps these at `null` and asks for `--price key=value`.

## Rules that change the bill

1. **Agent 365 is licensed per user, not per agent** at general availability. All agents managed or owned by a licensed user are covered by that user's Agent 365 or Microsoft 365 E7 license; agents do not need their own license ([Frontier FAQ](https://learn.microsoft.com/microsoft-agent-365/frontier)). In the Frontier preview, licenses were per agent instance: do not carry that model into a GA estimate.
2. **Who needs it.** At least one licensed user enables Agent 365 in the tenant ([overview](https://learn.microsoft.com/microsoft-agent-365/overview)). Microsoft's pricing FAQ recommends a license for all users who interact with, own, manage or sponsor Agent 365 managed agents. Entra says extending Entra security features to agents requires an Agent 365 license for each user ([Entra licensing](https://learn.microsoft.com/entra/fundamentals/licensing)). Count users by role, and record the count as a customer decision, not an assumption.
3. **Eligible base.** Agent 365 is an add-on to Microsoft E5/A5/Business Premium (or Defender Suite plus Purview Suite) and is included in Microsoft 365 E7 ([Entra licensing](https://learn.microsoft.com/entra/fundamentals/licensing)). Learn says it works best with E5. Conditional Access for agents also needs Entra ID P1 (P2 for risk based policies).
4. **Core versus premium.** Registry, admin actions, tools control, basic Microsoft agent usage insights, audit and eDiscovery of agent interactions are core capabilities with a Microsoft cloud subscription. Third-party agent insights, Agent Map, access packages for agents, management rules, policy templates, DLP and labels for agents, insider risk for agents, Defender agent threat protection and Conditional Access for agents are premium (Agent 365). See `control-map.md`.
5. **July 1, 2026 change.** Agent security for Copilot Studio and Foundry agents in Defender moved from Defender for Cloud Apps and Defender for Cloud licenses to Agent 365. A tenant without an eligible license lost those capabilities ([transition](https://learn.microsoft.com/defender-xdr/security-for-ai/transition-agent-security-to-agent-365)).
6. **DLP for Copilot.** Blocking labeled files and emails needs E5 class licensing; blocking sensitive prompts is available to all Copilot and Copilot Chat users ([Purview service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description)).
7. **SharePoint Advanced Management** features for oversharing (Restricted Content Discovery, data access governance reports, site access reviews) are included with Microsoft 365 Copilot licenses ([SAM in Copilot](https://learn.microsoft.com/sharepoint/sharepoint-advanced-management-features-copilot-license)). The sensitivity labels report also needs E5 or G5.
8. **Pay-as-you-go meters.** Purview protection for non-Microsoft 365 AI interactions, network data security and eDiscovery storage of non-Microsoft 365 AI data are Azure metered ([billing models](https://learn.microsoft.com/purview/purview-billing-models)). Defender for AI Services is Azure metered with a 30 day trial capped at 75 billion tokens.
9. **Trials.** Admin-led Agent 365 trials cover 25 seats for 30 days ([transition](https://learn.microsoft.com/defender-xdr/security-for-ai/transition-agent-security-to-agent-365)). The Frontier program is not for product evaluations and has no SLA ([Frontier](https://learn.microsoft.com/microsoft-agent-365/frontier)).
10. **Security Copilot agents** (for example the Conditional Access Optimization Agent) need at least one provisioned SCU, billed monthly even when unused.

Every estimate carries: "List prices exclude enterprise agreements, education, nonprofit, government and negotiated discounts. Confirm with your Microsoft licensing partner before you budget."
