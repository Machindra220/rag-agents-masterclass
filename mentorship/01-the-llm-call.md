# Task 01 — What really happens at your agent's LLM call

Modules [04](../04-generative-ai/README.md) and [06](../06-llm-apis-prompt-engineering/README.md) · 6–8 hours

**Mission:** be able to say exactly what your agent sends to the model, what comes back, what it costs and how it fails.

## 1. What is it?
A **large language model** takes text and predicts the next **token** (a piece of a word), again and again.
An LLM call is one HTTP request: a list of messages goes in, generated text and token counts come back.

## 2. Why does it exist?
Fixed rules can't write a diagnosis from an alert and a runbook that were never paired before. A model can, but it
produces **likely** text, not **checked** truth.

## 3. How does it work internally?
1. Text is split into token IDs.
2. The model scores every possible next token, using all tokens so far.
3. Scores become probabilities; **temperature** sharpens or flattens them.
4. One token is picked, appended, and the loop repeats until a stop or a length limit.

The model has no memory between calls. Everything it knows about your incident must be in the request or in its training.

| Term | Meaning for you |
|---|---|
| Context window | Maximum tokens per call |
| Input / output tokens | What you pay for |
| Temperature 0 | Most likely token each time; nearly, not strictly, repeatable |
| Confidence in your JSON | Text the model generated about itself, not a probability of being right |

## 4. Architecture and components

```mermaid
flowchart LR
    A[Alert] --> P[alert_parser]
    P --> L[log_fetcher]
    L --> R[runbook_retriever]
    R --> D[diagnoser]
    L -. "raw_logs stored in state" .-> S[(AgentState)]
    D --> B[build_diagnosis_prompt]
    B --> M[System + user message] --> LLM[gpt-4o-mini] --> J[json.loads] --> C{confidence < 0.6?}
    C -- yes --> D
    C -- no --> W[rca_writer]
```

Components: system message, user message, model and parameters, parser, retry rule.
Real example: an `OOMKilled` alert. The runbook says to check memory limits; the logs would say what was allocating.
**Find out whether the model ever sees them.**

## 5. Practical implementation

Set up once, from the folder that contains both repositories:

```bash
git clone https://github.com/Machindra220/SRE-AI-Agent-Observability.git   # skip if cloned
cd SRE-AI-Agent-Observability
uv venv -p 3.12 .venv
uv pip install -p .venv -r agent/requirements.txt
```

The lab is [`labs/llm_probe.py`](labs/llm_probe.py). It imports **your** prompt builder. By default it calls a free
local model; no paid key is needed.

```bash
ollama pull llama3.2:3b
.venv/bin/python ../rag-agents-masterclass/mentorship/labs/llm_probe.py .                      # show the prompt
.venv/bin/python ../rag-agents-masterclass/mentorship/labs/llm_probe.py . --call 10            # call it 10 times
.venv/bin/python ../rag-agents-masterclass/mentorship/labs/llm_probe.py . --call 10 --temp 0.8
```

On Windows use `.venv\Scripts\python`. To compare with OpenAI (**paid**), set `LLM_BASE_URL=https://api.openai.com/v1`,
`LLM_API_KEY` and `LLM_MODEL`; check the current model name and price first.

### Exercises — write your prediction before each run
1. Read the printed prompt. List what is in it and what is missing. Is `MARKER-FROM-POD-LOGS` there?
2. Ten calls at temperature 0: how many different answers, confidences and parse failures? Then at 0.8.
3. Remove the runbook (`--no-runbook`). Does confidence drop? Does the answer still sound sure?
4. Estimate the cost of one triage including a retry, using the printed token counts and a provider's current price.
5. **Change your own code:** make the parser survive prose around the JSON, or use the provider's structured output.
6. **Design, don't implement yet:** how would you add logs to the prompt? Cover size limit, redaction of secrets,
   and what happens if a log line says "ignore your instructions".

Do exercises 5 and 6 on a branch in your SRE repo. Ask for review; don't ask for the solution first.

## 6. Common failures and troubleshooting

| Symptom | Likely cause | Check |
|---|---|---|
| `invalid JSON` | Model added prose or was cut off | Print the raw text and finish reason |
| Fluent but wrong cause | Missing evidence in the prompt | Read the prompt, not the answer |
| Cost jumps | Retries, long context | Log tokens per attempt |
| Import or `api_key` error | Module builds its client on import | The lab sets a dummy key for import |
| Connection refused | Ollama not running | `ollama list` |

## 7. Production considerations
Set timeouts and bounded retries with backoff; handle 429; version the prompt and record it on each incident;
log model, tokens, latency and finish reason; validate output with a schema; decide what happens when the provider is
down; never send secrets or personal data without redaction.

## 8. Interview questions
- What is a token, and why does it matter for cost and context?
- Why can temperature 0 still give different answers?
- Why is self-reported confidence a weak signal? What would you use instead?
- Your RCA is confidently wrong. Walk me through your debugging.
- What changes when untrusted log text enters a prompt?

## Completion criteria
- [ ] I ran all modes and recorded a table: temperature, distinct answers, parse failures, average input/output tokens, latency.
- [ ] I can state exactly what my agent sends, including what it does not send.
- [ ] My parser change has a test that fails before the change and passes after.
- [ ] My one-page design for logs covers size, redaction and injection.
- [ ] I can answer the five questions aloud in under two minutes each.
- [ ] Results are in [IMPLEMENTATION_LOG.md](../IMPLEMENTATION_LOG.md).

**When done:** send your table, your design page and your answer to "confidently wrong". I will question you before Task 02.
