# Module 2.3 - Build it yourself

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

A complete RAG system in one small file, and an exercise to build it yourself.

| file | what it is |
|---|---|
| `starter.py` | **start here**: the same system with three gaps, one line each |
| `check.py` | tells you which gaps are right |
| `rag.py` | the finished version |
| `mistake.py` | one mistake that gives no error at all |

```bash
python check.py          # fill a gap in starter.py, then run this again
python rag.py "Is water damage covered?"
python mistake.py
```

## The four decisions

| function | decision |
|---|---|
| `embed` | label the text: `search_document` for a chunk, `search_query` for a question |
| `index` | keep ids, chunks and vectors in the same order |
| `search` | `k`, how many chunks to read |
| `generate` | let the model say it does not know |

**Exercise.** Replace `handbook.md` with a page of your own notes that uses `# `
headings, then ask `rag.py` three questions. Ask one your notes cannot answer.
Keep this version: you will build on it in the case project.
