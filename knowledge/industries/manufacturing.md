# Manufacturing

Checked on 2026-11-27.

## Microsoft offerings today

- **Microsoft for Manufacturing**: today mostly reference architectures and guidance, for example engineering workloads on GPU virtual machines ([Microsoft for Manufacturing](https://learn.microsoft.com/industry/manufacturing/)). Microsoft's current guidance is to build custom agents in Copilot Studio over the customer's operational data ([Microsoft technology for manufacturing](https://learn.microsoft.com/industry/manufacturing/appendix/microsoft-technology)).
- **Retired, do not recommend**: manufacturing data solutions in Fabric (preview), Factory Operations Agent in Azure AI Foundry and in Copilot Studio (all deprecated May 30, 2025), Factory Safety Agent in Copilot Studio (preview, deprecated June 23, 2025) ([What's new in Microsoft for Manufacturing](https://learn.microsoft.com/industry/manufacturing/whats-new)).
- Relevant general offerings: Dynamics 365 Supply Chain Management and Field Service agents, Fabric Real-Time Intelligence and Fabric IQ ontology for equipment and process state (see `microsoft-iq-strategy` in `frontier-engineer`).

## Common AI agent scenarios Microsoft documents

- Predictive maintenance, onboarding, safety compliance and real-time shop floor analytics surfaced in Teams with Copilot Studio ([Microsoft technology for manufacturing](https://learn.microsoft.com/industry/manufacturing/appendix/microsoft-technology)).
- Quality issue resolution and root cause analysis over unified IT and OT data such as MES and QMS; Microsoft documented this with the now retired Factory Operations Agent, so treat it as a pattern to build, not a product ([Factory Operations Agent overview](https://learn.microsoft.com/industry/manufacturing/factory-operations-agent-azure/overview-factory-operations-agent-azure)).
- Running Azure AI models on industrial edge devices ([What's new in Microsoft for Manufacturing](https://learn.microsoft.com/industry/manufacturing/whats-new)).
- Roadmap and release planning with a Dynamics 365 agent template that lists manufacturing among its industries ([Release planner agent](https://learn.microsoft.com/dynamics365/guidance/agent-templates/release-planner-agent)).

## Regulatory considerations to raise

- Microsoft's manufacturing compliance page points to the general compliance portfolio rather than naming industry rules ([Manufacturing compliance overview](https://learn.microsoft.com/industry/manufacturing/compliance-overview)).
- **ITAR and EAR** for defense and export-controlled data: Microsoft supports them through Azure Government and Office 365 GCC High and DoD under additional agreements, not a certification ([ITAR offering](https://learn.microsoft.com/compliance/regulatory/offering-itar)).
- **GxP** for pharmaceutical and medical device manufacturing ([GxP offering](https://learn.microsoft.com/compliance/regulatory/offering-gxp)).
- Operational technology safety: agents that recommend or trigger actions on equipment need human approval and a safe failure mode. EU AI Act obligations apply where AI is a safety component.

## Questions for discovery

1. Does any data fall under export control (ITAR, EAR), which would point to government clouds?
2. Will agents only advise, or act on production systems? Who approves actions?
3. Where does OT data live today, and is there a unified data foundation for agents to reason over?
4. Is any regulated quality system (GxP) in scope?
