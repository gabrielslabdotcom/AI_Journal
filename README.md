# AI Learning Journal

A personal systems notebook for learning how to build with LLMs — not a textbook dump. Each topic is written for future-you debugging something at work: short, opinionated, and tied to a small code example.

Mermaid diagrams render natively on GitHub.

## Suggested reading order

Learn in this sequence so each topic unlocks the next:

1. [LLM Fundamentals](topics/llm-fundamentals.md) — models, inference, context
2. [Tokens](topics/tokens.md) — cost, latency, limits
3. [Embeddings](topics/embeddings.md) — vectors and similarity
4. [RAG](topics/rag.md) — retrieve → augment → generate
5. [Agent Architectures](topics/agent-architectures.md) — tool-calling loops
6. [MCP](topics/mcp.md) — tools, resources, hosts/clients/servers
7. [MCP Security](topics/mcp-security.md) — trust boundaries and injection
8. [Bedrock](topics/bedrock.md) — AWS platform patterns
9. [AI Guardrails](topics/ai-guardrails.md) — input/output controls

Scratchpad (not in the learning path): [Notes](topics/notes.md)

## Topic template

Every topic page (except Notes) uses the same six sections:

| Section | Job |
|---------|-----|
| **What it is** | Plain-language definition |
| **Why it exists** | The problem it solves |
| **How it works** | One clear mechanism |
| **Security implications** | Concrete failure modes |
| **Architecture** | One Mermaid diagram matching *How* |
| **Code examples** | Link to a tiny runnable sketch |

## Code examples

Small, illustrative scripts live under [`examples/`](examples/). Prefer 20–40 line sketches over mini-frameworks.

## How to use this journal

1. Follow the reading order once for a mental model.
2. Deepen pages you actually use at work; leave the rest lighter.
3. Drop dated thoughts in [Notes](topics/notes.md).
4. When you build something real, link it from the matching topic’s **Code examples** section.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to add topics and examples.
