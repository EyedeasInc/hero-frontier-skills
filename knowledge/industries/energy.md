# Energy, utilities and sustainability

Checked on 2026-11-27.

## Microsoft offerings today

- **Azure Data Manager for Energy**: a fully managed OSDU Data Platform on Azure, built with SLB, for subsurface and energy data, with domain data management services for seismic, wellbore, rock and fluid samples and reservoir data ([What is Azure Data Manager for Energy?](https://learn.microsoft.com/azure/energy-data-services/overview-microsoft-energy-data-services); [OSDU services available](https://learn.microsoft.com/azure/energy-data-services/osdu-services-on-adme)).
- **Azure solutions for energy and environment** reference architectures ([Azure solutions for energy and environment](https://learn.microsoft.com/azure/architecture/industries/energy-environment)) and Microsoft 365 guidance on secure collaboration for the energy industry ([Energy secure collaboration](https://learn.microsoft.com/microsoft-365/solutions/energy-secure-collaboration)).
- **Microsoft for Sustainability**: Dynamics 365 Sustainability (formerly Microsoft Sustainability Manager) for emissions, water and waste, and Sustainability data solutions in Microsoft Fabric, included with Fabric licensing, with Copilot and AI across the components ([Microsoft for Sustainability architecture overview](https://learn.microsoft.com/dynamics365/sustainability/well-architected/sustainability-architecture-overview); [Dynamics 365 Sustainability overview](https://learn.microsoft.com/dynamics365/sustainability/overview)). The ESG metrics capability is generally available with calculations for CSRD disclosures ([What's new in Microsoft for Sustainability](https://learn.microsoft.com/dynamics365/sustainability/whats-new/whats-new-2024-10)). Sustainability agents are listed among Microsoft's industry agents ([Copilots and agents in Industry Solutions](https://learn.microsoft.com/industry/copilot)).
- **Carbon emissions management** reference architecture on Fabric Real-Time Intelligence ([Carbon emissions management](https://learn.microsoft.com/fabric/real-time-intelligence/architectures/carbon-emissions)).

## Common AI agent scenarios

- Subsurface data discovery and interpretation support over OSDU data for geoscientists ([Azure Data Manager for Energy](https://learn.microsoft.com/azure/energy-data-services/overview-microsoft-energy-data-services)).
- Real-time emissions monitoring with anomaly alerts and predictive models across plants ([Carbon emissions management](https://learn.microsoft.com/fabric/real-time-intelligence/architectures/carbon-emissions)).
- ESG reporting preparation and what-if analysis of emissions reductions with Copilot in Dynamics 365 Sustainability ([What's new April 2024](https://learn.microsoft.com/dynamics365/sustainability/whats-new/whats-new-2024-04)).
- Asset and field operations assistants: equipment state through Fabric IQ ontology, procedures through Foundry IQ (see `microsoft-iq-strategy` in `frontier-engineer`).

## Regulatory considerations to raise

- **NERC CIP** for bulk electric system operators: Azure and Azure Government suit certain workloads, including BES Cyber System Information, but the registered entity remains wholly responsible for compliance; Azure Government adds US persons screening ([NERC offering](https://learn.microsoft.com/azure/compliance/offerings/offering-nerc); [NERC CIP and cloud computing](https://learn.microsoft.com/azure/azure-government/documentation-government-overview-nerc)).
- **DoE 10 CFR Part 810** export controls for nuclear technology ([10 CFR Part 810 offering](https://learn.microsoft.com/azure/compliance/offerings/offering-doe-10-cfr-part-810)).
- Sustainability disclosure regimes such as CSRD that the ESG metrics capability supports; data lineage and auditability of reported figures.
- Critical infrastructure security: agents that touch operational technology need human approval, network isolation and incident response plans.

## Questions for discovery

1. Is the organization a NERC registered entity, and which workloads touch BES Cyber System Information?
2. Is any nuclear or export-controlled information in scope?
3. Which disclosure frameworks must the organization report against, and who signs off on reported numbers?
4. Does an OSDU platform or another subsurface data platform already exist?
