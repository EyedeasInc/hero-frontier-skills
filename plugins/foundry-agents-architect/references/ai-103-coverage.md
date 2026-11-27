# AI-103 coverage checklist

The public study guide for Exam AI-103 (Developing AI Apps and Agents on Azure, skills measured as of April 16, 2026) is used here only as a coverage checklist: every skill area it lists should have a home in this plugin. The plugin designs and decides; it is not exam preparation, and the wording below is ours.

Source: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103 (checked 2026-11-27).

| Study guide area | Where this plugin covers it |
|---|---|
| Choose models for each task (LLMs, small models, multimodal, Foundry Tools) | `model-selection` |
| Choose Foundry services for generation, grounding, vector search, agent workflows, multimodal processing | `model-selection`, `retrieval-design`, `agent-design` |
| Choose retrieval and indexing methods | `retrieval-design` |
| Choose memory, tool and knowledge integration for agents | `agent-design` |
| Design Azure infrastructure, deployment options, model and agent deployments | `foundry-infrastructure`, `model-selection` |
| Integrate Foundry projects with CI/CD | `observability-and-operations` (CI/CD section), `build-handoff` |
| Quotas, scaling, rate limits and cost footprint | `model-selection` (quota), `cost-estimate` |
| Monitor model performance, drift, safety events, grounding quality, index health and relevance | `observability-and-operations`, `evaluation-plan` |
| Managed identity, private networking, keyless credentials, role policies | `foundry-infrastructure` |
| Safety filters, guardrails, risk detection, content moderation | `responsible-ai-controls` |
| Evaluators, safety evaluations, explanation tooling | `evaluation-plan` |
| Auditing with trace logging, provenance metadata and approval workflows | `observability-and-operations`, `agent-design` (approvals) |
| Oversight modes, constraints and tool-access controls for agents | `agent-design`, `responsible-ai-controls` |
| Deploy and consume LLMs, small, code and multimodal models; connect apps to a project | `model-selection`, `foundry-infrastructure` |
| RAG in an application | `retrieval-design` |
| Workflows, tool-augmented flows and multistep reasoning; multi-model and hybrid LLM plus rules orchestration | `agent-design` |
| Evaluate models and apps for fabrication, relevance, quality and safety | `evaluation-plan` |
| Agent roles, goals, conversation tracking, tool schemas, function calling, memory | `agent-design` |
| Orchestrated multi-agent solutions; autonomous or semiautonomous workflows with approvals | `agent-design` |
| Monitoring and error analysis of deployed agents | `observability-and-operations`, `evaluation-analyst` agent |
| Prompt engineering and parameter tuning; reflection and self-critique loops | `model-selection`, `evaluation-plan` |
| Tracing, token analytics, safety signals, latency breakdowns | `observability-and-operations` |
| Image and video generation and editing | `model-selection` (choice and controls only) |
| Multimodal understanding, captions, visual question answering, alt text | `model-selection`, `retrieval-design` (Content Understanding) |
| Responsible AI for multimodal content, including injection through embedded text in images | `responsible-ai-controls` |
| Text analysis, structured JSON output, sentiment and sensitive content, translation | `model-selection` |
| Speech to text, text to speech, speech as an agent modality | `model-selection`, `agent-design` (voice-based prompt agents) |
| Ingest and index documents, images, audio and video; semantic, hybrid and vector search; enrichment skills; OCR | `retrieval-design` |
| Content Understanding analyzers for structured or markdown output | `retrieval-design` |
