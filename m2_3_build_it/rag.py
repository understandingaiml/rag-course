"""
rag.py - a complete RAG system in one small file. No vector database: the
search is done by hand, so you can see every step.

    python rag.py "Is water damage covered?"

Build it yourself first: open starter.py, fill the three gaps, run check.py.
"""
import math
import sys
from pathlib import Path

import ollama

CHAT, EMBED = "qwen3:14b", "nomic-embed-text"
TEXT = (Path(__file__).parent / "handbook.md").read_text()


def split(text):
    return ["# " + part.strip() for part in text.split("# ") if part.strip()]


def embed(texts, task):
    """Text in, numbers out. This model wants to know what each text is for."""
    labelled = [f"{task}: {t}" for t in texts]
    return ollama.embed(model=EMBED, input=labelled).embeddings


def index(chunks):
    """Keep every chunk together with its own numbers."""
    return list(zip(chunks, embed(chunks, "search_document")))


def closeness(a, b):
    """Cosine similarity: 1 means the same direction, 0 means nothing in common."""
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))


def search(store, question, k=2):
    q = embed([question], "search_query")[0]
    ranked = sorted(store, key=lambda pair: closeness(q, pair[1]), reverse=True)
    return [chunk for chunk, vector in ranked[:k]]


def generate(question, found):
    context = "\n\n".join(found)
    prompt = (f"Use only this context. If it does not contain the answer, "
              f"say you do not know.\n\n{context}\n\n"
              f"Question: {question} Answer in one short sentence.")
    reply = ollama.chat(model=CHAT, think=False, options={"temperature": 0},
                        messages=[{"role": "user", "content": prompt}])
    return reply.message.content.strip()


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "Is water damage covered?"
    found = search(index(split(TEXT)), question)
    print("answer:", generate(question, found))
    print("read  :", ", ".join(chunk.splitlines()[0] for chunk in found))
