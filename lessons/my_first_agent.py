"""Lesson 2 — My First Agent: an AI that decides which tools to use.

Run from the repo root:
    ollama pull qwen2.5:7b
    uv run --with ollama python lessons/my_first_agent.py
"""
import ast
import glob
import operator as op

import ollama

MODEL = "qwen2.5:7b"

# ---------- TOOL 1: search your course notes (a tiny keyword version of Lesson 1) ----------
SECTIONS = [(p, s) for p in glob.glob("notes/*.md") for s in open(p, encoding="utf-8").read().split("\n## ")]


def search_notes(query: str) -> str:
    """Search the AI course notes and return the most relevant section."""
    words = query.lower().split()
    path, text = max(SECTIONS, key=lambda ps: sum(ps[1].lower().count(w) for w in words))
    return f"[{path}] {text[:1500]}"


# ---------- TOOL 2: a safe calculator (never use eval() on AI output!) ----------
OPS = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv}


def calculator(expression: str) -> str:
    """Calculate arithmetic like '2450 * 0.18'."""
    def ev(n):
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        raise ValueError("only + - * / allowed")
    return str(ev(ast.parse(expression, mode="eval").body))


# ---------- TOOL 3: a pretend company database ----------
ORDERS = {101: ("Asha", 2450, "shipped"), 102: ("Ravi", 990, "pending"), 103: ("Asha", 1200, "delivered")}


def lookup_order(order_id: int) -> str:
    """Get customer, amount in rupees and status for an order id."""
    return str(ORDERS.get(int(order_id), "No such order"))


TOOLS = {f.__name__: f for f in (search_notes, calculator, lookup_order)}


# ---------- THE AGENT LOOP ----------
def agent(question: str) -> str:
    messages = [{"role": "system", "content": "Use tools for facts, data and maths. Never guess numbers."},
                {"role": "user", "content": question}]
    for step in range(1, 7):                      # safety: max 6 steps, so it can't loop forever
        reply = ollama.chat(model=MODEL, messages=messages, tools=list(TOOLS.values())).message
        messages.append(reply)
        if not reply.tool_calls:
            return reply.content                  # no tool needed → final answer
        for call in reply.tool_calls:
            name, args = call.function.name, call.function.arguments
            try:
                result = TOOLS[name](**args)
            except Exception as e:                # broken tool call → tell the AI, don't crash
                result = f"ERROR: {e}"
            print(f"  🔧 step {step}: {name}({args}) → {result[:80]}")
            messages.append({"role": "tool", "content": result, "tool_name": name})
    return "Gave up after 6 steps."


if __name__ == "__main__":
    while (q := input("\nAsk the agent (or 'quit'): ")) != "quit":
        print("\n" + agent(q))
