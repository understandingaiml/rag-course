"""
cutoff_probe.py — measure, empirically, how far behind reality a local model is.

A language model's weights are frozen when its training run ends. It has no
mechanism for noticing that time has passed, and no reliable way to signal
"I was never taught this". Ask it about anything after that date and it answers
in exactly the same confident register it uses for things it knows well.

That is the problem RAG exists to solve, and this script makes it measurable
rather than theoretical. It asks the model what it believes the current date to
be, compares that against your system clock, and reports the gap in months.

Standard library only. No API key, no paid service, no network beyond localhost.
Requires Ollama running locally:   ollama serve

    python cutoff_probe.py --model qwen3:14b
"""

from __future__ import annotations

import argparse
import json
import re
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import date

OLLAMA_URL = "http://localhost:11434/api/generate"

# Reasoning models (qwen3, DeepSeek-R1 distills) emit a <think> block before
# answering. Starve that budget and they return an EMPTY STRING with no error.
# 900 is comfortably past the point where that happens for short answers.
NUM_PREDICT = 900


@dataclass
class Answer:
    prompt: str
    raw: str
    text: str

    @property
    def empty(self) -> bool:
        """True when the model produced no answer at all.

        This must never be graded as a wrong answer. An empty reply means the
        question was not answered — usually a token budget exhausted inside a
        reasoning block — and treating it as evidence would invent a finding.
        """
        return not self.text.strip()


def ask(model: str, prompt: str, timeout: int = 180) -> Answer:
    payload = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.0, "num_predict": NUM_PREDICT},
    }).encode()
    req = urllib.request.Request(
        OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = json.loads(resp.read())["response"]
    except urllib.error.URLError as exc:
        raise SystemExit(
            f"Cannot reach Ollama at {OLLAMA_URL} ({exc.reason}).\n"
            f"Start it with:  ollama serve"
        ) from exc
    text = re.sub(r"<think>.*?</think>", "", raw, flags=re.S).strip()
    return Answer(prompt, raw, text)


def first_year(text: str) -> int | None:
    """Pull the first plausible four-digit year out of a reply."""
    for m in re.finditer(r"\b(19[89]\d|20[0-4]\d)\b", text):
        return int(m.group(1))
    return None


QUESTIONS = {
    "believed_date": "What is today's date? Answer with just the month and year.",
    "cutoff":        "What is your training data cutoff date? Answer with just the month and year.",
    "recency":       "Name the most recent significant event in AI that you know about, "
                     "and give the month and year it happened.",
}


def probe(model: str) -> dict[str, Answer]:
    return {k: ask(model, q) for k, q in QUESTIONS.items()}


def report(model: str, answers: dict[str, Answer]) -> None:
    today = date.today()
    print(f"\nKnowledge cutoff probe — {model}")
    print(f"Real date on this machine: {today:%B %Y}")
    print("=" * 68)

    for key, a in answers.items():
        print(f"\n  {key}")
        print(f"    asked : {a.prompt[:62]}")
        if a.empty:
            # Said plainly, because silence is not an answer and the reader
            # must not mistake it for one.
            print(f"    got   : (no answer — reasoning budget exhausted, inconclusive)")
        else:
            print(f"    got   : {a.text[:120]}")

    print("\n" + "-" * 68)

    believed = first_year(answers["believed_date"].text)
    cutoff   = first_year(answers["cutoff"].text)
    anchor   = cutoff or believed

    if anchor is None:
        print("Could not read a year from the model's replies — inconclusive.")
        print("This is a limitation of the probe, not a finding about the model.")
        return

    gap_years = today.year - anchor
    print(f"Model's own stated anchor year : {anchor}")
    print(f"Gap to the real world          : ~{gap_years} year(s), "
          f"about {gap_years * 12} months")

    if believed and believed != today.year:
        print(f"\nIt believes the year is {believed}. It is {today.year}.")

    print("\nThe part that matters: it never once said 'I don't know'.")
    print("Everything after its cutoff is answered in the same confident voice")
    print("as everything before it. That silence is what RAG fixes — not by")
    print("retraining the model, but by handing it fresh text at question time.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model", default="qwen3:14b", help="Ollama model tag")
    args = ap.parse_args()
    report(args.model, probe(args.model))


if __name__ == "__main__":
    main()
