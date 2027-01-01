# Module 2.5 - Do you need a framework?

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

The same RAG system can be cooked from scratch (Module 2.3) or from a ready kit
(Module 2.6). This lesson helps you choose.

```bash
python weigh.py      # how many packages each version installs
```

On our computer: 12 by hand, 81 once Chroma is added, 97 with LangChain. Most of
the 97 come from the database, not from LangChain. Your numbers may differ.

| choose | when |
|---|---|
| plain Python | one small system, and you want to understand every step |
| a framework | many file types, or you expect to swap models and databases |
| what your team uses | they already have one |

| option | what it says about itself (checked January 2027) | licence |
|---|---|---|
| [LangChain](https://github.com/langchain-ai/langchain) | a framework for agents and apps built on language models | MIT |
| [LlamaIndex](https://github.com/run-llama/llama_index) | document processing: parsing and extraction | MIT |
| [Haystack](https://github.com/deepset-ai/haystack) | pipelines you assemble from components | Apache 2.0 |

**Exercise.** Write down three things your own project must do. For each one, say
whether you would write it or take it from a kit, and why.
