# Module 2.6 - The same RAG in LangChain

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.
Set up before this lesson came out? Run `pip install -r requirements.txt` again, from the `rag-course` folder.

The system from Module 2.3, built again with LangChain.

```bash
python chain.py "Is water damage covered?"
python labels.py         # one thing LangChain does not do for you
```

| your step in 2.3 | the LangChain part |
|---|---|
| `split` | `MarkdownHeaderTextSplitter` |
| `embed` | `OllamaEmbeddings` |
| `index` | `Chroma.from_documents` |
| `search` | `store.as_retriever` |
| `generate` | prompt, then model, then `StrOutputParser` |

Both versions gave the same answer to all six questions we asked. In two of the
six, the second chunk they read was different, because `OllamaEmbeddings` does
not add the labels that `nomic-embed-text` was trained with. `labels.py` adds
them and gets the same chunks as our own version.

**Exercise.** This question needs two chunks, one about shipping and one about
payments. Ask it, then change `k` from 2 to 1 in `chain.py` and ask again.

```bash
python chain.py "How much is express shipping, and can I pay cash on delivery?"
```
