# Healthcare and life sciences

Checked on 2026-11-27.

## Microsoft offerings today

- **Microsoft for Healthcare**: Dynamics 365 and Power Platform capabilities such as unified patient view, patient access, care management and home health, plus the partner ecosystem ([Microsoft for Healthcare](https://learn.microsoft.com/industry/healthcare/)).
- **Microsoft Dragon Copilot**: AI clinical assistant with physician, radiologist and nurse experiences, an admin center and a developer kit ([About Dragon Copilot](https://learn.microsoft.com/industry/healthcare/dragon-copilot/about/)). AI apps and agents for Dragon Copilot are offered through a Marketplace storefront; the physician offer is US only ([Dragon Copilot AI apps and agents](https://learn.microsoft.com/industry/healthcare/dragon-admin-center/concepts/ai-apps-agents)).
- **Healthcare data solutions in Microsoft Fabric**: some capabilities generally available and others preview (for example unstructured clinical notes enrichment and multimodal AI insights). The delivery model is changing: a customer-managed package has been available since August 3, 2026; from October 1, 2026 only existing customers can deploy the managed version; support for the managed version ends December 31, 2027 ([Healthcare data foundations](https://learn.microsoft.com/industry/healthcare/healthcare-data-solutions/healthcare-data-foundations-overview)).
- **Healthcare agent service (Azure)**: generative healthcare copilots with healthcare safeguards ([Healthcare agent service overview](https://learn.microsoft.com/azure/health-bot/overview)). Its Copilot Studio integration is marked currently unavailable while it is reworked ([Copilot Studio integration](https://learn.microsoft.com/azure/health-bot/quickstart-copilot-studio-integration)).

## Common AI agent scenarios Microsoft documents

- Ambient clinical documentation, draft notes and nurse flowsheets ([About Dragon Copilot](https://learn.microsoft.com/industry/healthcare/dragon-copilot/about/)).
- Dragon Copilot agents for coding and documentation, medical decision support, risk adjustment, prior authorization, behavioral health screening and preventive care ([Dragon Copilot 5.0](https://learn.microsoft.com/industry/healthcare/dragon-copilot/whats-new/5-0)).
- Patient support for questions, appointment scheduling and reminders with Copilot Studio ([Patient support agent solution idea](https://learn.microsoft.com/power-platform/architecture/solution-ideas/agent-healthcare-patient-support)).
- Multimodal enrichment of clinical text and images in Fabric (preview) ([Multimodal AI insights](https://learn.microsoft.com/industry/healthcare/healthcare-data-solutions/orchestrate-multimodal-ai-insights-overview)).

## Regulatory considerations to raise

- **HIPAA and HITECH** in the US; Microsoft offers a Business Associate Agreement through its online services terms ([HIPAA offering](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech)).
- **HITRUST** ([HITRUST offering](https://learn.microsoft.com/compliance/regulatory/offering-HITRUST)).
- **GxP and FDA 21 CFR Part 11** for life sciences records and validated systems ([21 CFR Part 11 offering](https://learn.microsoft.com/compliance/regulatory/offering-fda-cfr-title-21-part-11)).
- **Not a medical device.** Microsoft states that Microsoft for Healthcare and its online services are not intended or made available as medical devices; a customer that uses them that way takes on the manufacturer's obligations ([Healthcare compliance overview](https://learn.microsoft.com/industry/healthcare/compliance-overview)). The healthcare agent service carries the same position and requires human oversight ([Transparency note](https://learn.microsoft.com/azure/health-bot/transparency-note)).
- Patient consent before recording encounters, minimum necessary access to protected health information, and EU AI Act obligations where AI supports clinical decisions.

## Questions for discovery

1. Will any agent touch protected health information, and is a Business Associate Agreement in place for every service in the path?
2. Does any output inform a clinical decision? If yes, who reviews it, and has legal confirmed it is not a medical device use?
3. Is the organization on the managed or customer-managed path for healthcare data solutions, given the 2026 and 2027 dates?
4. How is patient consent captured for ambient documentation?
