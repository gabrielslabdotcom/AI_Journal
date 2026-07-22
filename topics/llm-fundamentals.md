# LLM Fundamentals

## What it is

A large language model (LLM) is a neural network trained to predict the next token in a sequence. Given text (and sometimes images or tools), it produces a probability distribution over possible next tokens and samples from it. “Chat” products wrap that loop with a system prompt, conversation history, and decoding settings (temperature, top-p, max tokens).

You do not query a database of facts. You run **inference**: feed tokens in, get tokens out, within a finite **context window**.

## Why it exists

Software needed a flexible interface for language tasks — summarize, extract, draft, classify, reason over messy text — without writing a new model for each job. LLMs generalize across those tasks from one API. Prompting and light tooling often beat fine-tuning for product features; fine-tuning still matters when you need a stable style, domain jargon, or lower latency at scale.

## How it works

1. **Tokenize** the prompt into model-specific tokens.
2. **Forward pass** through the transformer; attend over the context.
3. **Sample** the next token (greedy, temperature, nucleus, etc.).
4. Append and repeat until stop criteria (EOS, max tokens, stop sequences).

Useful mental model:

- **Prompting** — steer behavior with instructions and examples (fast, reversible).
- **RAG / tools** — give the model fresh or private data and actions without retraining.
- **Fine-tuning** — change weights for persistent behavior when prompting is not enough.

Context window = all tokens the model can see at once (system + history + retrieved docs + this turn). Overflow is truncated or rejected; older turns disappear unless you summarize or store them elsewhere.

## Security implications

- **Prompt injection**: untrusted text in the context can override instructions (“ignore previous rules…”).
- **Data exfiltration**: models may echo secrets present in the prompt, tools, or retrieved docs.
- **Over-trust**: fluent output is not verified truth — treat answers as untrusted until checked.
- **Training / logging**: prompts may be retained by providers; keep PII and secrets out of prompts unless the contract and controls say otherwise.

## Architecture

```mermaid
flowchart LR
  User[User input] --> Prompt[Prompt assembly]
  Prompt --> Tok[Tokenizer]
  Tok --> Model[LLM inference]
  Model --> Decode[Decoding / sampling]
  Decode --> Out[Response tokens]
  Out -->|multi-turn| Prompt
```

## Code examples

- Fundamentals are conceptual; start with [Tokens](tokens.md) and [Embeddings](../examples/embeddings/) for concrete code.
- Agent-style call loops: [examples/agents](../examples/agents/)
