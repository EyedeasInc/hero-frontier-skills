# Retail and consumer goods

Checked on 2026-11-27.

## Microsoft offerings today

- **Status of the retail industry cloud.** The retail page is no longer on the Microsoft Learn industry hub ([Microsoft industry documentation](https://learn.microsoft.com/industry/)), and retail data solutions are no longer listed among industry solutions in Fabric ([Industry solutions in Microsoft Fabric](https://learn.microsoft.com/industry/industry-data-solutions-fabric)). We found no dated retirement notice: confirm the status with the customer's Microsoft account team before naming Microsoft Cloud for Retail or retail data solutions in a recommendation.
- **Dynamics 365 Commerce agent templates**: Payment Reconciliation, Inventory Fulfillment, Store Monitoring and Adaptive Skills Policy agents; no GA or preview status is stated ([Commerce agent templates](https://learn.microsoft.com/dynamics365/guidance/agent-templates/commerce-agent-templates)).
- **Dynamics 365 Commerce MCP server (preview)** for agentic shopping and commerce tools ([Commerce MCP server](https://learn.microsoft.com/dynamics365/commerce/commerce-mcp)).
- **Store Operations Agent in Copilot Studio**: still covered by Microsoft Learn training ([Store operations agent training](https://learn.microsoft.com/training/paths/get-started-store-operations-copilot-studio/)); check current product status before recommending.

## Common AI agent scenarios Microsoft documents

- Payment settlement reconciliation with exception worklists and a person in the loop ([Payment reconciliation agent](https://learn.microsoft.com/dynamics365/guidance/agent-templates/payment-reconciliation-agent)).
- Point of sale fleet health monitoring, read only, surfaced in Teams ([Store monitoring agent](https://learn.microsoft.com/dynamics365/guidance/agent-templates/store-monitoring-agent)).
- Inventory availability and promise-to-deliver answers, then placing the order or transfer ([Commerce agent templates](https://learn.microsoft.com/dynamics365/guidance/agent-templates/commerce-agent-templates)).
- Policy-driven ERP playbooks such as credit holds, replenishment and invoice exceptions ([Adaptive skills policy agent](https://learn.microsoft.com/dynamics365/guidance/agent-templates/adaptive-skills-policy-agent)).
- Agentic shopping in Copilot Studio: product search, promotions, pay by link and order tracking ([Commerce MCP server](https://learn.microsoft.com/dynamics365/commerce/commerce-mcp)).
- Frontline store assistant for policies, inventory and shipping status ([Store operations agent training](https://learn.microsoft.com/training/paths/get-started-store-operations-copilot-studio/)).

## Regulatory considerations to raise

- **PCI DSS** whenever an agent touches payment data or pay-by-link flows ([PCI DSS offering](https://learn.microsoft.com/azure/compliance/offerings/offering-pci-dss)). Copilot Studio lists its PCI DSS, SOC and ISO coverage ([Copilot Studio certifications](https://learn.microsoft.com/microsoft-copilot-studio/admin-certification)).
- Consumer privacy law (for example GDPR) for personalization and loyalty data; consent for marketing use.
- AI disclosure for customer-facing shopping agents, accurate pricing and promotion answers, and EU AI Act transparency obligations.

## Questions for discovery

1. Will any agent take or initiate payments, and who is the payment service provider?
2. Which customer data may agents use for personalization, under which consent?
3. Which actions may a shopping or store agent take without a person (orders, refunds, transfers)?
4. Is Dynamics 365 Commerce the system of record, or another commerce platform?
