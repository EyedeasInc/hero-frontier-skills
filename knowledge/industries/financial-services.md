# Financial services (banking, capital markets, insurance)

Checked on 2026-11-27.

## Microsoft offerings today

- **Microsoft for Financial Services**: guidance, architectures and compliance support over Azure, Fabric, Microsoft 365, Dynamics 365 and Power Platform with Copilot Studio ([Microsoft for Financial Services](https://learn.microsoft.com/industry/financial-services/)). No GA or preview label is stated for the umbrella.
- **Fabric for financial services**: guidance, not a packaged data solution, covering Data Activator, Copilot in Fabric and data provider extensions ([Microsoft Fabric for FSI](https://learn.microsoft.com/industry/financial-services/microsoft-fabric-fsi)).
- **Power Platform and Copilot Studio scenarios for FSI** ([Power Platform and Copilot Studio for FSI](https://learn.microsoft.com/industry/financial-services/power-platform-copilot-studio)).
- **Dynamics 365 Customer Service agent templates** with FSI fit, delivered through Microsoft's implementation assets on GitHub, no GA or preview status stated: Financial Health and Eligibility Prescreening, Service Level Adjustment, Q&A Generative and Verbatim Responses ([Service agent templates](https://learn.microsoft.com/dynamics365/guidance/agent-templates/service-agent-templates)).
- **Retired, do not recommend**: Financial Meeting Prep (deprecated October 1, 2025), the financial document analysis skill for agents (deprecated August 4, 2025), Intelligent appointments, Banking customer intelligence, Collaboration Manager for Loans and Loan tracker ([FSI deprecations](https://learn.microsoft.com/industry/financial-services/fsi-deprecation)).
- **Compliance Program for Microsoft Cloud** (fee based) for regulated financial institutions ([Compliance Program](https://learn.microsoft.com/industry/financial-services/compliance-program-cloud-fsi)).

## Common AI agent scenarios Microsoft documents

- Eligibility prescreening with document collection and validation ([Service agent templates](https://learn.microsoft.com/dynamics365/guidance/agent-templates/service-agent-templates)).
- Detecting customer vulnerability signals in conversations and case data to adjust service levels (same source).
- Compliance-safe answers that return exact approved wording, and drafting complaint responses (same source).
- KYC, onboarding, claims orchestration and pitch book preparation on Power Platform and Copilot Studio ([Power Platform and Copilot Studio for FSI](https://learn.microsoft.com/industry/financial-services/power-platform-copilot-studio)).
- Real-time fraud and compliance deviation alerts with Data Activator; mortgage document verification ([Microsoft Fabric for FSI](https://learn.microsoft.com/industry/financial-services/microsoft-fabric-fsi)).

## Regulatory considerations to raise

- **DORA** (EU Digital Operational Resilience Act), applicable since January 17, 2025; ICT third-party risk, exit plans and incident reporting for AI suppliers ([What is DORA](https://learn.microsoft.com/compliance/dora/dora-what-is-dora)).
- **FFIEC** guidance for US institutions ([FFIEC offering](https://learn.microsoft.com/compliance/regulatory/offering-ffiec-us)).
- **GLBA** for customer financial data ([GLBA offering](https://learn.microsoft.com/compliance/regulatory/offering-GLBA)).
- **PCI DSS** when agents touch card data ([PCI DSS offering](https://learn.microsoft.com/azure/compliance/offerings/offering-pci-dss)).
- **EU AI Act**: credit scoring and similar uses can be high risk; Microsoft Purview Compliance Manager offers an assessment template ([Govern AI](https://learn.microsoft.com/security/security-for-ai/govern)).
- Model risk management, explainability of decisions that affect customers, record retention for communications, and data residency for customer data and AI processing.

## Questions for discovery

1. Which regulators and frameworks apply (DORA, FFIEC, local prudential regulator), and does the regulator require notification of material cloud or AI outsourcing?
2. Will any agent influence a credit, underwriting or claims decision? If yes, how are decisions explained and reviewed by a person?
3. Must answers on regulated products use approved wording only?
4. Where must customer data and AI processing stay?
