---
title: What is RAG (retrieval-augmented generation)?
slug: rag-retrieval-augmented-generation
topic: AI & machine learning
level: Mid
description: Retrieval-augmented generation explained - grounding an LLM in your own documents, chunking and embedding, vector databases and hybrid search, reranking, building the prompt with retrieved context, citations, evaluation (retrieval recall, faithfulness), common failure modes, and RAG vs fine-tuning vs long context.
answer: RAG gives a language model access to information it wasn't trained on. Documents are split into chunks, converted into embeddings and stored in a search index. When a user asks a question, the system retrieves the most relevant chunks - by vector similarity, keyword search or both - optionally reranks them, and puts them into the prompt so the model answers from that context and can cite sources. It keeps answers current and grounded without retraining the model, but the answer can only be as good as what retrieval finds.
field_note:
---

## The pipeline

```
Indexing:  documents -> clean -> chunk -> embed -> vector/keyword index
Query:     question -> embed -> retrieve top-k -> rerank -> prompt with context -> LLM answer + citations
```

## Design choices

| Choice | Options and trade-offs |
|---|---|
| Chunking | By size (e.g. 300-800 tokens) with overlap, or by structure (headings, sections) |
| Embeddings | General vs domain-tuned models; dimension and cost |
| Search | Vector (semantic), BM25 (exact terms, IDs, error codes), hybrid of both |
| Reranking | Cross-encoder rerankers improve precision of the final top few |
| Context size | More chunks increase recall but add noise and cost |

## Evaluation

- **Retrieval**: did the right chunk appear in the top-k (recall@k)?
- **Faithfulness**: does the answer stick to retrieved facts?
- **Answer quality**: correctness on a test set of real questions.

## Common failure modes

- Relevant text split across chunks or lost in PDFs and tables.
- Pure vector search missing exact identifiers (part numbers, error codes).
- Stale indexes after documents change.
- Retrieved text containing prompt injection.

## RAG vs fine-tuning vs long context

| Approach | Best for |
|---|---|
| RAG | Large, changing knowledge; citations; access control per document |
| Fine-tuning | Style, format, domain behaviour - not a reliable way to add facts |
| Long context | Small document sets that fit in the window; simpler but costlier per query |

Agentic RAG lets the model decide when and what to search, possibly in several steps.

## Common mistakes

- Blaming the LLM when retrieval returned the wrong chunks.
- Skipping keyword search for technical content.

## Follow-up questions

- [How do AI agents call tools?](/interview/ai-agent-tool-calling/)
- [What is a large language model?](/interview/large-language-models/)
- [What is the KV cache?](/interview/kv-cache/)
