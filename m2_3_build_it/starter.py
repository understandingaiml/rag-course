"""
starter.py - the same system as rag.py, with three gaps for you to fill.

    python check.py      # tells you which gaps are right

Each gap is one line. Replace the `...` and nothing else.
"""
import sys
from pathlib import Path

import chromadb
import ollama

CHAT, EMBED = "qwen3:14b", "nomic-embed-text"
TEXT = (Path(__file__).parent / "handbook.md").read_text()


def split(text):
    # GAP 1: return a list of chunks, one for each heading that starts with "# "
    return ...


def embed(texts, task):
    labelled = [f"{task}: {t}" for t in texts]
    return ollama.embed(model=EMBED, input=labelled).embeddings


def index(chunks):
    db = chromadb.Client().get_or_create_collection(
        "handbook", metadata={"hnsw:space": "cosine"})
    db.upsert(ids=[str(i) for i in range(len(chunks))],
              documents=chunks,
              embeddings=embed(chunks, "search_document"))
    return db


def search(db, question, k=2):
    # GAP 2: turn the question into a vector. Which label does a question need?
    vector = ...
    return db.query(query_embeddings=vector, n_results=k)["documents"][0]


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
    db = index(split(TEXT))
    found = search(db, question)
    print("answer:", generate(question, found))
    print("read  :", ", ".join(chunk.splitlines()[0] for chunk in found))
