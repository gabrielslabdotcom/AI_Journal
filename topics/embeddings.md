# Embeddings

## What it is

An **embedding** is a fixed-length vector of numbers that represents a piece of content (usually text) so that **similar meaning ≈ similar vectors**. Embedding models are trained so cosine similarity (or dot product) ranks related passages near each other in vector space.

They are not chat models. You do not “ask” an embedding model a question; you encode documents and queries for search, clustering, or classification features.

## Why it exists

Keyword search misses paraphrases (“reset password” vs “can’t log in”). Embeddings give a cheap semantic similarity signal you can index and query at scale. That underpins RAG, recommendation-ish “related docs,” duplicate detection, and routing (“which tool/topic is this about?”).

## How it works

1. Split corpus into chunks (by tokens, headings, or structure).
2. Call an embedding model → one vector per chunk; store vectors in a vector DB or flat index.
3. At query time, embed the query with the **same** model.
4. Retrieve top-k nearest neighbors (ANN: HNSW, IVF, etc.).
5. Hand those chunks to an LLM (RAG) or to your own ranking logic.

Quality depends on chunking, embedding model choice, metadata filters, and re-ranking — not on “having vectors” alone.

## Security implications

- **Data in the index is readable via retrieval**: anything embedded can surface in answers if retrieved.
- **Poisoned documents**: attacker-controlled content in the corpus can be retrieved and inject instructions into the LLM prompt.
- **Tenant isolation**: shared indexes need hard filters (org_id, ACL) so similarity search cannot cross boundaries.
- **Model/API leakage**: embedding requests still send raw text to a provider unless you self-host.

## Architecture

```mermaid
flowchart LR
  Docs[Documents] --> Chunk[Chunking]
  Chunk --> Emb[Embedding model]
  Emb --> Index[Vector index]
  Query[User query] --> QEmb[Embedding model]
  QEmb --> Search[Similarity search]
  Index --> Search
  Search --> TopK[Top-k chunks]
```

## Code examples

- [examples/embeddings](../examples/embeddings/) — toy embed + cosine similarity (no external API required for the sketch)
- Used by [RAG](rag.md) → [examples/rag](../examples/rag/)
