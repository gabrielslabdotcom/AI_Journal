"""Toy RAG: retrieve chunks, then build an augmented prompt string."""

from __future__ import annotations

import re

CHUNKS = [
    {"id": "c1", "text": "Password resets are handled at https://example.com/reset."},
    {"id": "c2", "text": "VPN access requires MFA enrolled in the company portal."},
    {"id": "c3", "text": "The cafeteria menu changes every Monday."},
]


def tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def retrieve(question: str, k: int = 2) -> list[dict]:
    q = tokenize(question)
    scored = []
    for chunk in CHUNKS:
        overlap = len(q & tokenize(chunk["text"]))
        scored.append((overlap, chunk))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [chunk for score, chunk in scored[:k] if score > 0]


def build_prompt(question: str, chunks: list[dict]) -> str:
    context = "\n".join(f"[{c['id']}] {c['text']}" for c in chunks)
    return (
        "Answer using only the context. Cite chunk ids.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\n"
    )


def main() -> None:
    question = "How do I reset my password?"
    chunks = retrieve(question)
    prompt = build_prompt(question, chunks)
    print("Retrieved:", [c["id"] for c in chunks])
    print("--- prompt sent to LLM ---")
    print(prompt)
    # In production: client.chat(messages=[{"role": "user", "content": prompt}])


if __name__ == "__main__":
    main()
