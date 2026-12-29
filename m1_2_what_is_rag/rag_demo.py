"""
rag_demo.py — the same model, the same question, with and without retrieval.

The document is PEP 790, the Python 3.15 release schedule (public domain).
Python 3.15 shipped after this model was trained, so the model cannot know the
date. We ask once cold, then again after retrieving the relevant paragraphs.

    pip install ollama chromadb
    ollama pull qwen3:14b && ollama pull nomic-embed-text
    python rag_demo.py        # fetch 4 passages: correct
    python rag_demo.py 3      # fetch 3: the right one ranks 4th, so it is missed

You are not expected to follow every line yet. Modules 1.3 and 1.4 build it.
"""
import sys
from pathlib import Path

import chromadb
import ollama

CHAT, EMBED = "qwen3:14b", "nomic-embed-text"
TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 4      # how many passages to fetch
QUESTION = "On what date was Python 3.15.0 final released?"


def ask(prompt: str) -> str:
    reply = ollama.chat(model=CHAT, think=False, options={"temperature": 0},
                        messages=[{"role": "user", "content": prompt}])
    return reply.message.content.strip()


def embed(texts: list[str]) -> list:
    return ollama.embed(model=EMBED, input=texts).embeddings


text = (Path(__file__).parent / "pep-0790.rst").read_text()
chunks = [c.strip() for c in text.split("\n\n") if len(c.strip()) > 40]
store = chromadb.Client().create_collection("pep790", metadata={"hnsw:space": "cosine"})
store.add(ids=[str(i) for i in range(len(chunks))], documents=chunks,
          embeddings=embed(["search_document: " + c for c in chunks]))

print(f"question : {QUESTION}\n")
print("WITHOUT retrieval")
print(f"  {ask(QUESTION + ' Answer in one short sentence.')}\n")

found = store.query(query_embeddings=embed(["search_query: " + QUESTION]), n_results=TOP)
context = "\n\n".join(found["documents"][0])
print(f"WITH retrieval   ({TOP} of {len(chunks)} passages from PEP 790)")
print("  " + ask(f"Use only this context:\n\n{context}\n\nQuestion: {QUESTION} "
                 "Answer in one short sentence."))
