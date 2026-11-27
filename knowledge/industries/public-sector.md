# Public sector and government

Checked on 2026-11-27.

## Microsoft offerings today

- **US government clouds for Microsoft 365 and Copilot**: GCC (US data residency, FedRAMP Moderate aligned), GCC High (controlled unclassified information, FedRAMP High, DFARS, ITAR and EAR) and DoD (Impact Level 5). Microsoft Copilot is available in GCC, GCC High and DoD and stays within the government tenant; feature availability can lag commercial ([US government cloud environments](https://learn.microsoft.com/copilot/plan/gov-overview); [Copilot feature availability](https://learn.microsoft.com/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-copilot#feature-availability)). For example, GCC High currently supports only declarative agents created with Agent Builder or published through admin controls, and web grounding is off by default in government clouds (same source).
- **Copilot Studio for US Government**: GCC with FedRAMP High, and GCC High aligned to DISA SRG IL4 with ITAR and DFARS support; licensing as in the public cloud ([Copilot Studio for US Government](https://learn.microsoft.com/microsoft-copilot-studio/requirements-licensing-gcc)). The Copilot Studio for Teams plan excludes US government environments ([Copilot Studio licensing](https://learn.microsoft.com/microsoft-copilot-studio/requirements-licensing-subscriptions)).
- **Azure Government**: FedRAMP High and DoD IL2, IL4 and IL5 authorizations, with CJIS, IRS 1075, DFARS, ITAR and EAR support ([Azure Government compliance](https://learn.microsoft.com/azure/azure-government/documentation-government-plan-compliance)); solution architectures for government ([Azure solutions for government](https://learn.microsoft.com/azure/architecture/industries/government)).
- **Dynamics 365 agent templates** list the public sector among their industries ([Agent templates overview](https://learn.microsoft.com/dynamics365/guidance/agent-templates/overview)).
- Product availability by cloud for Dynamics 365, Power Platform and Copilot Studio ([Product availability](https://learn.microsoft.com/dynamics365/get-started/product-availability)).

## Common AI agent scenarios

Microsoft documents fewer government-specific agents than for other industries; these are scenarios its government and agent pages support:

- Employee productivity with Microsoft 365 Copilot inside the government tenant ([US government cloud environments](https://learn.microsoft.com/copilot/plan/gov-overview)).
- Citizen service and case intake agents on Copilot Studio and Dynamics 365 Customer Service, using the service agent templates where they fit ([Service agent templates](https://learn.microsoft.com/dynamics365/guidance/agent-templates/service-agent-templates)).
- Public safety and justice workloads on Azure with CJIS controls ([Azure support for public safety and justice](https://learn.microsoft.com/azure/azure-government/documentation-government-overview-jps)).
- Analytics and reporting on Azure Government architectures ([Azure solutions for government](https://learn.microsoft.com/azure/architecture/industries/government)).

## Regulatory considerations to raise

- **FedRAMP** ([FedRAMP offering](https://learn.microsoft.com/azure/compliance/offerings/offering-fedramp)) and **StateRAMP** (Azure, Azure Government and Dynamics 365 at High) ([StateRAMP offering](https://learn.microsoft.com/azure/compliance/offerings/offering-stateramp)).
- **CJIS** for criminal justice information ([CJIS offering](https://learn.microsoft.com/compliance/regulatory/offering-cjis)).
- **IRS Publication 1075** for federal tax information ([IRS 1075 offering](https://learn.microsoft.com/compliance/regulatory/offering-irs-1075)).
- **ITAR, EAR and DFARS** for defense contractors (GCC High, Azure Government).
- Public records and transparency obligations, accessibility, and national AI policies or the EU AI Act for public authorities outside the US; sovereign cloud requirements in other countries.

## Questions for discovery

1. Which cloud does the tenant run in (commercial, GCC, GCC High, DoD, a sovereign cloud), and which features are available there today?
2. Which data classes are in scope (CJI, FTI, CUI, export controlled)?
3. Must citizens be told they are talking to an agent, and how are agent records kept for public records requests?
4. Who authorizes the system to operate (ATO), and what does it require of AI components?
