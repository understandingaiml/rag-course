"""
trace.py - follow one question through a RAG system, one step at a time.

WHY THIS FILE EXISTS
A normal RAG program shows you only the final answer. When that answer is
wrong, you cannot tell which step went wrong. This one prints what every step
received, what it produced, and how long it took.

    pip install ollama chromadb
    ollama pull qwen3:14b && ollama pull nomic-embed-text
    python trace.py

The document is handbook.md, a made-up shop's rules.
"""
import time
from pathlib import Path

import chromadb
import ollama

CHAT, EMBED = "qwen3:14b", "nomic-embed-text"
TEXT = (Path(__file__).parent / "handbook.md").read_text()


# ---- the five functions, one for each kind of box in the diagram ----

def split(text):
    """Document in, list of chunks out. One chunk per heading."""
    return ["# " + part.strip() for part in text.split("# ") if part.strip()]


def embed(texts, task):
    """Texts in, one vector (a list of 768 numbers) out for each."""
    return ollama.embed(model=EMBED, input=[f"{task}: {t}" for t in texts]).embeddings


def store(chunks, vectors, name="handbook"):
    """Chunks and their vectors in, a searchable collection out."""
    db = chromadb.Client().create_collection(
        name, metadata={"hnsw:space": "cosine"})
    db.add(ids=[str(i) for i in range(len(chunks))],
           documents=chunks, embeddings=vectors)
    return db


def search(db, vector, k):
    """Question vector in, the k nearest chunks out."""
    return db.query(query_embeddings=vector, n_results=k)["documents"][0]


def generate(question, found):
    """Question and chunks in, a written answer out."""
    prompt = "Use only this context:\n\n" + "\n\n".join(found)
    prompt += f"\n\nQuestion: {question} Answer in one short sentence."
    reply = ollama.chat(model=CHAT, think=False, options={"temperature": 0},
                        messages=[{"role": "user", "content": prompt}])
    return reply.message.content.strip()


# ---- the tracer: run a step, time it, show what came out ----

def step(name, fn, show):
    start = time.perf_counter()
    result = fn()
    ms = (time.perf_counter() - start) * 1000
    print(f"  {name:<9}{ms:5.0f} ms   {show(result)}")
    return result


if __name__ == "__main__":
    question = "How long do I have to return something?"
    embed(["warm up"], "search_query"); generate("Hi", ["Hi"])   # load both models first

    print("INDEXING  (once, before any question)")
    chunks = step("split", lambda: split(TEXT), lambda r: f"{len(r)} chunks")
    vectors = step("embed", lambda: embed(chunks, "search_document"),
                   lambda r: f"{len(r)} vectors, {len(r[0])} numbers each")
    db = step("store", lambda: store(chunks, vectors), lambda r: f"{r.count()} chunks saved")

    print(f"\nQUERY  (every question)\n  {question}")
    vector = step("embed", lambda: embed([question], "search_query"),
                  lambda r: f"{len(r)} vector, {len(r[0])} numbers")
    found = step("search", lambda: search(db, vector, 2),
                 lambda r: "found: " + ", ".join(c.splitlines()[0] for c in r))
    step("generate", lambda: generate(question, found), lambda r: r)
