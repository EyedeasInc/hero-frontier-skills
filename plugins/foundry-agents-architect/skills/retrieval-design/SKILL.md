---
name: retrieval-design
description: "Design retrieval and grounding for a Foundry app or agent: Foundry IQ (Azure AI Search) knowledge bases and knowledge sources with agentic retrieval, or classic RAG with hybrid, vector and semantic ranking; indexed versus remote sources (Blob, SharePoint, OneLake, web, search indexes); permission trimming; ingestion with Content Understanding for scanned documents, tables, figures, audio and video; chunking and vectorization; retrieval reasoning effort; connecting a knowledge base to an agent through MCP; and how to measure retrieval quality. WHEN: RAG design, grounding, knowledge base, Foundry IQ, Azure AI Search, agentic retrieval, hybrid search, vector search, semantic ranker, chunking, embeddings, ingest PDFs, OCR, Content Understanding, document extraction, per-user permissions on search results, index freshness."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Retrieval and grounding design

Decide how the solution finds the facts it answers from. Read B2 (sources, permissions, freshness) and D1 (sensitive data) first.

Azure AI Search is now Foundry IQ. Some Foundry IQ features are GA (query planning and answer synthesis in REST API `2026-10-01`), others are preview, and the portal agentic retrieval experience is preview. Check the migration page for the current split before you promise a feature: https://learn.microsoft.com/azure/search/agentic-retrieval-how-to-migrate

## 1. Agentic retrieval or classic RAG

Microsoft's guidance is to start new RAG builds with agentic retrieval (https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview).

| Choose | When |
|---|---|
| Foundry IQ knowledge base with agentic retrieval | The client is an agent or chatbot; questions are complex or span sources; you want query planning, parallel subqueries, semantic reranking, citations and permission-aware results managed for you; several agents should share one knowledge base |
| Classic RAG (hybrid query plus semantic ranking, your own orchestration) | Simple lookups, strict latency budgets, a custom pipeline you already run, or features not yet in the knowledge base APIs you can use |
| No retrieval | The task needs no proprietary facts, or facts arrive in the request |

## 2. Knowledge sources

For each source in B2, record: owner, volume, formats, freshness, permissions, and whether it is **indexed** (content ingested into a search index on your service) or **remote** (retrieved at query time). The portal creates only index and Blob knowledge sources; other types are created through the API. Check which source types support ACL sync and sensitivity labels before promising permission trimming. https://learn.microsoft.com/azure/search/agentic-retrieval-overview

Fabric and Power BI data reach agents through Fabric IQ or the Fabric data agent; hand the data estate design to `fabric-powerbi-architect`.

## 3. Ingestion

- Let Blob and index knowledge sources generate the chunking and vectorization pipeline where they fit.
- For scanned documents, complex tables, figures, handwriting, audio or video, use **Content Understanding in Foundry Tools**. `prebuilt-layout` and `prebuilt-read` extract text and layout without a language model; `prebuilt-documentSearch` and the image, audio and video search analyzers produce markdown, figure descriptions, summaries and chunked output for RAG. Use custom analyzers with confidence scores and grounding when downstream steps need fields. https://learn.microsoft.com/azure/ai-services/content-understanding/concepts/prebuilt-analyzers
- Classic RAG uses indexers and skillsets (OCR, layout, image verbalization, integrated vectorization) or the push API.
- Record freshness: schedule, change detection, and who is alerted when ingestion fails.

## 4. Query design

- Hybrid beats vector alone: keyword search catches names, IDs and amounts that embeddings miss. Rerank, drop weak matches by reranker score, and send only a few chunks to the model. (Pamela Fox, credited; Learn's RAG overview gives the same hybrid guidance.)
- In agentic retrieval, match **retrieval reasoning effort** to question complexity: minimal or low for quick lookups, higher for multi-part questions, accepting latency and token cost.
- Decide output: extractive grounding data that your agent reasons over, or answer synthesis by the knowledge base.
- Agentic retrieval bills twice: Foundry IQ capacity, and model tokens for query planning and synthesis. Feed both into `cost-estimate`.

## 5. Permissions

- Enable RBAC on the search service and give the project managed identity read access; do not use admin keys in agents.
- If users may only see what they already can, design document-level security trimming and confirm the source supports it. Check whether per-user tokens can pass through your agent path today; where Learn says it cannot, record an open item and the alternative API path.

## 6. Connect to the agent

The supported pattern is a project connection to the knowledge base's MCP endpoint, used by the agent through an MCP tool or the Foundry IQ tool, authenticated with managed identity. Instruct the agent to retrieve before answering, cite sources, and say when nothing relevant was found. https://learn.microsoft.com/azure/search/agentic-retrieval-how-to-create-pipeline

## 7. Measure retrieval

Define retrieval metrics in `evaluation-plan`: Retrieval, Document Retrieval (with ground truth), Groundedness, Relevance and Response Completeness. Build a bulk question set from real questions and refresh it. Monitor index health, ingestion failures and query latency in `observability-and-operations`.

## Output

A retrieval section with: approach and rationale, knowledge source table, ingestion design, query settings, permission model, agent connection, metrics, costs to estimate, open items. Write an ADR for the knowledge architecture (load-bearing). Hand the build to Microsoft's `foundry-iq-skills` plugin and, for Content Understanding, the `azure-ai` skill.
