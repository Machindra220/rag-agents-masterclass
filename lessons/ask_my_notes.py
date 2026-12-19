"""Lesson 1 — Ask My Notes: a tiny RAG app over this repo's notes.

Run from the repo root:
    ollama pull llama3.2:3b && ollama pull nomic-embed-text
    uv run --with ollama python lessons/ask_my_notes.py
"""
import glob
import math

import ollama

EMBED, CHAT = "nomic-embed-text", "llama3.2:3b"

# 1. READ: split every notes file into sections
chunks = []
for path in sorted(glob.glob("notes/*.md")):
    for section in open(path, encoding="utf-8").read().split("\n## "):
        if len(section.strip()) > 200:
            chunks.append((path, section[:2000]))
print(f"Loaded {len(chunks)} sections. Turning them into meaning-vectors...")

# 2. UNDERSTAND: one meaning-vector per section
vectors = ollama.embed(model=EMBED, input=["search_document: " + text for _, text in chunks]).embeddings


def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


# 3. ASK: find the closest sections, hand them to the AI
while (question := input("\nAsk your notes (or 'quit'): ")) != "quit":
    q = ollama.embed(model=EMBED, input=["search_query: " + question]).embeddings[0]
    top = sorted(zip(vectors, chunks), key=lambda vc: similarity(q, vc[0]), reverse=True)[:3]
    context = "\n\n".join(f"[{path}]\n{text}" for _, (path, text) in top)
    prompt = ("Answer using only these notes. If they don't contain the answer, say so.\n\n"
              f"{context}\n\nQuestion: {question}")
    for part in ollama.chat(model=CHAT, messages=[{"role": "user", "content": prompt}], stream=True):
        print(part.message.content, end="", flush=True)
    print("\n  sources:", ", ".join(path for _, (path, _) in top))
