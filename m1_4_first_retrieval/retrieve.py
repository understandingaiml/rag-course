"""
retrieve.py — turn sentences into vectors, store them, fetch the nearest.

    pip install ollama chromadb
    ollama pull nomic-embed-text
    python retrieve.py
"""
import chromadb
import ollama

NOTES = [
    "Python 3.15.0 final was released on 9 October 2026.",
    "Python 3.15 gets bugfix updates for two years.",
    "Ollama listens on port 11434.",
    "A model's weights are frozen when training ends.",
    "Ginger and cardamom make a good cup of chai.",
]


def embed(texts, task):
    texts = [f"{task}: {t}" for t in texts]
    return ollama.embed(model="nomic-embed-text", input=texts).embeddings


def build_store():
    store = chromadb.Client().create_collection(
        "notes", metadata={"hnsw:space": "cosine"})
    store.add(ids=[str(i) for i in range(len(NOTES))],
              documents=NOTES,
              embeddings=embed(NOTES, "search_document"))
    return store


if __name__ == "__main__":
    store = build_store()
    question = "When did the newest Python come out?"
    vector = embed([question], "search_query")
    print(f"{store.count()} notes stored, {len(vector[0])} numbers each\n")
    print("question:", question)

    hits = store.query(query_embeddings=vector, n_results=len(NOTES))
    for text, distance in zip(hits["documents"][0], hits["distances"][0]):
        print(f"  {1 - distance:.2f}  {text}")
