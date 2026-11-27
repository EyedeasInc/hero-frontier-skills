# Coverage checklist

Two public Microsoft sources are used as checklists so the plugin does not leave gaps: the design objectives in the [AB-100 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ab-100) (skills measured as of November 16, 2026) and the [Microsoft 365 Copilot extensibility](https://learn.microsoft.com/microsoft-365/copilot/extensibility/overview) options. The table maps each relevant objective to the AI skill that covers it. Objectives outside this plugin's scope go to another specialist plugin in this marketplace.

## AB-100 objectives in scope

| Objective (paraphrased) | Covered by |
|---|---|
| Assess where agents fit in task automation, analytics and decisions | `assessment-interview`, `extend-or-build` |
| Review grounding data for accuracy, relevance, timeliness, cleanliness, availability | `knowledge-and-grounding` |
| Design a multi-agent solution across Microsoft 365 Copilot, Copilot Studio and Foundry | `extend-or-build`, `copilot-studio-agent-design` |
| Develop use cases for prebuilt agents | `extend-or-build` |
| Decide when to build custom agents or extend Microsoft 365 Copilot | `extend-or-build` |
| Generative AI and knowledge sources in Copilot Studio agents | `copilot-studio-agent-design`, `knowledge-and-grounding` |
| Prompt library and prompt engineering guidelines | `adoption-plan`, `declarative-agent-design` |
| Build, buy or extend; ROI and total cost of ownership | `extend-or-build`, `copilot-credits-estimate`, `adoption-plan` |
| Design task, autonomous, and prompt and response agents | `copilot-studio-agent-design` |
| Design topics, including fallback | `copilot-studio-agent-design` |
| Standard NLU, CLU or generative orchestration | `copilot-studio-agent-design` |
| Agents and agent flows; prompt actions | `copilot-studio-agent-design` |
| Agents in Microsoft 365 Copilot; agents in Teams and SharePoint | `declarative-agent-design`, `extend-or-build` |
| Agent extensibility in Copilot Studio, including MCP | `copilot-studio-agent-design` |
| Computer use in Copilot Studio | `copilot-studio-agent-design` |
| Agent behaviors, including reasoning and voice | `copilot-studio-agent-design`, `copilot-credits-estimate` |
| Propose Microsoft 365 agents for business scenarios | `extend-or-build` |
| Monitoring, telemetry, backlog and feedback | `adoption-plan`, `agent-alm` |
| Test process and metrics for agents | `agent-alm` |
| ALM for Copilot Studio agents, connectors and actions | `agent-alm` |
| A2A and MCP open standards | `copilot-studio-agent-design`, `knowledge-and-grounding` |

## Handed to other specialist plugins

| Objective | Goes to |
|---|---|
| Security, governance, model security, prompt manipulation, Responsible AI review, data residency, audit trails | `ai-governance-architect`. This plugin records the requirement and the risk, and checks that the design names an owner for each. |
| Custom models, small language models, model router, Foundry Agent Service ALM | `foundry-agents-architect` |
| Copilot in Dynamics 365 apps and their agents | The Dynamics 365 product architects in this marketplace: `d365-sales-architect`, `d365-customer-service-architect`, `d365-field-service-architect`, `d365-project-operations-architect`, `d365-finance-operations-architect`, `d365-human-resources-architect`, `d365-business-central-architect` |
| Power Platform environment strategy, data policies, Dataverse, Power Apps and Power Automate | `power-platform-architect` |

## Extensibility options checklist

Every `extend-or-build` recommendation states, for each option, chosen or rejected and why: Microsoft 365 Copilot as is; prebuilt agents; Agent Builder; declarative agent (pro-code); skills in declarative agents; Copilot connectors (synced, federated); API plugin; MCP plugin; Copilot Studio standard harness; Microsoft Copilot harness; Customer Conversation harness; custom engine agent; Work IQ APIs (MCP, A2A, REST) in your own app.
