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

## Change what it knows

```bash
python swap.py
```

This builds two stores, one from the handbook as it is (30 days to return) and
one with a single sentence changed (14 days). The same question gets two
different answers from the same model.

The idea is from the paper that introduced RAG. The authors swapped a 2016
Wikipedia index for a 2018 one and asked about 82 world leaders: 4% correct on
the 2018 leaders with the old index, 68% with the new one
([Lewis et al., 2020](https://arxiv.org/abs/2005.11401), section 4.5). Ours is one question on
a made-up handbook, so it shows the idea and proves nothing by itself.

Your timings will differ, and so may the exact wording of the answer.

**Exercise.** Change the question to "Is water damage covered?". Before you run
it, predict which two headings `search` will find.
