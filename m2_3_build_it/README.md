# Module 2.3 - Build it yourself

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

A complete RAG system in one small file, with the search written by hand, and an
exercise to build it yourself.

| file | what it is |
|---|---|
| `starter.py` | **start here**: the same system with three gaps, one line each |
| `check.py` | tells you which gaps are right |
| `rag.py` | the finished version |
| `by_hand.py` | the search sum on two numbers, then on 768, checked against Chroma |
| `order.py` | does it matter where the right page sits in the prompt? |
| `mistake.py` | one mistake that gives no error at all |

```bash
python check.py          # fill a gap in starter.py, then run this again
python rag.py "Is water damage covered?"
python by_hand.py
python order.py
python mistake.py
```

## The algorithm: cosine similarity

An embedding model turns a text into a list of numbers. Think of the list as an
arrow. Two texts with a similar meaning point in a similar direction.

```
question (4, 3)    Refunds (3, 4)

1. multiply in pairs and add    4 x 3 + 3 x 4 = 24
2. multiply the two lengths     5 x 5 = 25
3. divide                       24 / 25 = 0.96
```

1 means the same direction, 0 means nothing in common. The length of the arrow
does not matter: `(6, 8)` also scores 0.96. The real numbers have no names, and
there are 768 of them, but the sum is the same one.

`rag.py` compares the question with every chunk. That is fine for six chunks and
slow for millions. Vector databases such as Chroma use an index that skips most
of the comparisons; Module 4.1 explains how.

## Three more decisions in the file

| function | decision |
|---|---|
| `embed` | label the text: `search_document` for a chunk, `search_query` for a question |
| `search` | `k`, how many chunks to read |
| `generate` | let the model say it does not know |

On our six short chunks, `order.py` finds no difference between first, middle and
last. With 20 documents, Liu et al., 2023,
[Lost in the Middle](https://arxiv.org/abs/2307.03172), measured 75.8%, 53.8% and
63.2% correct for GPT-3.5-Turbo.

**Exercise.** Replace `handbook.md` with a page of your own notes that uses `# `
headings, then ask `rag.py` three questions. Ask one your notes cannot answer.
Keep this version: you will build on it in the case project.
