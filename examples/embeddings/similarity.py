"""Toy embedding space: bag-of-words vectors + cosine similarity."""

from __future__ import annotations

import math
import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def embed(text: str, vocab: list[str]) -> list[float]:
    counts = Counter(tokenize(text))
    return [float(counts[token]) for token in vocab]


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def main() -> None:
    docs = [
        "reset my password please",
        "cannot log into my account",
        "what is the weather in tokyo",
    ]
    vocab = sorted({t for doc in docs for t in tokenize(doc)})
    query = "I forgot my login credentials"
    q = embed(query, vocab)

    ranked = sorted(
        ((cosine(q, embed(doc, vocab)), doc) for doc in docs),
        reverse=True,
    )
    print(f"query: {query!r}\n")
    for score, doc in ranked:
        print(f"{score:.3f}  {doc}")


if __name__ == "__main__":
    main()
