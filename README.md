# Understanding AI/ML — course code

Runnable code for the [Understanding AI/ML](https://youtube.com/@understandingaiml)
video course. Each module's folder holds the exact script shown on screen.

## The rule this repository is built on

**Every script here actually runs, and actually uses the library it claims to
teach.** No stubs, no functions that print a plausible-looking string and
return. If a lesson is about retrieval, its code retrieves. If you run a script
and it prints a number, that number came from a real computation on your
machine, not from a `print()` written to look convincing.

This matters because code that only *looks* like it works teaches you nothing,
and you cannot tell the difference by reading it. You can tell by running it.

## Before you start

Most modules need [Ollama](https://ollama.com) running locally:

```bash
ollama serve
ollama pull qwen3:14b
```

Nothing here needs a paid API key. The whole course runs on your own hardware.

## Modules

| module | folder | what it does | needs |
|---|---|---|---|
| 1.1 — What is a knowledge cutoff? | [`m1_1_knowledge_cutoff/`](m1_1_knowledge_cutoff/) | measures how far behind your own model is | standard library only |
| 1.2 — What is RAG? | [`m1_2_what_is_rag/`](m1_2_what_is_rag/) | same question with and without retrieval | `ollama`, `chromadb` |
| 1.3 — Python and Ollama | [`m1_3_python_and_ollama/`](m1_3_python_and_ollama/) | one function that asks a local model | `ollama` |
| 1.4 — Your first retrieval | [`m1_4_first_retrieval/`](m1_4_first_retrieval/) | embeds five notes and finds the nearest | `ollama`, `chromadb` |
| 2.1 — How a RAG system is built | [`m2_1_rag_architecture/`](m2_1_rag_architecture/) | prints what every step produces, and how long it takes | `ollama`, `chromadb` |
| 2.2 — How chunks are made | [`m2_2_chunking/`](m2_2_chunking/) | cuts one document four ways and compares the answers | `ollama`, `chromadb` |

More modules land as the videos publish.

## Licence

[MIT](LICENSE) — use it, change it, teach from it, ship it.
