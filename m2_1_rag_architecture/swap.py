"""
swap.py - change what a RAG system knows, without touching the model.

WHY THIS FILE EXISTS
The two pipelines meet in one place: the store. So if you replace only the
store, the answers should change, even though the model is exactly the same.
This script tests that on your computer.

The idea comes from the paper that named RAG. The authors swapped a 2016
Wikipedia index for a 2018 one and asked about world leaders:
Lewis et al., 2020, section 4.5, https://arxiv.org/abs/2005.11401

    python swap.py        (same setup as trace.py)

The shop and both versions of its rules are made up.
"""
from trace import TEXT, embed, generate, search, split, store

QUESTION = "How long do I have to return something?"
OLD = "within 30 days of delivery"
NEW = "within 14 days of delivery"


def build(text, name):
    """The whole indexing pipeline: document in, store out."""
    chunks = split(text)
    return store(chunks, embed(chunks, "search_document"), name)


def ask(db):
    """The whole query pipeline: question in, answer out."""
    vector = embed([QUESTION], "search_query")
    return generate(QUESTION, search(db, vector, 2))


if __name__ == "__main__":
    assert OLD in TEXT, "handbook.md no longer contains the sentence we change"
    old_store = build(TEXT, "old_rules")
    new_store = build(TEXT.replace(OLD, NEW), "new_rules")

    print(f"Q  {QUESTION}\n")
    print(f"old store   {ask(old_store)}")
    print(f"new store   {ask(new_store)}")
    print(f"old again   {ask(old_store)}")
