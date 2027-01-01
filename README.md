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

| you need | why | check it |
|---|---|---|
| Python 3.9 or newer | runs the scripts | `python3 --version` |
| [Ollama](https://ollama.com/download), installed and running | runs the AI models on your computer | `ollama list` |
| About 11 GB of free disk space | two models and the Python packages | |
| Internet, for the setup only | the scripts run offline afterwards | |

No API key and no paid account. Mac, Windows and Linux can all run Ollama. The
output in the videos comes from a Mac with 24 GB of memory.

### Set up once

```bash
git clone https://github.com/understandingaiml/rag-course.git
cd rag-course
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen3:14b
ollama pull nomic-embed-text
```

On Windows, use `python` instead of `python3`, and `.venv\Scripts\activate`
instead of the `source` line. No git? Use the green **Code** button on this
page, then **Download ZIP**.

### 16 GB of memory or less?

`qwen3:14b` is a 9.3 GB download and may be slow or fail to load. Pull a smaller
one, such as `ollama pull qwen3:4b`, and put its name in place of `qwen3:14b`
near the top of each script. Its answers may differ from the video.

### Run a lesson

```bash
cd m2_1_rag_architecture
python trace.py
```

Every folder has its own README with the commands and an explanation.

### If something goes wrong

| message | fix |
|---|---|
| `No module named ollama` | turn the environment on again: `source .venv/bin/activate` |
| `Failed to connect to Ollama` | open the Ollama app, or run `ollama serve` in another terminal |
| `model ... not found` | run `ollama pull` with that model's name |

## Modules

| module | folder | what it does | needs |
|---|---|---|---|
| 1.1 — What is a knowledge cutoff? | [`m1_1_knowledge_cutoff/`](m1_1_knowledge_cutoff/) | measures how far behind your own model is | standard library only |
| 1.2 — What is RAG? | [`m1_2_what_is_rag/`](m1_2_what_is_rag/) | same question with and without retrieval | `ollama`, `chromadb` |
| 1.3 — Python and Ollama | [`m1_3_python_and_ollama/`](m1_3_python_and_ollama/) | one function that asks a local model | `ollama` |
| 1.4 — Your first retrieval | [`m1_4_first_retrieval/`](m1_4_first_retrieval/) | embeds five notes and finds the nearest | `ollama`, `chromadb` |
| 2.1 — How a RAG system is built | [`m2_1_rag_architecture/`](m2_1_rag_architecture/) | prints what every step produces, then changes what RAG knows by swapping the store | `ollama`, `chromadb` |
| 2.2 — How chunks are made | [`m2_2_chunking/`](m2_2_chunking/) | cuts one document four ways and compares the answers | `ollama`, `chromadb` |
| 2.3 — Build it yourself | [`m2_3_build_it/`](m2_3_build_it/) | a whole RAG system with three gaps to fill, a checker, and cosine similarity by hand | `ollama`, `chromadb` |
| 2.4 — Break it and fix it | [`m2_4_break_and_fix/`](m2_4_break_and_fix/) | a detective script that follows one fact and names the part that lost it | `ollama`, `chromadb` |
| 2.5 — Do you need a framework? | [`m2_5_framework/`](m2_5_framework/) | counts what each version installs, and helps you choose | everything in `requirements.txt` |
| 2.6 — The same RAG in LangChain | [`m2_6_langchain/`](m2_6_langchain/) | the 2.3 system in LangChain, and the label it leaves out | the `langchain-*` packages in `requirements.txt` |

More modules land as the videos publish.

## Licence

[MIT](LICENSE) — use it, change it, teach from it, ship it.
