# Agent Architectures

## What it is

An **agent** is an LLM wrapped in a control loop that can call **tools** (APIs, search, code, MCP servers), observe results, and decide the next step until it stops. Architectures differ in how they plan, how many agents collaborate, and how much autonomy you allow.

Common shapes: single tool-calling loop (ReAct-style), planner–executor, and multi-agent (router + specialists).

## Why it exists

One-shot prompts cannot book a ticket, query a live DB, or iterate on failing code. Agents turn the model into a **coordinator**: reason → act → observe → repeat. That unlocks workflows that need external state and side effects — with much higher risk than Q&A.

## How it works

**Tool-calling loop (default start):**

1. System prompt lists tools (name, schema, description).
2. Model returns either a final answer or a structured tool call.
3. Runtime executes the tool; appends the result to the conversation.
4. Repeat until final answer, max steps, or human approval gate.

**ReAct** interleaves explicit “thought” and “action” (useful for debugging; many production stacks just use native tool calls).

**Multi-agent**: a router (or orchestrator) delegates to specialized agents with narrower tools and prompts. Use when one prompt’s tool list and instructions become unmanageable — not as a first move.

## Security implications

- **Confused deputy**: the agent acts with your credentials; tool choice can be steered by injected content.
- **Unbounded loops / cost**: cap steps, tokens, and tool fan-out.
- **Destructive tools**: require confirmation for write/delete/pay; default to read-only tools.
- **Tool output injection**: tool results enter the context as trusted-looking text — they are not.

## Architecture

```mermaid
flowchart LR
  User[User goal] --> Agent[Agent LLM]
  Agent -->|tool call| Tools[Tool runtime]
  Tools -->|observation| Agent
  Agent -->|final answer| User
  Agent -->|needs approval| Human[Human gate]
  Human --> Agent
```

## Code examples

- [examples/agents](../examples/agents/) — minimal tool-calling loop sketch
- Related: [MCP](mcp.md), [AI Guardrails](ai-guardrails.md)
