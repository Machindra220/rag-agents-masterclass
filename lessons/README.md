# Quick-Start Lessons

Two short, fun lessons to try before (or alongside) Module 0. Each runs free on your laptop with Ollama.
Run them from the **repo root**, because they read the `notes/` folder.

| Lesson | What you build | Run |
|---|---|---|
| 1 Ask My Notes | An AI that answers questions about this course's notes and shows which file it used (RAG) | `uv run --with ollama python lessons/ask_my_notes.py` |
| 2 My First Agent | An AI that chooses tools by itself: notes search, calculator, order lookup | `uv run --with ollama python lessons/my_first_agent.py` |

Models: `ollama pull llama3.2:3b nomic-embed-text` for Lesson 1, `ollama pull qwen2.5:7b` for Lesson 2.

## Lesson 1 — the idea

```mermaid
flowchart LR
    Q[Your question] --> F[Find the 3 most relevant<br/>sections of the notes]
    F --> G[Give them to the AI:<br/>'answer using only these']
    G --> A[Answer + source file]
```

**Experiment:** ask `ollama run llama3.2:3b` a question about this course (e.g. "what must pass before capstone
Milestone 2?") and watch it invent an answer. Then ask the same in Lesson 1 and get the real one with its source.
Same model; the only difference is handing it the right pages. That is RAG.

| You did | It's called | Deep dive |
|---|---|---|
| Split files into sections | Chunking | Module 4 |
| Turned text into meaning-vectors | Embeddings | Modules 0.5, 4.2 |
| Found the closest sections | Semantic search | Modules 2.1, 4 |
| "Answer only from these notes" | Grounding | Module 3.3 |

## Lesson 2 — the idea

```mermaid
flowchart TD
    Q[Question] --> T[AI thinks: what do I need?]
    T -->|facts| S[search_notes]
    T -->|maths| C[calculator]
    T -->|order data| O[lookup_order]
    S & C & O --> R[Result back to the AI] --> T
    T -->|has everything| A[Final answer]
```

The AI never runs anything itself: it *asks* for a tool, and your Python code runs it. That is why agents can be made safe.

Try: `What is 18% GST on order 101?` (two steps: lookup, then calculate) · `What is LoRA, according to my notes?` ·
`What's in order 999?`

| You did | It's called | Deep dive |
|---|---|---|
| Described functions to the AI | Tool calling | Module 8.2 |
| Think → act → observe loop | ReAct agent | Module 8.1 |
| `range(1, 7)` | Max-iteration guard | Module 8.9 |
| Safe calculator, no `eval()` | Tool safety | Module 11 |

These scripts have not been run against a real Ollama yet; report any error and we will fix it.
