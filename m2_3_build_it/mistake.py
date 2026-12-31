"""
mistake.py - one small mistake that gives no error at all.

    python mistake.py

A store matches ids, texts and vectors by position. Here the vectors go in the
wrong order, so every text carries another text's meaning.
"""
import chromadb

from rag import TEXT, embed, generate, search, split

chunks = split(TEXT)
vectors = embed(chunks, "search_document")
ids = [str(i) for i in range(len(chunks))]

for name, order in (("right order", vectors), ("wrong order", vectors[::-1])):
    db = chromadb.Client().get_or_create_collection(name.replace(" ", "-"), metadata={"hnsw:space": "cosine"})
    db.upsert(ids=ids, documents=chunks, embeddings=order)
    print(name)
    for question in ("Is water damage covered?", "How long is the warranty?"):
        found = search(db, question)
        print("  Q     :", question)
        print("  answer:", generate(question, found))
        print("  read  :", ", ".join(chunk.splitlines()[0] for chunk in found))
