# MCP

## What it is

**Model Context Protocol (MCP)** is an open protocol for connecting AI hosts (IDEs, chat apps, agent runtimes) to external **servers** that expose **tools**, **resources**, and sometimes **prompts**. Instead of every app inventing its own plugin API, MCP standardizes how a client discovers and calls capabilities over a session (stdio, HTTP/SSE, etc., depending on transport).

Roles:

- **Host** — the product the user uses (e.g. Cursor).
- **Client** — protocol client inside the host.
- **Server** — your integration (filesystem, DB, SaaS API, internal tools).

## Why it exists

Tool ecosystems fragmented: one-off plugins, brittle prompt-stuffed API docs, no shared discovery. MCP gives a consistent contract so the same server can plug into multiple hosts, and hosts can reason about tools with schemas rather than free-text only.

## How it works

1. Host starts or connects to an MCP server (local process or remote).
2. Client and server handshake; server advertises tools/resources/prompts.
3. Model (via host) selects a tool; client issues a protocol call with JSON arguments.
4. Server executes and returns results (text, data, errors).
5. Host inserts results into the model context for the next step.

Think of MCP as **USB-C for agent tools**: the cable (protocol) is shared; what you plug in (server) is yours.

## Security implications

MCP expands the blast radius of the agent. Treat servers like installed software with network and credential access. Deep dive: [MCP Security](mcp-security.md).

Short version: least privilege tools, approve sensitive calls, never feed untrusted tool output into privileged actions without checks.

## Architecture

```mermaid
flowchart LR
  User[User] --> Host[MCP Host]
  Host --> Client[MCP Client]
  Client <-->|MCP protocol| Server[MCP Server]
  Server --> API[External API / data]
  Host --> LLM[LLM]
```

## Code examples

- [examples/mcp](../examples/mcp/) — stub server outline (tools list + handler shape)
- Threat model: [MCP Security](mcp-security.md)
- Loop that might call MCP tools: [examples/agents](../examples/agents/)
