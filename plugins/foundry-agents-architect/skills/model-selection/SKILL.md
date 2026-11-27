---
name: model-selection
description: "Choose models and deployments on Microsoft Foundry for each task in a solution: large language models, small models, reasoning models, multimodal, code, image and video generation, speech, embeddings, and Foundry Tools; when to use model router and which routing mode; deployment type (Global, Data Zone or Standard; standard, provisioned or batch) from data residency, latency and volume; quotas, rate limits, PTU and spillover; model lifecycle and retirement risk. Verifies every model, region and status claim on Microsoft Learn before stating it. WHEN: which model should we use, small model or LLM, reasoning model, multimodal model, model router, Global Standard or Data Zone, provisioned throughput, PTU, batch deployment, quota, TPM, rate limit, model retirement, Foundry Models catalog, embeddings model."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Model selection and deployment

Pick the smallest set of models that meets each task's quality, latency, residency and cost needs, then pick how each is deployed. Read sections B1, C2 and C4 of the assessment file first. If they are open, say which answers are missing and work with labelled assumptions only if the user agrees.

**Never name a model version, context window, region or price from memory.** Model availability changes weekly. Check the Foundry Models catalog and Learn pages (Microsoft Learn MCP tools, or the Foundry MCP Server's model tools if connected) and record the date. `../../references/foundry-facts.md` lists the stable facts.

## Step 1: one row per task

For each task from B1, record: modality in and out, difficulty (share of hard cases), output shape (free text, JSON schema, tool calls), latency need, volume. Then choose a model family:

| Need | Start with | Why |
|---|---|---|
| High-volume classification, extraction, routing, short answers | A small model or a smaller frontier variant | Lower cost and latency; evaluate quality on your data before deciding |
| Multistep planning, hard reasoning, complex tool use | A reasoning model | Better on hard cases; reasoning tokens bill as output tokens, so cap them with `max_output_tokens` or `max_completion_tokens` and choose reasoning effort deliberately |
| Mixed difficulty in one stream | Model router | Routes each prompt to a suitable model behind one deployment |
| Images, scanned documents, charts as input | A multimodal model, or Content Understanding when you need structured, grounded fields with confidence scores | Content Understanding returns markdown or schema fields for downstream reasoning; see `retrieval-design` |
| Image or video generation and editing | A generation model from the catalog | Confirm supported controls (inpainting, masks, reference media) on the model card |
| Speech in or out, voice agents | Speech in Foundry Tools or a realtime model through Voice Live | Voice-based prompt agents are an Agent Service option; see `agent-design` |
| Translation | Translator in Foundry Tools, or an LLM flow when tone or domain matters | Evaluate both on your terminology |
| Embeddings for retrieval | An embedding model supported by Foundry IQ vectorization | Confirm the dimension and the knowledge source support |
| Strict JSON for downstream code | A model that supports structured outputs | Check the model's feature table |

Record candidate models per task with the Learn or catalog URL and date. Decide by evaluation, not by reputation: `evaluation-plan` defines the comparison.

## Step 2: model router or fixed models

Use model router when difficulty varies widely and you can accept that each request may land on a different model. Learn's guidance, paraphrased:

- **Balanced** (default) for most workloads, **Cost** for high-volume budget-sensitive work, **Quality** for critical reasoning such as legal or medical summaries.
- Put the models your security team approved in a **model subset**; new models do not join a subset without opt-in. Keep at least two models in it so failover works.
- A routing fee applies on input tokens on top of the selected model's rates. A single-model subset pays the fee and gets nothing; pin a model per request instead (preview).
- Log the `model` field in responses; it is the main observability signal.
- Per-request controls, session affinity and Auto are preview.

Source: https://learn.microsoft.com/azure/foundry/openai/concepts/model-router

## Step 3: deployment type

Decide from residency first, then traffic shape. Source: https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types

| Requirement (from C2 and C4) | Deployment type |
|---|---|
| No residency limit, variable traffic | Global Standard (default; newest models first, highest quota) |
| Prompts and responses must stay in the EU, US or APAC data zone | Data Zone Standard or Data Zone Provisioned |
| Processing within one Azure geography | Standard or Regional Provisioned, where the model supports it |
| Predictable high volume, low latency variance | Provisioned (Global, Data Zone or Regional) with PTU, optionally spillover to a standard deployment |
| Large asynchronous jobs | Global Batch or Data Zone Batch (50 percent discount, 24 hour target) |
| Evaluating a fine-tuned model | Developer (no SLA, no residency guarantee, 24 hour lifetime) |

Rules to state explicitly:
- Data at rest stays in the resource's geography for every type; inference location is what differs.
- New models arrive Global first, then Data Zone, then geography types, with no guaranteed date for geography types. A strict geography requirement can block the newest models: record that as a constraint.
- Spillover from provisioned to standard is supported for Azure OpenAI models, not for some partner models. Check the model.
- Managed compute deployments (open models on dedicated compute) do not use these types; they bill as compute.

## Step 4: quota and capacity

- Standard quota is tokens per minute per model, deployment type, subscription and region; PTU quota is per subscription and region. Check current quota with the `quota` workflow of Microsoft's `microsoft-foundry` skill or Cognitive Services Usages Reader access.
- Size from measured tokens per request times peak requests per minute. If the numbers come from a guess, label them and plan a load test.
- For production with residency or latency needs, decide multi-region or single region with documented failover; Global Standard routes across regions, but an outage in the primary region still affects traffic routed to it.

## Step 5: lifecycle risk

Every model retires. For each chosen model, record its retirement date if published, the upgrade policy you set on the deployment, and who re-runs evaluations before an upgrade. Source: https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements

## Output

Write into the assessment (B1 and C4) or `architecture/models.md`:

1. Task to model table with source URLs and dates.
2. Router decision and routing mode, or why fixed models.
3. Deployment table: deployment name placeholder, model, type, region, capacity, residency rationale.
4. Quota check result and open items.
5. Lifecycle notes.

Then offer `cost-estimate` (token assumptions per deployment) and `architecture-decision-record` for the residency and deployment-type decision, which is load-bearing.
