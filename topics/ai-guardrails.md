# AI Guardrails

## What it is

**AI guardrails** are controls that constrain what goes **into** a model and what comes **out** — and sometimes what tools may run in between. They include policy filters (hate, PII, jailbreaks), allow/deny topic lists, schema validation, rate limits, and human-in-the-loop approvals. Guardrails are product and safety engineering, not a single vendor checkbox.

## Why it exists

LLMs are stochastic and manipulable. Applications need predictable failure modes: refuse disallowed content, strip secrets, block destructive tool calls, and stay within brand/policy. Regulators and customers also expect demonstrable controls, not “the prompt says be nice.”

## How it works

Layer controls around the model:

1. **Input filters** — PII detection, injection heuristics, max length, authz context attached to the request.
2. **Policy / system prompts** — necessary but insufficient; pair with deterministic checks.
3. **Tool gates** — allowlists, argument validation, step caps (see [MCP Security](mcp-security.md)).
4. **Output filters** — redact secrets, classify toxicity, require citation presence for RAG.
5. **Human approval** — for high-impact actions (send email, merge PR, transfer funds).
6. **Monitoring** — log decisions (with care); alert on filter trip rates and bypass attempts.

Vendor offerings (Bedrock Guardrails, OpenAI moderation, etc.) are one layer. App-level validation remains yours.

## Security implications

- **Bypass** — attackers iterate on prompts until filters miss; assume incomplete coverage.
- **False sense of safety** — a green “guardrail passed” is not proof of correctness or authz.
- **Privacy** — moderation APIs may receive user content; know the data path.
- **Availability** — overly brittle filters frustrate users and push them to shadow IT.

## Architecture

```mermaid
flowchart LR
  In[User / tool input] --> InF[Input filters]
  InF --> LLM[LLM / agent]
  LLM --> OutF[Output filters]
  OutF --> User[User-visible result]
  LLM --> Gate[Tool approval gate]
  Gate --> Tools[Tools]
  Tools --> InF
```

## Code examples

- [examples/guardrails](../examples/guardrails/) — simple deny-list / validation pattern
- Platform notes: [Bedrock](bedrock.md)
- Agent gates: [Agent Architectures](agent-architectures.md)
