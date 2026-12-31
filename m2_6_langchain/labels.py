"""
labels.py - does the missing label change what LangChain finds?

    python labels.py

nomic-embed-text was trained with a label in front of every text. LangChain's
OllamaEmbeddings does not add one, so here we add it ourselves and compare.
"""
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from chain import chunks


class Labelled(OllamaEmbeddings):
    def embed_documents(self, texts):
        return super().embed_documents([f"search_document: {t}" for t in texts])

    def embed_query(self, text):
        return super().embed_documents([f"search_query: {text}"])[0]


def read(embedder, name, question):
    store = Chroma.from_documents(chunks, embedder(model="nomic-embed-text"),
                                  collection_name=name, ids=[str(i) for i in range(len(chunks))],
                                  collection_metadata={"hnsw:space": "cosine"})
    found = store.similarity_search(question, k=2)
    return ", ".join("# " + chunk.metadata["heading"] for chunk in found)


if __name__ == "__main__":
    for question in ("Is water damage covered?", "Can I pay with a credit card?"):
        print("Q:", question)
        print("  no label  :", read(OllamaEmbeddings, "plain", question))
        print("  with label:", read(Labelled, "labelled", question))
