"""
ask.py — Python talking to a local model, then the first half of RAG by hand.

    python3 -m venv .venv && source .venv/bin/activate
    pip install ollama
    ollama pull qwen3:14b
    python ask.py
"""
import ollama

MODEL = "qwen3:14b"


def ask(question, context=""):
    prompt = question
    if context:
        prompt = f"Use only this context:\n{context}\n\n{question}"
    return ollama.chat(
        model=MODEL,
        think=False,
        options={"temperature": 0},
        messages=[{"role": "user", "content": prompt}],
    )


if __name__ == "__main__":
    question = "When was Python 3.15.0 final released? One short sentence."
    note = "3.15.0 final: Friday, 2026-10-09"

    cold = ask(question)
    print("no context  :", cold.message.content)

    helped = ask(question, context=note)
    print("with context:", helped.message.content)

    speed = helped.eval_count / (helped.eval_duration / 1e9)
    print(f"speed       : {speed:.0f} tokens per second")
