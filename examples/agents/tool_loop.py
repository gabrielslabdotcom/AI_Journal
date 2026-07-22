"""Minimal tool-calling agent loop (fake LLM + two tools)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class ToolCall:
    name: str
    args: dict[str, Any]


TOOLS: dict[str, Callable[..., str]] = {
    "get_weather": lambda city: f"Weather in {city}: 72F, clear",
    "add": lambda a, b: str(int(a) + int(b)),
}


def call_llm(messages: list[dict[str, str]]) -> str | ToolCall:
    """Stand-in for a model that returns text or a tool call."""
    last = messages[-1]["content"].lower()
    if messages[-1]["role"] == "tool":
        return f"Final answer based on tool result: {messages[-1]['content']}"
    if "weather" in last:
        return ToolCall("get_weather", {"city": "Boston"})
    if "add" in last or "+" in last:
        return ToolCall("add", {"a": 2, "b": 3})
    return "Final answer: I need a weather or add request."


def run_agent(user_goal: str, max_steps: int = 5) -> str:
    messages = [{"role": "user", "content": user_goal}]
    for _ in range(max_steps):
        decision = call_llm(messages)
        if isinstance(decision, ToolCall):
            fn = TOOLS[decision.name]
            result = fn(**decision.args)
            messages.append(
                {
                    "role": "tool",
                    "content": f"{decision.name}({decision.args}) -> {result}",
                }
            )
            continue
        return decision
    return "Stopped: max steps reached"


def main() -> None:
    print(run_agent("What's the weather in Boston?"))
    print(run_agent("Please add 2 + 3"))


if __name__ == "__main__":
    main()
