# RAG

## What it is

**Retrieval-Augmented Generation (RAG)** is a pattern: retrieve relevant context from your data, stuff it into the prompt, then generate an answer. The model stays general; your index supplies private or fresh facts the weights do not contain (or should not memorize).

Classic loop: **retrieve → augment (prompt) → generate**.

## Why it exists

Fine-tuning is slow and bad at “what changed this morning.” Putting the whole corpus in the prompt is impossible (tokens/cost). RAG gives grounded answers over large corpora with citations-ish behavior: you can show which chunks were used. It is the default architecture for internal knowledge assistants.

## How it works

1. **Ingest**: parse docs → chunk → embed → index (plus metadata: source, date, ACL).
2. **Retrieve**: embed query → top-k (optionally filter, hybrid BM25+vector, re-rank).
3. **Augment**: build a prompt: system rules + retrieved chunks + user question.
4. **Generate**: LLM answers using (hopefully) only that context; ask it to cite chunk IDs.
5. **Evaluate**: faithfulness, relevance, refusal when context is missing — measure, don’t assume.

Variants: multi-query retrieval, parent-document retrieval, GraphRAG, agentic RAG (model chooses what to fetch). Start simple; add complexity when metrics demand it.

## Security implications

- **Prompt injection via retrieved text**: treat every chunk as untrusted input.
- **Authorization**: retrieve only what the user is allowed to see; filter before generation.
- **Secret sprawl**: indexes become a second copy of sensitive docs — encrypt, ACL, retention.
- **Misleading citations**: models can invent sources; bind claims to retrieved IDs in the UI.

## Architecture

```mermaid
flowchart LR
  Q[User question] --> R[Retriever]
  Index[Vector / search index] --> R
  R --> Chunks[Top-k chunks]
  Chunks --> Prompt[Prompt builder]
  Q --> Prompt
  Prompt --> LLM[LLM]
  LLM --> A[Answer + citations]
```

## Code examples

- [examples/rag](../examples/rag/) — toy retrieve-then-prompt sketch
- Building blocks: [Embeddings](embeddings.md), [Tokens](tokens.md)
