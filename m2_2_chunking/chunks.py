"""
chunks.py - four ways to cut a document, and what each one does to the answer.

    pip install ollama chromadb
    ollama pull qwen3:14b && ollama pull nomic-embed-text
    python chunks.py hand      # one sentence, small enough to check by hand
    python chunks.py compare   # the shop handbook, one question, every method
"""
import sys
from pathlib import Path

CHAT, EMBED = "qwen3:14b", "nomic-embed-text"
TEXT = (Path(__file__).parent / "handbook.md").read_text()
QUESTION = "I bought shoes in the sale a week ago. Can I return them?"


def fixed(text, size, overlap=0):
    """Take `size` characters, move forward by size - overlap, repeat."""
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]


def recursive(text, limit, separators=("\n\n", "\n", ". ", " ")):
    """Split at the biggest natural break. Only pieces still too long go deeper."""
    if len(text) <= limit:
        return [text]
    if not separators:
        return fixed(text, limit)
    pieces = text.split(separators[0])
    pieces = [p + separators[0] for p in pieces[:-1]] + pieces[-1:]
    chunks, current = [], ""
    for piece in pieces:
        if len(current) + len(piece) <= limit:
            current += piece                      # still fits: keep it together
            continue
        chunks.append(current)
        current = ""
        if len(piece) > limit:
            chunks += recursive(piece, limit, separators[1:])
        else:
            current = piece
    return [c for c in chunks + [current] if c.strip()]


def by_heading(text):
    """One chunk per section."""
    return ["# " + part.strip() for part in text.split("# ") if part.strip()]


def answer(chunks, k):
    """Embed, store, search and generate: the same steps as trace.py in 2.1."""
    import chromadb
    import ollama

    def embed(texts, task):
        return ollama.embed(model=EMBED,
                            input=[f"{task}: {t}" for t in texts]).embeddings

    client = chromadb.Client()
    if "chunks" in [c.name for c in client.list_collections()]:
        client.delete_collection("chunks")
    db = client.create_collection("chunks", metadata={"hnsw:space": "cosine"})
    db.add(ids=[str(i) for i in range(len(chunks))], documents=chunks,
           embeddings=embed(chunks, "search_document"))
    found = db.query(query_embeddings=embed([QUESTION], "search_query"),
                     n_results=k)["documents"][0]
    prompt = "Use only this context:\n\n" + "\n\n".join(found)
    prompt += f"\n\nQuestion: {QUESTION} Answer in one short sentence."
    reply = ollama.chat(model=CHAT, think=False, options={"temperature": 0},
                        messages=[{"role": "user", "content": prompt}])
    return reply.message.content.strip()


def hand():
    sentence = "Sale items cannot be returned."
    print(f"{sentence}   ({len(sentence)} characters)")
    for size, overlap in ((10, 0), (10, 5)):
        print(f"\nsize {size}, overlap {overlap}, so step {size - overlap}")
        for n, chunk in enumerate(fixed(sentence, size, overlap)):
            print(f"  start {n * (size - overlap):>2}  [{chunk}]")


def compare():
    print(f"Q: {QUESTION}\n")
    for name, chunks, k in (
            ("fixed 120", fixed(TEXT, 120), 1),
            ("fixed 120, top 2", fixed(TEXT, 120), 2),
            ("overlap 20", fixed(TEXT, 120, 20), 1),
            ("overlap 40", fixed(TEXT, 120, 40), 1),
            ("overlap 60", fixed(TEXT, 120, 60), 1),
            ("recursive 120", recursive(TEXT, 120), 1),
            ("by heading", by_heading(TEXT), 1)):
        print(f"{name}: {len(chunks)} chunks\n  {answer(chunks, k)}")


if __name__ == "__main__":
    {"hand": hand, "compare": compare}[sys.argv[1] if len(sys.argv) > 1 else "hand"]()
