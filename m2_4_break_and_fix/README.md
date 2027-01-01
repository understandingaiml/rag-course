# Module 2.4 - Break it and fix it

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

A RAG system gave a wrong answer. Follow one fact through it, and the first
"NO" names the guilty part.

```bash
python detective.py         # four wrong answers, four guilty parts
python detective.py fixed   # the same questions, after each repair
```

| the fact is in... | if not, fix |
|---|---|
| the handbook | the document: write it down, and let the model say "I do not know" |
| the index | build the index again after every edit |
| the search result | bring back more pages (`k`), or improve the search |
| the answer | the prompt first, then the model |

The single cases, to solve before you read the code:

```bash
python broken.py stale      # the document changed, the index did not
python broken.py missing    # the answer is not in the document
python broken.py case1
python broken.py case2
```

**Did it read the right chunk?**

- **No:** the fault is before the model. Check the document, chunks, index and search.
- **Yes:** the fault is at the model. Check the prompt first, then the model.

**Exercise.** Run `case1` and `case2`, decide where each one failed, then find
the line marked `SPOILER` in the code. After that, repair both.
