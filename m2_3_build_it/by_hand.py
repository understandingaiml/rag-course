"""
by_hand.py - how a computer decides that two texts are close.

    python by_hand.py

Part 1 uses two numbers per text, small enough for paper. Part 2 does the same
with the real numbers from the embedding model, and checks our answer against
Chroma, the vector database from lesson 2.1.
"""
import chromadb

from rag import TEXT, closeness, embed, split

# We made these numbers up: (how much about returning, how much about money)
question = (4, 3)                       # Can I get my money back?
for name, page in (("Refunds", (3, 4)), ("Payments", (0, 5)), ("Refunds, twice as long", (6, 8))):
    print(f"{closeness(question, page):.2f}  {name} {page}")

ask = "How long do I have to return something?"
chunks = split(TEXT)
vectors = embed(chunks, "search_document")
q = embed([ask], "search_query")[0]
ours = sorted(((closeness(q, v), c.splitlines()[0]) for c, v in zip(chunks, vectors)), reverse=True)

db = chromadb.Client().get_or_create_collection("check", metadata={"hnsw:space": "cosine"})
db.upsert(ids=[str(i) for i in range(len(chunks))], documents=chunks, embeddings=vectors)
hit = db.query(query_embeddings=[q], n_results=len(chunks))
chroma = {d.splitlines()[0]: 1 - far for d, far in zip(hit["documents"][0], hit["distances"][0])}

print(f"\n{len(q)} numbers each. Q: {ask}")
print(f"  {'':12} ours   Chroma")
for score, name in ours:
    print(f"  {name:12} {score:.3f}  {chroma[name]:.3f}")
