"""
order.py - does it matter where the right page sits in the prompt?

    python order.py

The model gets all six sections every time. Only the place of the right one
changes: first, middle or last. Liu et al., 2023, "Lost in the Middle", ran this
with 20 documents and 2,655 questions: https://arxiv.org/abs/2307.03172
"""
from rag import TEXT, generate, split

CASES = [("How long do I have to return something?", "# Returns", "30"),
         ("How long is the warranty?", "# Warranty", "1 year"),
         ("How much does express shipping cost?", "# Shipping", "200")]

chunks = split(TEXT)
for place, position in (("first", 0), ("middle", 3), ("last", 5)):
    right = 0
    for question, heading, expected in CASES:
        page = next(c for c in chunks if c.startswith(heading))
        pages = [c for c in chunks if c is not page]
        pages.insert(position, page)
        right += expected in generate(question, pages)
    print(f"right page {place:6}: {right} of {len(CASES)} correct")
