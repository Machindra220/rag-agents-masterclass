# AI, Token and Cost Optimization Guide

Companion to [Module 18](18-ai-optimization/README.md). **Measure first. Keep a change only if quality holds.**

## The loop

```mermaid
flowchart LR
    B[Baseline: tokens, cost,<br/>latency, quality] --> H[Find the biggest cost stage] --> C[Change one thing] --> M[Re-measure on the same tests] --> D{Cheaper or faster<br/>and quality holds?}
    D -- yes --> K[Keep and record] --> H
    D -- no --> R[Revert] --> H
```

## Cost model

```text
request cost = input tokens × input price
             + cached input tokens × cached price
             + output tokens × output price
             + embedding, reranker, tool and infrastructure cost
```

Record per call: model, input, cached and output tokens, latency, stage (rewrite, retrieve, rerank, generate, tool), request and user id.
For local models the money cost is your hardware and electricity; still track tokens and latency.

## Levers and trade-offs

| Lever | Saves | Can cost you |
|---|---|---|
| Shorter prompts, no repeated instructions | Input tokens | Lost instructions, worse format compliance |
| Limit output length, structured output | Output tokens | Truncated answers; schemas add input tokens |
| History summarisation or sliding window | Input tokens in long chats | Summary call costs tokens; details get lost |
| Smaller model for easy tasks (routing) | Price per token | Router errors; the router has its own cost |
| Prompt caching (stable content first) | Cached input price and latency | Some providers charge more to write the cache; low reuse can lose money |
| Semantic cache | Whole model calls | Wrong answer served for a "similar" question; stale data |
| Embedding and retrieval caches | Repeat work | Invalidation on document updates |
| Lower top-k, context compression | Input tokens | Missing evidence; compression may need its own model call |
| Reranking | Lets you send fewer chunks | Adds latency and compute |
| Batching | Price or throughput for offline work | Higher latency |
| Streaming | Perceived latency only | Does not reduce cost |
| Quantization (self-hosted) | Memory and speed | Some quality loss |
| Speculative decoding (self-hosted) | Latency | Extra memory for a draft model |
| Agent step limits, deduplicated tool calls, trimmed tool output | Repeated calls and context | Task may stop early or lose detail |
| Parallel tool calls | Latency | Possible wasted calls |
| Subagents | Smaller context per agent | Often more total tokens |

## Order to try

1. Stop waste: loops, duplicate calls, oversized context and tool output.
2. Enable caching where reuse is real.
3. Route simple work to a smaller model.
4. Tune RAG (chunk size, top-k, reranking).
5. Infrastructure tuning (batching, quantization) if you self-host.

## Lab: before and after

Use the same test set for every row. Fill in your own measurements; none are supplied here.

| Variant | Input tokens | Cached | Output tokens | Cost / request | p95 latency | Quality score | Cache hit ratio |
|---|---|---|---|---|---|---|---|
| Baseline | | | | | | | |
| + trimmed context | | | | | | | |
| + routing | | | | | | | |
| + caching | | | | | | | |

Also track cost per user, per agent task and per RAG query, plus throughput.
