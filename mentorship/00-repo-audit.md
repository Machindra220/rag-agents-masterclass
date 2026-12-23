# Repository audit

Implementation repo at commit `80d5518` (4 Nov 2026). Read from code; a few behaviours were checked by calling your
functions with external services stubbed. Nothing was deployed, and your repo was not modified.

## What "understanding" means here
Code in a repository shows what was **implemented**, not what you **understand**. Treat every row below as unproven
until you can explain it without notes. Your AWS, Kubernetes and SRE experience is a real strength for Modules 16–17.

## Implemented

| Area | In your project | Depth to reach |
|---|---|---|
| LangGraph | 5-node graph, shared state, one conditional retry | Checkpoints, human approval, reducers, errors |
| RAG | Runbook chunking, `bge-small` embeddings, pgvector cosine search | Why it retrieves what it does; measuring it |
| LLM | OpenAI `gpt-4o-mini`, JSON by prompt instruction | Structured output, tokens, cost, retries |
| API | FastAPI, Grafana webhook, RCA pages, incident history | Auth, async, concurrency |
| Evaluation | 6 cases, keyword and section checks, Prometheus gauges | A real dataset, groundedness, CI gate |
| Platform | EKS Terraform, manifests, Datadog, Grafana, chaos tooling | Strong already; add LLM-level tracing |

## Not present
Tool calling (the model never chooses an action) · MCP · human approval · checkpointing · token and cost tracking ·
LLM tracing · prompt versioning · request authentication.

By the definition in Module 11 your agent is currently a **fixed workflow with an LLM step**. That is often the right
design. Know which one you have and be able to say why.

## Findings

### Correctness
| # | Finding | How confirmed |
|---|---|---|
| C1 | Pod logs are fetched but **never put in the LLM prompt** (`diagnoser.py` assigns `raw_logs` and does not use it) | Called the function with a marker |
| C2 | A low-confidence retry sends the same prompt at temperature 0: more cost, little new information | Code and routing function |
| C3 | `POST /eval/run` awaits a normal function, which also calls its own server from inside the event loop | Code (not executed) |
| C4 | CI file is at `.github/ci.yml`; GitHub runs only `.github/workflows/`, so CI does not run | File layout |
| C5 | No volumes for pgvector: a pod restart loses the index and incident history | Manifests |

### Security (fix before exposing the service again)
| # | Finding | Fix direction |
|---|---|---|
| S1 | No authentication on any endpoint, and the Service type is `LoadBalancer` | Require auth; keep it internal |
| S2 | The request's `service` field chooses which namespace's logs are read, with a cluster-wide log role on the default ServiceAccount; logs are returned by the API | Allow-list namespaces, namespaced Role, own ServiceAccount, don't return raw logs |
| S3 | Alert fields are written into the HTML report without escaping | Escape and sanitise |
| S4 | Database password is written in a manifest and as a code default | Use a Secret; rotate |

**If this is currently running on EKS with a public address, restrict or remove it now.**

C1 has a side effect worth understanding: because logs never reach the model, hostile text in logs cannot steer it
today. **Fixing C1 creates that risk**, so it must be fixed together with injection defences.

### Claims to re-check before an interview
| Claim | What the code shows |
|---|---|
| "Gemini" (README, your summary) | Code and scripts use OpenAI only |
| "95% confidence" | The model's own rating of itself, not measured accuracy |
| Context recall 1.0 | 6 cases, 4 runbooks, hand-written search queries per alert type: too easy to be evidence |
| `evals/metrics.prom` (pass rate 0.50) | Its completeness value does not obviously follow from the current code; re-run before quoting |
| Datadog APM for the agent | No `ddtrace` in agent code or requirements; check the UI for real agent traces |

## To test later (suspicions, not findings)
- The `ivfflat` index is created on an empty table, which can hurt retrieval quality (Module 08).
- The BGE query instruction is not applied: queries and documents are embedded the same way (Module 07).

## 30-day order

| Days | Topic | V3 module | Applied to your agent |
|---|---|---|---|
| 1–4 | LLM calls, tokens, sampling, structured output | 04, 06 | **Task 01**, fix C1 safely |
| 5–8 | Embeddings and vector search | 07, 08 | Query embedding, index |
| 9–12 | RAG quality | 09, 10 | Retrieval evaluation set |
| 13–17 | LangGraph and tool calling | 11, 12 | Checkpoints, approval, a real tool |
| 18–20 | MCP | 14 | Read-only Kubernetes MCP server |
| 21–24 | Agent security | 15 | S1–S4, injection |
| 25–30 | Evaluation, observability, reliability | 16, 17 | Traces, cost, CI gate, SLOs |

Thirty days gives a working depth, not mastery, and assumes about 2–3 hours a day. Move on only when the criteria are met.

## Books
Match chapters by topic: machine-learning book for transformers and tokens (days 1–8), agents book for days 13–24,
*Generative AI on Kubernetes* for days 25–30.
