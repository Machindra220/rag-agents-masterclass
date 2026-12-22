# Topic Coverage Matrix — V2 material vs V3 syllabus

**Method:** keyword scan of the lesson files in `notes/`, `lessons/` and `projects/`, plus spot checks. It was not a
line-by-line review, so confirm a module's row when you write its lessons.

**Statuses:** Already Covered · Partially Covered · Missing · Needs Update · Needs Hands-on

## By module

| V3 module | Status | Covered | Partial or needs more depth | Missing | Needs update | Needs hands-on | V2 source |
|---|---|---|---|---|---|---|---|
| 00 Prerequisites | Partially Covered | Python, async, Git, FastAPI | SQL, virtual environments | HTTP status codes, Linux basics | — | SQL | notes 00, 01 |
| 01 AI fundamentals | Already Covered | History, narrow vs general, rules vs learning, hierarchy, terminology | Industry applications (brief) | — | — | — | 01-ai-fundamentals lessons |
| 02 ML and DL | Partially Covered | Metrics, overfitting, PyTorch, transfer learning | Supervised learning | Unsupervised, semi-supervised, reinforcement, clustering, activations, gradient descent explanation | — | Clustering | notes 01a |
| 03 NLP | Missing | — | Tokenization, semantic similarity | Preprocessing, stemming, BoW, TF-IDF, Word2Vec, GloVe, NER | — | All | v2 guide |
| 04 Generative AI | Partially Covered | Tokens, sampling, hallucination, model families | RLHF | Image, audio, video, diffusion | — | Multimodal | notes 02 |
| 05 Transformers | Partially Covered | Self-attention, decoder-only | RNN history, positional encoding, KV cache | — | — | KV cache | notes 02 |
| 06 APIs and prompting | Partially Covered | Providers, few-shot, structured output, retries | Decomposition | Prompt chaining | Model names change | — | notes 01, 03 |
| 07 Embeddings | Partially Covered | Cosine, PCA, model choice | Multilingual | Euclidean, sparse embeddings | — | Embedding evaluation | notes 00, 04 |
| 08 Vector databases | Partially Covered | FAISS, Chroma, Qdrant, pgvector, HNSW, IVF | Pinecone | Weaviate, product quantization, backup, SQL vs NoSQL | Qdrant call (check) | Update, delete, backup | notes 04 |
| 09 RAG | Partially Covered | Pipeline, chunking, citations | Metadata filtering, web pages | Conversational RAG lesson | — | Web and conversational RAG | notes 04, lesson 1 |
| 10 Advanced RAG | Partially Covered | Hybrid, RRF, rerank, HyDE, RAGAS | GraphRAG, contextual and multimodal | Semantic chunking code, corrective RAG | — | Advanced patterns | notes 05 |
| 11 Agents | Already Covered | Loop, tools, memory, guards | Tool selection | — | — | Run the code | notes 08, lesson 2 |
| 12 Frameworks | Partially Covered | LangGraph, checkpoints, HITL | LlamaIndex | Semantic Kernel, Microsoft Agent Framework | AutoGen | Research and document agents | notes 09 |
| 13 Multi-agent | Partially Covered | Supervisor, crews, evaluation | Planning, reflection | Subagents | ACP, AutoGen, A2A path | A2A lab | notes 10 |
| 14 MCP | Partially Covered | Server, client, tools | Remote servers, OAuth | — | Transports | Auth lab | notes 11 |
| 15 Security | Partially Covered | Injection, guardrails, PII, OWASP, DPDP | Sandboxing | Responsible AI and fairness | — | Poisoning lab | notes 11 |
| 16 Evaluation and observability | Partially Covered | RAGAS, Phoenix, Langfuse, metrics | Regression testing | Human evaluation, feedback loops | Langfuse SDK | Judge calibration | notes 12, observability guide |
| 17 Deployment | Partially Covered | Docker, Kubernetes, Bedrock, CI/CD | PaaS, webhooks, durability | VMs, Nginx, serverless, queues | App Runner | Levels 3–6 | notes 12, 12a, 12c |
| 18 Optimization | Partially Covered | Routing, semantic cache, tokens | Prompt caching | Speculative decoding, sliding window, embedding cache | — | Before/after measurement | notes 05, 12 |
| 19 Fine-tuning | Already Covered | LoRA, QLoRA, PEFT, data, evaluation | DPO, distillation | — | — | Run it | notes 06, 07 |
| 20 Capstones | Partially Covered | Capstone, SWE agent | Progressive projects | P1–P2 guides | — | All projects | notes 13, 15 |

## Duplication to watch

| Topic | Appears in | Rule for V3 |
|---|---|---|
| RAG basics | notes 04, lesson 1, v2 guide | Write once in module 09 and link |
| Observability | notes 12, observability guide, notes 12c | Guide is the reference for module 16 |
| Syllabi | SYLLABUS, CRIO_SYLLABUS, COMPARISON, SYLLABUS_V3 | V3 is current; others are history |

Topic-by-topic status of your own learning lives in [PROGRESS.md](PROGRESS.md).
