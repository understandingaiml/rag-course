# Module 1.2 — What is RAG?

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

The same model and the same question, with and without retrieval.

```bash
pip install ollama chromadb
ollama pull qwen3:14b
ollama pull nomic-embed-text
python rag_demo.py      # fetches 4 passages: correct answer
python rag_demo.py 3    # fetches 3: the right passage ranks 4th, so it is missed
```

`pep-0790.rst` is PEP 790, the Python 3.15 release schedule, which is in the public domain.
You are not expected to follow every line yet. Modules 1.3 and 1.4 build the pieces.
