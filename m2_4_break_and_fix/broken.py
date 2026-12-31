"""
broken.py - RAG systems that go wrong. Find the step that failed.

    python broken.py stale      # the document changed, the index did not
    python broken.py missing    # the answer is not in the document
    python broken.py case1      # bad answer: before the model, or at the model?
    python broken.py case2      # bad answer: before the model, or at the model?
"""
import sys
from pathlib import Path

import chromadb
import ollama

CHAT, EMBED = "qwen3:14b", "nomic-embed-text"
TEXT = (Path(__file__).parent / "handbook.md").read_text()
RULE = " If the context does not contain the answer, say you do not know."


def split(text):
    return ["# " + part.strip() for part in text.split("# ") if part.strip()]


def embed(texts, task):
    return ollama.embed(model=EMBED, input=[f"{task}: {t}" for t in texts]).embeddings


def index(chunks):
    client = chromadb.Client()
    if "handbook" in [c.name for c in client.list_collections()]:
        client.delete_collection("handbook")          # start clean every time
    db = client.create_collection("handbook", metadata={"hnsw:space": "cosine"})
    db.add(ids=[str(i) for i in range(len(chunks))], documents=chunks,
           embeddings=embed(chunks, "search_document"))
    return db


def search(db, question, k=2):
    return db.query(query_embeddings=embed([question], "search_query"),
                    n_results=k)["documents"][0]


def generate(question, found, rule=""):
    prompt = "Use only this context:\n\n" + "\n\n".join(found) if found else ""
    prompt += f"\n\nQuestion: {question} Answer in one short sentence.{rule}"
    reply = ollama.chat(model=CHAT, think=False, options={"temperature": 0},
                        messages=[{"role": "user", "content": prompt}])
    return reply.message.content.strip()


def headings(found):
    return ", ".join(chunk.splitlines()[0] for chunk in found)


def stale():
    question = "How many days do I have to return a product?"
    db = index(split(TEXT))
    edited = TEXT.replace("within 30 days", "within 14 days")
    print("handbook.md edited: 30 days -> 14 days\n")
    print("index not rebuilt :", generate(question, search(db, question)))
    print("index rebuilt     :", generate(question, search(index(split(edited)), question)))


def missing():
    question = "Do you ship to Canada?"
    found = search(index(split(TEXT)), question)
    print(f"Q: {question}\n\nfound: {headings(found)}\n")
    print("plain prompt    :", generate(question, found))
    print("with a way out  :", generate(question, found, RULE))


def case1():
    question = "Can I pay with a credit card?"
    chunks = [c for c in split(TEXT) if not c.startswith("# Payments")]   # SPOILER
    found = search(index(chunks), question)
    print(f"Q: {question}\nanswer: {generate(question, found)}\nfound : {headings(found)}")


def case2():
    question = "How long is the warranty?"
    found = search(index(split(TEXT)), question)
    answer = generate(question, [])                                       # SPOILER
    print(f"Q: {question}\nanswer: {answer}\nfound : {headings(found)}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "stale"
    {"stale": stale, "missing": missing, "case1": case1, "case2": case2}[mode]()
