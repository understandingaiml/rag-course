"""
weigh.py - how much does a framework bring with it?

    python weigh.py

Counts every package that gets installed: the ones you ask for, the ones those
need, and so on. Run it after `pip install -r requirements.txt`.
"""
import re
from importlib.metadata import distribution
from packaging.requirements import Requirement

KITCHENS = {
    "by hand  (2.3)": ["ollama"],
    "plus a database": ["ollama", "chromadb"],
    "LangChain (2.6)": ["langchain-chroma", "langchain-ollama", "langchain-text-splitters"],
}


def everything(wanted):
    """Follow the list of needs until nothing new turns up."""
    seen, todo = set(), list(wanted)
    while todo:
        name = re.sub(r"[-_.]+", "-", todo.pop()).lower()
        if name in seen:
            continue
        seen.add(name)
        for line in distribution(name).requires or []:
            need = Requirement(line)
            if need.marker is None or need.marker.evaluate({"extra": ""}):
                todo.append(need.name)
    return seen


if __name__ == "__main__":
    for kitchen, wanted in KITCHENS.items():
        print(f"{kitchen:16} asks for {len(wanted)}, installs {len(everything(wanted))}")
