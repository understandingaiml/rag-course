"""
chain.py - the RAG system from Module 2.3, built again with LangChain.

    python chain.py "Is water damage covered?"
"""
import sys
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import MarkdownHeaderTextSplitter

TEXT = (Path(__file__).parent / "handbook.md").read_text()

splitter = MarkdownHeaderTextSplitter([("#", "heading")], strip_headers=False)
chunks = splitter.split_text(TEXT)

store = Chroma.from_documents(chunks, OllamaEmbeddings(model="nomic-embed-text"),
                              collection_metadata={"hnsw:space": "cosine"})
retriever = store.as_retriever(search_kwargs={"k": 2})

prompt = ChatPromptTemplate.from_template(
    """Use only this context. If it does not contain the answer, say you do not know.

{context}

Question: {question} Answer in one short sentence.""")
model = ChatOllama(model="qwen3:14b", temperature=0, reasoning=False)
answer = prompt | model | StrOutputParser()


def ask(question):
    found = retriever.invoke(question)
    context = "\n\n".join(chunk.page_content for chunk in found)
    return answer.invoke({"context": context, "question": question}), found


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "Is water damage covered?"
    reply, found = ask(question)
    print("answer:", reply)
    print("read  :", ", ".join("# " + chunk.metadata["heading"] for chunk in found))
