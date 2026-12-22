# Start Here — your step-by-step guide

Follow this from top to bottom. Tick each box as you finish. You don't need to read the whole repository.

```mermaid
flowchart LR
    S0[Step 0<br/>Set up] --> S1[Step 1<br/>First AI app] --> S2[Step 2<br/>Module 00] --> S3[Step 3<br/>Module 01] --> G{Ready<br/>check} --> M2[Module 02]
```

**Plan on 3–5 weeks** at 8–10 hours a week for Modules 00 and 01 (an estimate). Skip what you already know, but still do its lab.

## How every study session works

1. **Read** one small section.
2. **Type** the code yourself; don't paste it.
3. **Run** it.
4. **Change** one thing, guess the result, run again.
5. **Write** three lines in [IMPLEMENTATION_LOG.md](IMPLEMENTATION_LOG.md): what you did, what broke, what you don't understand yet.

Stuck for more than 30 minutes? Note the exact command and error, then ask for help with both.

---

## Step 0 — Set up your computer (2–3 hours)

You need: Python 3.11 or newer, Git, VS Code, [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com).
Install instructions: [notes 0.1 and 0.2](notes/00-setup-and-local-llms.md). Everything here is free.

```bash
git clone https://github.com/Machindra220/rag-agents-masterclass.git
cd rag-agents-masterclass
git checkout V3

python3 --version      # on Windows: python --version
git --version
uv --version
ollama pull llama3.2:3b          # about 2 GB
ollama pull nomic-embed-text     # about 0.3 GB
ollama run llama3.2:3b "Say hello in five words"
```

All commands in this guide are run from the repository folder.

- [ ] All commands work and the model answers. Less than 8 GB RAM? Read [notes 0.3](notes/00-setup-and-local-llms.md) first.

## Step 1 — A first win (30 minutes)

Build nothing yet. Run an AI app that answers questions about this course.

```bash
uv run --with ollama python lessons/ask_my_notes.py
```

