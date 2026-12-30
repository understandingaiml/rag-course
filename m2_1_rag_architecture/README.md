# Module 2.1 - How a RAG system is built

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

A normal RAG program shows only the final answer. When it is wrong, you cannot
tell which step went wrong. `trace.py` runs the same RAG but prints what each
step received, produced, and how long it took.

```bash
pip install ollama chromadb
ollama pull qwen3:14b && ollama pull nomic-embed-text
python trace.py
```

| function | in | out |
|---|---|---|
| `split` | document | chunks |
| `embed` | text | a vector of 768 numbers |
| `store` | chunks and vectors | a Chroma collection |
| `search` | question vector | the nearest chunks |
| `generate` | question and chunks | an answer |

`step` runs one of these, times it and prints the result.

Your timings will differ, and so may the exact wording of the answer.

**Exercise.** Change the question to "Is water damage covered?". Before you run
it, predict which two headings `search` will find.
