# Licensing facts for Microsoft 365 Copilot and agents

Checked against Microsoft Learn on 2026-11-27. US list prices before discounts. The calculator's copy is `skills/copilot-credits-estimate/scripts/pricing.json`; the file wins if the two ever disagree. For Power Apps, Power Automate and Dataverse capacity, use the `power-platform-architect` plugin.

Microsoft's licensing pages now often say "Microsoft Copilot" where older pages say "Microsoft 365 Copilot", and they label the paid tier "(Premium)" and Copilot Chat "(Basic)". This plugin says Microsoft 365 Copilot for the per-user license and Copilot Chat for the included experience.

## What Microsoft publishes, and what it does not

| Item | Published price | Source |
|---|---|---|
| Copilot Credit, pay-as-you-go (Copilot Studio meter, also used for Copilot Chat and SharePoint agents) | $0.01 per credit | [Pay-as-you-go meters](https://learn.microsoft.com/power-platform/admin/pay-as-you-go-meters), [Copilot pay-as-you-go meters](https://learn.microsoft.com/copilot/plan/pay-as-you-go-meters) |
| Copilot Studio capacity pack | 25,000 credits per pack per month; $200 per pack per month (US list price on the [Copilot Studio pricing page](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio), checked 2026-11-27; a quote overrides it) | [Capacity packs for Copilot Chat](https://learn.microsoft.com/copilot/implement/copilot-capacity-packs) |
| Copilot Credit prepurchase plan (Copilot Credit Commit Units, one year, bought in the Azure portal) | No price on Learn | [Standard harness licensing](https://learn.microsoft.com/microsoft-copilot-studio/billing-licensing) |
| Microsoft 365 Copilot per-user license (add-on, or included in Microsoft 365 E7) | No price on Learn. US list prices on Microsoft's pricing pages, checked 2026-11-27: $30 per user per month paid yearly for enterprise ([enterprise pricing](https://www.microsoft.com/en-us/copilot/pricing/enterprise)); Microsoft 365 Copilot Business $21 per user per month paid yearly, with a first year promotion at $18 on annual commitments through December 31, 2026 ([business pricing](https://www.microsoft.com/en-us/copilot/pricing/business)). A quote overrides them | [License options](https://learn.microsoft.com/copilot/plan/copilot-license-options) |
| Microsoft 365 Business Standard with Copilot / Business Premium with Copilot | $23.50 / $32 per user per month, annual, up to 300 users | [Partner Center, July 2026](https://learn.microsoft.com/partner-center/announcements/2026-july) |
| Windows 365 for Agents (Cloud PCs used by computer use in Copilot Studio), US | $0.40 per hour pay-as-you-go; $5 per always-available Cloud PC per month | [Windows 365 for Agents pricing](https://learn.microsoft.com/windows-365/agents/pricing-paygo-always-available) |

Everything without a published price comes from the customer's quote. The calculator marks those lines "price from quote" and never fills them.

## Copilot Credit rates for the standard harness

From [Billing rates and management](https://learn.microsoft.com/microsoft-copilot-studio/requirements-messages-management):

| Feature | Credits |
|---|---|
| Classic answer | 1 |
| Generative answer | 2 |
| Agent action (includes triggers, deep reasoning, topic transitions, and computer use steps) | 5 |
| Tenant graph grounding for messages | 10 |
| Agent flow actions | 13 per 100 actions (each trigger execution counts as one action, including failed polling evaluations) |
| Text and generative AI tools, basic | 1 per 10 responses |
| Text and generative AI tools, standard | 15 per 10 responses |
| Text and generative AI tools, premium (reasoning models) | 10 per 1,000 tokens |
| Content processing tools | 8 per page |
| Voice: Classic Voice / GenAI Voice / Premium GenAI Voice | 10 / 35 / 75 per minute (core activity included) |

Computer use: each step is 5 credits on a standard model and 15 on a premium model ([computer use licensing](https://learn.microsoft.com/microsoft-copilot-studio/computer-use#licensing)). A reasoning model adds the premium token meter on top of the feature rate.

## Who pays for what

- **Microsoft 365 Copilot licensed users, interactive, own identity.** Employee-facing use of standard harness agents in Copilot Chat, Teams or SharePoint is not charged when the agent runs as the licensed user. It shows as non-billed credits. Agent flows are included only when triggered by **When an agent calls the flow** during that user's interaction.
- **Autonomous runs are always billed.** Event triggers, flow-started agents and agent flows with other triggers consume credits at the standard rate even if every user holds Microsoft 365 Copilot.
- **Not included in the license:** computer use, and anything on the Microsoft Copilot harness (the inclusion does not apply to that harness).
- **Copilot Chat users without the license.** Declarative agents grounded in instructions and public web are included. Agents grounded in SharePoint, Copilot connectors, embedded files or Dataverse need usage-based billing (pay-as-you-go agents are off by default for Basic users). Email, people, Teams messages and meetings as knowledge need the license; metering alone does not unlock them ([agent capabilities and licensing](https://learn.microsoft.com/plugins/prerequisites#agent-capabilities-and-licensing-models)).
- **Usage-based billing is not supported** in GCC and GCC High, and agents grounded in shared tenant work data are not available in GCC, GCC High or DoD.
- **Work IQ API** use is independent of Microsoft 365 Copilot licensing and billed in Copilot Credits shared with other services. Licensed users get Work IQ in Microsoft experiences; custom and third-party agents are usage billed ([Work IQ overview](https://learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/)). Learn publishes no per-call rate: estimate with Microsoft's Copilot Credit Estimator and label it.
- **Microsoft Copilot harness and Customer Conversation harness** use usage-based billing: credits for model tokens, tools (including knowledge and MCP) and the harness itself, and billing starts while you build and test, not at publish ([usage-based billing](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/billing-credit-overview)). Learn shows ranges by task complexity, not unit rates.
- **Shared pool.** Copilot Cowork, Copilot Studio agents and the Work IQ API can draw from one tenant pool. Capacity allocated to Power Platform environments reduces what Microsoft 365 admin center services can use. Spending policies limit; they do not reserve ([cost considerations](https://learn.microsoft.com/plugins/cost-considerations)).

## Rules that catch people out

1. **Prepaid capacity is monthly and does not roll over.** Enforcement starts when the tenant reaches 125 percent of prepaid credits. Link a pay-as-you-go billing policy as overflow for agents that must not stop.
2. **Agent flow enforcement blocks new agent flow runs only;** the agent keeps answering. Power Automate cloud flows use Power Automate licensing, not credits.
3. **Test chat is free** for the agent's own activity on the standard harness. Evaluations and AI review steps consume credits.
4. **Makers need access too.** A Copilot Studio user license (free, needs a tenant prepaid pack), the **Copilot Studio authors** setting for pay-as-you-go, a Microsoft 365 Copilot license (which lets makers build on the Microsoft Copilot harness), or a trial (cannot publish).
5. **Copilot Studio for Microsoft Teams plan** (in some Microsoft 365 subscriptions) has no generative orchestration, no Power Platform connectors and publishes only to Teams.
6. **Bring-your-own-model** configurations, including Azure Foundry models, are billed separately from these rates.
7. **One agent, every user's requirements.** Users can open a declarative agent only if they meet the requirements of every capability it uses.
8. **Contracts decide edge cases.** Point to the [Copilot Studio Licensing Guide](https://go.microsoft.com/fwlink/?linkid=2320995) and the [Copilot Credits Guide](https://go.microsoft.com/fwlink/?linkid=2368800), and record an open item for the customer's licensing partner.
