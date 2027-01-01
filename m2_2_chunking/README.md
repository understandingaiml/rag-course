# Module 2.2 - How chunks are made

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

Four ways to cut a document, and what each does to the answer.

```bash
pip install ollama chromadb
ollama pull qwen3:14b && ollama pull nomic-embed-text
python chunks.py hand      # one sentence, small enough to check by hand
python chunks.py compare   # the shop handbook, one question, every method
python alone.py            # does a sentence make sense on its own? can search find it?
```

| method | rule |
|---|---|
| fixed size | take `size` characters, move forward, repeat |
| overlap | the same, but `step = size - overlap` |
| recursive | paragraphs, then lines, then sentences, then words; go smaller only when a piece is still too long |
| by heading | one chunk per section |

This is one question on one small document. It shows how a method can fail, not
which method is best.

`alone.py` searches the handbook sentence by sentence, first as written, then with
four sentences rewritten so each makes sense alone ("They take 5 working days"
becomes "Refunds take 5 working days"). It is four questions on one small page: a
hint, not a proof. The idea is tested at scale in Chen et al., 2023,
[Dense X Retrieval](https://arxiv.org/abs/2312.06648).

**Exercise.** On paper, cut "Refunds take 5 working days." with size 10 and
overlap 4. Then change the sentence in `hand()` and check yourself.
