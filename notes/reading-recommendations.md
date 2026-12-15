# Reading Recommendations

Three books to learn AI from basics to advanced and to build AI agents that automate work. Read them **alongside**
the modules, not before them: build the module first, then read the matching chapters to deepen it.

> Before buying, check the publisher's site for the latest edition. AI books date quickly, and this list was
> written without checking for newer editions.

## The three books

| # | Book | Level | Read it for |
|---|---|---|---|
| 1 | *Hands-On Large Language Models*, Jay Alammar & Maarten Grootendorst (O'Reilly, 2024) | Beginner | How LLMs work, embeddings, RAG, fine-tuning |
| 2 | *AI Engineering*, Chip Huyen (O'Reilly, 2025) | Intermediate | Building real AI products: evals, RAG, agents, cost, production |
| 3 | *AI Agents in Action*, Micheal Lanham (Manning, 2025) | Beginner–intermediate | Building agents with tools, memory and planning |

**If you buy only one, buy book 1.** It's the easiest start, and it covers the foundations of our first modules.

### 1. *Hands-On Large Language Models*: start here

- **Why it's easy:** hundreds of clear diagrams; short Python examples you can run free in Google Colab.
- **You'll learn:** tokens and embeddings, how attention works, prompting, semantic search, RAG, text classification, fine-tuning.
- **Free extra:** the authors' companion code is on GitHub. Run the notebooks as you read.
- **Tip:** do every code example yourself; don't just read the diagrams.

### 2. *AI Engineering*: the best single book on building AI apps

- **Why it matters:** less code, more "how to build it properly". Choosing models, evaluating them, RAG, agents, fine-tuning, cost and latency, and running AI in production.
- **Note:** it's the hardest of the three. Read **one chapter after** finishing the matching module, so the ideas land on something you have already built.

### 3. *AI Agents in Action*: automating things with agents

- **Why:** project-based. You build agents that use tools, remember things and plan multi-step work.
- **Note:** agent frameworks change fast, so some code may be out of date. Learn the concepts from the book and check the framework's current docs for the code.

### Before book 1, only if Python is new to you

- *Python Crash Course*, Eric Matthes (No Starch Press): chapters 1–11 are enough.
- Free alternative: Harvard **CS50P** (Introduction to Programming with Python).

This matches brick **1.0 Python from zero** in the syllabus.

## When to read what

```mermaid
flowchart LR
    P[Python Crash Course<br/>only if new to Python] --> M1[Modules 0–1]
    M1 --> H[Hands-On LLMs<br/>with Modules 2–5]
    H --> A[AI Agents in Action<br/>with Modules 8–11]
    A --> C[Capstone]
    E[AI Engineering<br/>one chapter per module] -.-> H
    E -.-> A
    E -.-> C
```

| Course stage | Modules | Read |
|---|---|---|
| Basics | 0, 1, 1A | *Python Crash Course* ch. 1–11 (only if needed) |
| Understand LLMs | 2, 3 | *Hands-On LLMs*: tokens and embeddings, transformers, prompt engineering chapters |
| Build RAG | 4, 5 | *Hands-On LLMs*: semantic search and RAG chapters |
| Evaluate everything | 3, 5, 12 | *AI Engineering*: evaluation chapters |
| Fine-tuning | 6, 7 | *Hands-On LLMs*: fine-tuning chapters; *AI Engineering*: fine-tuning and dataset chapters |
| Agents and automation | 8, 9, 10, 11 | *AI Agents in Action*; *AI Engineering*: agents chapter |
| Production and capstone | 12–13 | *AI Engineering*: inference optimisation and architecture chapters |

Chapter titles vary by edition, so match chapters by topic rather than by number.

## A simple weekly rhythm

| Time per week | What |
|---|---|
| ~5 h | Build the module bricks (notes in `notes/`) |
| ~2–3 h | Read the matching chapters |
| ~1 h | Write 5 bullet points of what you learned in your own words |

## Free resources to pair with the books

| Topic | Resource |
|---|---|
| Python | Harvard CS50P |
| ML and deep learning | fast.ai *Practical Deep Learning for Coders*; Andrej Karpathy *Neural Networks: Zero to Hero* (YouTube) |
| Transformers and LLMs | Hugging Face *LLM Course*; 3Blue1Brown neural-network videos |
| Agents | Hugging Face *Agents Course*; DeepLearning.AI short courses; LangChain Academy (LangGraph) |
| Agent design | Anthropic, *Building effective agents* (blog) |
| Production ML | *Made With ML* (Goku Mohandas) |

For topics these books and notes don't cover, see [99-gaps-and-further-resources.md](99-gaps-and-further-resources.md).

## Reading tracker

| Book | Started | Finished | Key takeaway |
|---|---|---|---|
| *Python Crash Course* (optional) | | | |
| *Hands-On Large Language Models* | | | |
| *AI Engineering* | | | |
| *AI Agents in Action* | | | |
