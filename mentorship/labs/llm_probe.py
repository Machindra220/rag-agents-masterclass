"""Task 01 lab: look at, and measure, the LLM call of your SRE agent.

usage: python llm_probe.py PATH_TO_SRE_REPO [--call N] [--temp T] [--no-runbook]
Calls a local Ollama model unless LLM_BASE_URL / LLM_API_KEY / LLM_MODEL are set.
"""
import argparse
import json
import os
import sys
import time

parser = argparse.ArgumentParser()
parser.add_argument("repo")
parser.add_argument("--call", type=int, default=0)
parser.add_argument("--temp", type=float, default=0.0)
parser.add_argument("--no-runbook", action="store_true")
args = parser.parse_args()

sys.path.insert(0, os.path.abspath(args.repo))
os.environ.setdefault("OPENAI_API_KEY", "dummy-only-so-the-module-imports")
from agent.nodes.diagnoser import SYSTEM_PROMPT, build_diagnosis_prompt  # your real code

runbook = ""
if not args.no_runbook:
    with open(os.path.join(args.repo, "docs", "runbooks", "pod-restarts.md"), encoding="utf-8") as f:
        runbook = f.read()

state = {
    "alert_parsed": {"alert_name": "Pod Restart Rate High", "severity": "P2", "service": "sre-ai-agent",
                     "alert_type": "pod_restart", "message": "Pod restarted 5 times in 10 minutes, OOMKilled"},
    "runbook_context": runbook or "No runbook found.",
    "raw_logs": "MARKER-FROM-POD-LOGS worker allocating 900MB cache",
}
prompt = build_diagnosis_prompt(state)

if not args.call:
    print("=== SYSTEM ===\n" + SYSTEM_PROMPT + "\n=== USER ===\n" + prompt)
    print(f"characters: {len(SYSTEM_PROMPT) + len(prompt)}")
    print("log marker in prompt:", "MARKER-FROM-POD-LOGS" in prompt)
    sys.exit()

from openai import OpenAI

client = OpenAI(base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
                api_key=os.getenv("LLM_API_KEY", "ollama"), timeout=120)
model = os.getenv("LLM_MODEL", "llama3.2:3b")
answers, failures = set(), 0
for i in range(1, args.call + 1):
    start = time.perf_counter()
    reply = client.chat.completions.create(
        model=model, temperature=args.temp,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}])
    seconds = time.perf_counter() - start
    text = reply.choices[0].message.content
    try:  # same cleaning your diagnoser does
        result = json.loads(text.strip().replace("```json", "").replace("```", "").strip())
        answers.add(result.get("root_cause"))
        note = f"confidence={result.get('confidence')}"
    except (json.JSONDecodeError, AttributeError):
        failures += 1
        note = "PARSE FAILURE: " + text[:80].replace("\n", " ")
    print(f"{i:2} in={reply.usage.prompt_tokens} out={reply.usage.completion_tokens} "
          f"{seconds:.1f}s finish={reply.choices[0].finish_reason} {note}")
print(f"\nmodel={model} temp={args.temp} distinct root causes={len(answers)} parse failures={failures}/{args.call}")
