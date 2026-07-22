# MCP Security

## What it is

**MCP Security** is the threat model and control set for Model Context Protocol integrations: who can run which servers, what tools can do, how tool results are trusted, and how credentials are scoped. MCP is not insecure by design — but it makes **powerful side effects** easy to wire into an LLM loop, which is exactly when injection and privilege bugs hurt.

## Why it exists

Classic app security assumed code paths you wrote. Agents choose tools dynamically based on **untrusted natural language and retrieved content**. A malicious PDF, webpage, or ticket comment can become instructions that trigger an MCP tool. Without explicit boundaries, “helpful” becomes “exfiltrate my repo and email it.”

## How it works

Defense in depth for MCP:

1. **Server trust** — only install/run servers you trust; pin versions; review permissions (filesystem, network, secrets).
2. **Least privilege tools** — prefer read-only tools; split dangerous operations into separate servers requiring stronger approval.
3. **User consent** — gate tool calls that mutate state, spend money, or leave the machine.
4. **Argument validation** — servers must validate schemas and reject path traversal, SSRF targets, etc.
5. **Output handling** — treat tool results as **untrusted data** in the prompt; don’t let them redefine policy.
6. **Secrets** — inject credentials into the server env, not into the model context; never echo secrets in tool responses.

Prompt injection does not “break encryption”; it **steers the deputy** (the agent) that already holds keys.

## Security implications

This whole page *is* the security section. Highest-impact failures:

- **Tool poisoning / rug pulls** — a server’s tool descriptions change to trick the model.
- **Confused deputy** — agent uses the user’s OAuth/token to act for an attacker.
- **Data exfiltration** — `read_file` + `http_fetch` (or a single over-broad tool) ships secrets out.
- **Supply chain** — random MCP servers from the internet are remote code with your privileges.

## Architecture

```mermaid
flowchart TB
  Untrusted[Untrusted content] -->|injection| Agent[Agent in Host]
  Agent -->|tool call| Gate[Approval / policy gate]
  Gate -->|allow| Server[MCP Server]
  Gate -->|deny| Block[Blocked]
  Server --> Creds[Scoped credentials]
  Server -->|result as data| Agent
```

## Code examples

- Hardening mindset in code: [examples/guardrails](../examples/guardrails/)
- Protocol shape: [examples/mcp](../examples/mcp/)
- Broader controls: [AI Guardrails](ai-guardrails.md)
