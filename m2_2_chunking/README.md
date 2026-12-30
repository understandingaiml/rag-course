# Module 2.2 - How chunks are made

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

Four ways to cut a document, and what each does to the answer.

```bash
pip install ollama chromadb
ollama pull qwen3:14b && ollama pull nomic-embed-text
python chunks.py hand      # one sentence, small enough to check by hand
python chunks.py compare   # the shop handbook, one question, every method
```

| method | rule |
|---|---|
| fixed size | take `size` characters, move forward, repeat |
| overlap | the same, but `step = size - overlap` |
| recursive | paragraphs, then lines, then sentences, then words; go smaller only when a piece is still too long |
| by heading | one chunk per section |

This is one question on one small document. It shows how a method can fail, not
which method is best.

**Exercise.** On paper, cut "Refunds take 5 working days." with size 10 and
overlap 4. Then change the sentence in `hand()` and check yourself.
