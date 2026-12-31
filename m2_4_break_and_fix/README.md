# Module 2.4 - Break it and fix it

**First time here?** Do the [one-time setup](../README.md#before-you-start): Python, Ollama and two models.

Four ways a RAG system goes wrong, and one question that finds the fault.

```bash
python broken.py stale      # the document changed, the index did not
python broken.py missing    # the answer is not in the document
python broken.py case1      # solve it before you read the code
python broken.py case2      # solve it before you read the code
```

**Did it read the right chunk?**

- **No:** the fault is before the model. Check the document, chunks, index and search.
- **Yes:** the fault is at the model. Check the prompt first, then the model.

**Exercise.** Run `case1` and `case2`, decide where each one failed, then find
the line marked `SPOILER` in the code. After that, repair both.
