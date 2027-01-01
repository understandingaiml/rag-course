"""
detective.py - a RAG system gave a wrong answer. Which part is guilty?

    python detective.py          # four wrong answers, four guilty parts
    python detective.py fixed    # the same questions, after each repair

Four clues, checked in the order the answer travels. The first "no" names the
part to fix. You must know the right answer first: that is what makes it a test.
"""
import sys

from broken import RULE, TEXT, embed, generate, index, search, split

PARTS = ["the handbook", "the index", "the search", "the prompt or the model"]


def investigate(question, fact, text, db, k=2, hand_over=True):
    """Follow one fact through the system and stop where it disappears."""
    found = search(db, question, k)
    answer = generate(question, found if hand_over else [])
    clues = [fact in text,
             any(fact in chunk for chunk in db.get()["documents"]),
             any(fact in chunk for chunk in found),
             fact in answer]
    guilty = PARTS[clues.index(False)] if False in clues else "nobody"
    return answer, clues, guilty


def report(name, question, fact, *rest, **options):
    answer, clues, guilty = investigate(question, fact, *rest, **options)
    print(f"{name}\n  Q      : {question}\n  answer : {answer}")
    for place, seen in zip(("in the handbook?", "in the index?", "in the search result?", "in the answer?"), clues):
        print(f"  {fact!r:10} {place:22} {'yes' if seen else 'NO'}")
        if not seen:
            break
    print(f"  guilty : {guilty}\n")


DAYS, COST = "How many days do I have to return a product?", "What does next-day delivery cost?"
SHIP, WARRANTY = "Do you ship to Canada?", "How long is the warranty?"
EDITED = TEXT.replace("within 30 days", "within 14 days")       # the shop changed its rule


def broken():
    old = index(split(TEXT))
    report("case 1", DAYS, "14 days", EDITED, old)                # the index was never rebuilt
    report("case 2", COST, "200 rupees", TEXT, old)               # the right page came third
    report("case 3", SHIP, "Canada", TEXT, old)                   # nobody wrote it down
    report("case 4", WARRANTY, "1 year", TEXT, old, hand_over=False)   # the pages were dropped


def fixed():
    db = index(split(EDITED))
    print("case 1, index rebuilt    :", generate(DAYS, search(db, DAYS)))
    print("case 2, k is 3, not 2    :", generate(COST, search(db, COST, k=3)))
    print("case 3, may say no       :", generate(SHIP, search(db, SHIP), RULE))
    print("case 4, pages handed over:", generate(WARRANTY, search(db, WARRANTY)))


if __name__ == "__main__":
    fixed() if "fixed" in sys.argv else broken()
