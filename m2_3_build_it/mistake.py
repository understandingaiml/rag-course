"""
mistake.py - one small mistake that gives no error at all.

    python mistake.py

Every chunk must stay with its own numbers. Here the numbers are reversed, so
each chunk carries another chunk's meaning.
"""
from rag import TEXT, embed, generate, search, split

chunks = split(TEXT)
vectors = embed(chunks, "search_document")

for name, order in (("right order", vectors), ("wrong order", vectors[::-1])):
    store = list(zip(chunks, order))
    print(name)
    for question in ("Is water damage covered?", "How long is the warranty?"):
        found = search(store, question)
        print("  Q     :", question)
        print("  answer:", generate(question, found))
        print("  read  :", ", ".join(chunk.splitlines()[0] for chunk in found))
