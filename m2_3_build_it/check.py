"""
check.py - tests your starter.py, one gap at a time.

    python check.py          # tests starter.py
    python check.py rag      # tests the finished version
"""
import importlib
import sys

QUESTION = "How long do I have to return something?"


def gap1(rag):
    chunks = rag.split(rag.TEXT)
    assert isinstance(chunks, list), "split should return a list"
    assert len(chunks) == 6, f"expected 6 chunks, got {len(chunks)}"
    assert chunks[0].startswith("# Returns"), "keep the heading with its text"


def gap2(rag):
    labels = []
    original = rag.embed
    rag.embed = lambda texts, task: labels.append(task) or original(texts, task)
    try:
        db = rag.index(rag.split(rag.TEXT))
        labels.clear()
        try:
            found = rag.search(db, QUESTION)
        except Exception:
            assert labels, "call embed() with the question"
            raise
    finally:
        rag.embed = original
    assert labels[-1] == "search_query", "a question needs the label search_query"
    assert found[0].startswith("# Returns"), f"expected Returns first, got {found[0][:12]}"


def gap3(rag):
    answer = rag.generate(QUESTION, [rag.split(rag.TEXT)[0]])
    assert "30" in answer or "thirty" in answer.lower(), f"expected 30 days, got: {answer}"


if __name__ == "__main__":
    rag = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "starter")
    for number, test in enumerate((gap1, gap2, gap3), 1):
        try:
            test(rag)
            print(f"gap {number}: correct")
        except Exception as problem:
            print(f"gap {number}: not yet - {problem}")
            break                      # later gaps depend on this one