Ask it two things, then type `quit`. Read [Lesson 1's idea](lessons/README.md). Don't worry about the code yet.
This script has not been tested against a real Ollama, so report any error.

- [ ] It answered and showed its source files.

## Step 2 — Module 00: technical prerequisites (20–35 hours)

[Module page](00-prerequisites/README.md). Do the parts in order.

### 2.1 Python

New to Python? Read [1.0 Python from zero](notes/v2-topics-study-guide.md) first; Harvard's free CS50P goes deeper.

- [ ] [1.1 Python refresher](notes/01-python-for-ai-engineering.md)
- [ ] [1.2 Environments, secrets, JSON](notes/01-python-for-ai-engineering.md)

### 2.2 Tools: virtual environments, Git, Linux

A **virtual environment** is a private set of packages for one project, so projects don't break each other.

```bash
mkdir -p ~/practice/first && cd ~/practice/first    # make a folder and enter it
uv venv                                             # creates .venv
uv pip install requests                             # installs only into .venv
pwd        # where am I?
ls -a      # list files, including hidden ones
cd -       # go back
```

Commands are for macOS, Linux or Git Bash. Git basics you need: `git status`, `git add`, `git commit -m "message"`, `git push`.

- [ ] I can explain why two projects get separate environments.

### 2.3 Web and data

An API request has a **method** (`GET` reads, `POST` sends) and gets back a **status code**:

| Code | Meaning | What to do |
|---|---|---|
| 200 | OK | Use the result |
| 401 | Not authenticated | Check the key |
| 403 | Not allowed (also used for some rate limits) | Check permissions, or wait |
| 404 | Not found | Check the address |
| 429 | Too many requests | Wait, then retry |
| 500 | Server error | Retry later |

**Lab A — call an API and handle failure.** Save as `api_lab.py`. You should see `200` for the first and `404` for the second:

<!-- run:api -->
```python
import json
import urllib.error
import urllib.request

for repo in ["python/cpython", "python/this-does-not-exist"]:
    try:
        with urllib.request.urlopen(f"https://api.github.com/repos/{repo}", timeout=10) as response:
            data = json.load(response)
            print(response.status, data["full_name"])
    except urllib.error.HTTPError as error:
        print(error.code, "request failed for", repo)
```

**Lab B — JSON and YAML.** Save as `files_lab.py`, run with `uv run --with pyyaml python files_lab.py`:

<!-- run:yaml -->
```python
import json
from pathlib import Path

import yaml

settings = {"model": "llama3.2:3b", "temperature": 0.2}
Path("settings.json").write_text(json.dumps(settings, indent=2))
Path("settings.yaml").write_text(yaml.safe_dump(settings))

print(json.loads(Path("settings.json").read_text()))
print(yaml.safe_load(Path("settings.yaml").read_text()))
```

**Lab C — SQL join.** A join combines rows from two tables that share a value. Save as `sql_lab.py`:

<!-- run:sql -->
```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount INTEGER);
INSERT INTO customers VALUES (1, 'Asha'), (2, 'Ravi');
INSERT INTO orders VALUES (101, 1, 2450), (102, 2, 990), (103, 1, 1200);
""")

query = """
SELECT customers.name, COUNT(orders.id), SUM(orders.amount)
FROM customers JOIN orders ON orders.customer_id = customers.id
GROUP BY customers.name
ORDER BY customers.name
"""
for row in db.execute(query):
    print(row)
```

Then change it to show only orders above 1000.

- [ ] Labs A, B and C run, and I changed each one.

### 2.4 Async, errors and APIs

- [ ] [1.3 Pydantic](notes/01-python-for-ai-engineering.md)
- [ ] [1.4 Async](notes/01-python-for-ai-engineering.md)
- [ ] [1.5 Retries and errors](notes/01-python-for-ai-engineering.md)
- [ ] First look only: [1.7 FastAPI](notes/01-python-for-ai-engineering.md)

### 2.5 Local models

- [ ] [0.4 Call a local model](notes/00-setup-and-local-llms.md)
- [ ] **Lab D:** make a script that streams an answer from your model.

### 2.6 Module 00 project

Build a small command-line tool that takes a question, calls an API or your local model, handles failure,
saves the result as JSON, and is committed to Git.

- [ ] I rebuilt it from an empty folder without copying.

## Step 3 — Module 01: AI fundamentals (6–10 hours)

[Module page](01-ai-fundamentals/README.md)

- [ ] [Lesson 1 — What is AI?](01-ai-fundamentals/01-what-is-ai.md) and its ten-software exercise
- [ ] [Lesson 2 — Rules vs learning](01-ai-fundamentals/02-rules-vs-learning.md)
- [ ] The lab: `python3 01-ai-fundamentals/labs/spam_lab.py`, then exercises 1–3
- [ ] [Lesson 3 — The AI family tree](01-ai-fundamentals/03-the-ai-family-tree.md)
- [ ] My glossary and family tree are in the implementation log

## Ready check before Module 02

Answer without looking. If you can't, revisit that step.

- [ ] What is the difference between 401 and 429?
- [ ] Why use a virtual environment?
- [ ] What does a SQL join do?
- [ ] What are training, a model and inference?
- [ ] How do ML, deep learning and LLMs relate?

## Save your progress

In [PROGRESS.md](PROGRESS.md) change a status to `In Progress` when you start and `Completed` only after its labs.

```bash
git add PROGRESS.md IMPLEMENTATION_LOG.md
git commit -m "Module 00: finished labs A-C"
git push
```

Keep your own practice code in `NN-module-name/labs/` if you want it saved here. Never commit API keys or `.env` files.

## After this

For every later module, repeat: module page → lessons → labs → log → progress → ready check.
Order and dependencies: [roadmap](LEARNING_ROADMAP.md). Books to read alongside: [reading recommendations](notes/reading-recommendations.md).
Modules 02 onwards mostly use the V2 notes until their V3 lessons are written.
