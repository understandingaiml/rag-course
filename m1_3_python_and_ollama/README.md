# Module 1.3 — Python and Ollama

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

One function that asks a local model, and proof that a line of context changes the answer.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install ollama
ollama pull qwen3:14b
python ask.py
```

On a smaller machine, pull a smaller model and change `MODEL` in `ask.py`. Its answers may differ from the video.
