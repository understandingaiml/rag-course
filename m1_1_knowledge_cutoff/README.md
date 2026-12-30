# Module 1.1 — What is a knowledge cutoff?

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

`cutoff_probe.py` asks your local model three questions and compares its answers
against today's date. It reports the gap in months.

## Run it

```bash
ollama serve                 # in another terminal, if not already running
python cutoff_probe.py --model qwen3:14b
```

No installation step. **Standard library only** — `json`, `re`, `urllib`,
`datetime`. No API key, no paid service, no `pip install`.

## What you should see

The model names something it believes is recent, states a cutoff year, and does
it all in the same confident tone it uses for everything else. The script prints
the distance between that and reality.

## The detail worth copying

```python
NUM_PREDICT = 900
```

Reasoning models — `qwen3`, DeepSeek-R1 distils — spend tokens *thinking* before
they answer. Starve that budget and the model returns an **empty string with no
error at all**. An eighteen-character JSON reply needed roughly 600 tokens of
allowance to get out.

If you grade that empty reply as a wrong answer, you will report a confident
conclusion built on silence. The script treats it as inconclusive instead:

```python
@property
def empty(self) -> bool:
    """True when the model produced no answer at all.
    This must never be graded as a wrong answer."""
    return not self.text.strip()
```

That distinction — *wrong* versus *didn't answer* — is the difference between a
measurement and a guess.

## The diagrams from the video

**Why it cannot know** — text is collected up to a date, a training run turns it
into parameters, and the weights freeze. Note what is absent: no arrow goes back.

![Why it cannot know](diagrams/01_why_it_cannot_know.png)

**What RAG changes** — the weights stay frozen; language ability still comes from
them. What is added is a second path, where your question also reaches documents
written today, and those arrive inside the prompt as context.

![What RAG changes](diagrams/02_what_rag_changes.png)

The JSON beside each image is the spec it was rendered from.

## Source

Ollama HTTP API: <https://github.com/ollama/ollama/blob/main/docs/api.md>
