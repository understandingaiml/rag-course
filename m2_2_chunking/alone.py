"""
alone.py - does a small chunk make sense on its own?

WHY THIS FILE EXISTS
Cut a document into single sentences and some of them lose their subject:
"They take 5 working days." Who are "they"? A search cannot know either.
This script searches the handbook twice, sentence by sentence. The second time,
four sentences are rewritten so that each one makes sense alone.

The idea comes from Chen et al., 2023, "Dense X Retrieval", which cut Wikipedia
into passages, sentences and self-contained facts: https://arxiv.org/abs/2312.06648

    python alone.py       (same setup as chunks.py; only the embedding model is used)

Rank 1 means the right sentence was found first.
"""
import re
from pathlib import Path

import ollama

EMBED = "nomic-embed-text"
TEXT = (Path(__file__).parent / "handbook.md").read_text()

# question, the sentence that answers it, the same fact written to stand alone
CASES = [
    ("How long does a refund take?",
     "They take 5 working days after we receive the item.",
     "Refunds take 5 working days after we receive the item."),
    ("Does the warranty cover water damage?",
     "Water damage is not covered.",
     "The warranty does not cover water damage."),
    ("What condition must a product be in to return it?",
     "The item must be unused and in its original box.",
     "To return a product, it must be unused and in its original box."),
    ("How do I contact support?",
     "Write to help@example.com with your order number.",
     "To contact support, write to help@example.com with your order number."),
]


def sentences(text):
    body = "\n".join(line for line in text.splitlines() if not line.startswith("#"))
    return [s.strip() for s in re.split(r"(?<=\.)\s+", body) if s.strip()]


def embed(texts, task):
    return ollama.embed(model=EMBED, input=[f"{task}: {t}" for t in texts]).embeddings


def rank(question, chunks, right):
    """Position of the right chunk when all chunks are sorted by similarity."""
    q = embed([question], "search_query")[0]
    vectors = embed(chunks, "search_document")
    score = [sum(a * b for a, b in zip(q, v)) for v in vectors]   # vectors have length 1
    return 1 + sum(s > score[chunks.index(right)] for s in score)


if __name__ == "__main__":
    plain = sentences(TEXT)
    swap = {old: new for _, old, new in CASES}
    assert all(old in plain for old in swap), "handbook.md has changed"
    alone = [swap.get(s, s) for s in plain]
    print(f"{len(plain)} sentences, each one its own chunk\n")
    for question, old, new in CASES:
        print(question)
        print(f"  as written      rank {rank(question, plain, old)}   {old}")
        print(f"  makes sense     rank {rank(question, alone, new)}   {new}")
