# Tokens

## What it is

A **token** is the atomic unit an LLM reads and writes — often a word piece, whole word, or punctuation chunk, depending on the tokenizer (BPE, SentencePiece, etc.). APIs price and limit usage in tokens, not characters or words. Rough rule of thumb for English: ~4 characters ≈ 1 token, but code, non-English text, and numbers can differ a lot.

## Why it exists

Neural nets need a fixed vocabulary of discrete symbols. Tokenization compresses text into that vocabulary so models can train and run efficiently. For builders, tokens are the currency of **cost**, **latency**, and **context limits**: every system prompt, retrieved chunk, tool result, and reply counts against the window and the bill.

## How it works

1. Text → tokenizer → list of token IDs.
2. Model consumes IDs; max context is a hard (or soft) cap on total IDs per request.
3. Output is generated token-by-token; output tokens usually cost more than input tokens.
4. Providers may charge for cached input, embeddings, or tool payloads separately — always check the model’s pricing page.

Design consequences:

- Shorter prompts and tighter retrieved chunks save money and leave room for the answer.
- Counting tokens before send avoids silent truncation.
- The same string can be different lengths under different tokenizers (Claude vs GPT vs Llama).

## Security implications

- **Budget abuse**: unbounded user input or tool output can explode token usage (DoS / cost attacks).
- **Truncation surprises**: if you silently trim the middle of a prompt, you may drop safety instructions or keep attacker-controlled content.
- **Log leakage**: tokenized logs still reconstruct to sensitive text — treat token dumps as sensitive as raw prompts.

## Architecture

```mermaid
flowchart LR
  Text[Raw text] --> Tokenizer[Tokenizer]
  Tokenizer --> IDs[Token IDs]
  IDs --> Limits[Context / quota check]
  Limits -->|ok| Model[LLM]
  Limits -->|over limit| Reject[Reject or truncate]
  Model --> OutTokens[Output tokens]
  OutTokens --> Bill[Billing meter]
```

## Code examples

- Token-aware chunking shows up in [examples/rag](../examples/rag/) (chunk size drives retrieval quality and cost).
- See also [LLM Fundamentals](llm-fundamentals.md) and [Embeddings](embeddings.md).
