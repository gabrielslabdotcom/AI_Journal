"""Stub MCP-style tool server: list tools + dispatch handlers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class Tool:
    name: str
    description: str
    handler: Callable[[dict[str, Any]], str]


def echo_handler(args: dict[str, Any]) -> str:
    message = args.get("message")
    if not isinstance(message, str) or not message.strip():
        raise ValueError("message must be a non-empty string")
    # Security: never echo secrets from env into model context.
    return f"echo: {message}"


TOOLS = [
    Tool(
        name="echo",
        description="Return the provided message (demo tool).",
        handler=echo_handler,
    )
]


def list_tools() -> list[dict[str, str]]:
    return [{"name": t.name, "description": t.description} for t in TOOLS]


def call_tool(name: str, arguments: dict[str, Any]) -> str:
    for tool in TOOLS:
        if tool.name == name:
            return tool.handler(arguments)
    raise KeyError(f"unknown tool: {name}")


def main() -> None:
    print("tools:", list_tools())
    print(call_tool("echo", {"message": "hello from MCP stub"}))


if __name__ == "__main__":
    main()
