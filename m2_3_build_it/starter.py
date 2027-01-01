"""
starter.py - the same system as rag.py, with three gaps for you to fill.

    python check.py      # tells you which gaps are right

Each gap is one line. Replace the `...` and nothing else.
"""
import math
import sys
from pathlib import Path

import ollama

CHAT, EMBED = "qwen3:14b", "nomic-embed-text"
TEXT = (Path(__file__).parent / "handbook.md").read_text()


def split(text):
    # GAP 1: return a list of chunks, one for each heading that starts with "# "
    return ...


def embed(texts, task):
    """Text in, numbers out. This model wants to know what each text is for."""
    labelled = [f"{task}: {t}" for t in texts]
    return ollama.embed(model=EMBED, input=labelled).embeddings


def index(chunks):
    """Keep every chunk together with its own numbers."""
    return list(zip(chunks, embed(chunks, "search_document")))


def closeness(a, b):
    """Cosine similarity: 1 means the same direction, 0 means nothing in common."""
    # GAP 2: multiply the numbers in pairs, then add everything up
    dot = ...
    return dot / (math.hypot(*a) * math.hypot(*b))


def search(store, question, k=2):
    q = embed([question], "search_query")[0]
    ranked = sorted(store, key=lambda pair: closeness(q, pair[1]), reverse=True)
    return [chunk for chunk, vector in ranked[:k]]


def generate(question, found):
    # GAP 3: join the chunks that were found into one piece of text
    context = ...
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
