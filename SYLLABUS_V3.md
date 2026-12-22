# Syllabus V3 — AI, Generative AI, RAG and Agentic AI Masterclass

Beginner to production. Module numbers are the learning order.

- **Core path:** Modules 00–18 and 20, roughly **408–624 hours** (an estimate; at 8–10 h a week that is about 41–78 weeks).
- **Optional:** Module 19 (fine-tuning) and the specialisations at the end.
- **Companion files:** [roadmap](LEARNING_ROADMAP.md) · [progress](PROGRESS.md) · [coverage matrix](TOPIC_COVERAGE_MATRIX.md) · [deployment](DEPLOYMENT_STRATEGIES.md) · [optimization](AI_OPTIMIZATION_GUIDE.md) · [resources](RESOURCES.md) · [lesson template](references/LESSON_TEMPLATE.md)
- **V2 material** stays valid: [SYLLABUS.md](SYLLABUS.md) and [`notes/`](notes/).

## Modules at a glance

| # | Module | Level | Hours | Prerequisites |
|---|---|---|---|---|
| [00](00-prerequisites/README.md) | Technical Prerequisites | Beginner | 20–35 | None |
| [01](01-ai-fundamentals/README.md) | Artificial Intelligence Fundamentals | Beginner | 6–10 | None |
| [02](02-machine-learning-deep-learning/README.md) | Machine Learning and Deep Learning Basics | Beginner | 25–40 | 00, 01 |
| [03](03-nlp-fundamentals/README.md) | NLP Fundamentals | Beginner | 12–18 | 00, 02 |
| [04](04-generative-ai/README.md) | Generative AI Fundamentals | Beginner | 10–15 | 01, 02, 03 |
| [05](05-transformers-llm-internals/README.md) | Transformer Architecture and LLM Internals | Intermediate | 12–18 | 02, 04 |
| [06](06-llm-apis-prompt-engineering/README.md) | LLM APIs, Models and Prompt Engineering | Intermediate | 20–30 | 00, 04 |
| [07](07-embeddings/README.md) | Embeddings Fundamentals | Intermediate | 10–15 | 03, 05, 06 |
| [08](08-vector-databases/README.md) | Vector Databases and Vector Search | Intermediate | 18–26 | 07 |
| [09](09-rag-fundamentals/README.md) | RAG Fundamentals | Intermediate | 25–35 | 06, 07, 08 |
| [10](10-advanced-rag/README.md) | Advanced RAG and RAG Optimization | Advanced | 25–35 | 09 |
| [11](11-ai-agents-fundamentals/README.md) | AI Agents Fundamentals | Intermediate | 18–26 | 06 (09 for retrieval tools) |
| [12](12-agent-frameworks/README.md) | AI Agent Frameworks and Orchestration | Advanced | 22–32 | 11 |
| [13](13-advanced-agents-multi-agent/README.md) | Advanced Agents and Multi-Agent Systems | Advanced | 22–32 | 12 |
| [14](14-mcp-integrations/README.md) | MCP and Agent Integrations | Advanced | 15–22 | 11 |
| [15](15-ai-security/README.md) | AI Security and Responsible AI | Advanced | 15–22 | 09, 11, 14 |
| [16](16-ai-observability-evaluation/README.md) | AI Evaluation, Monitoring and Observability | Advanced | 20–30 | 06, 10, 13 |
| [17](17-ai-deployment/README.md) | AI Deployment Strategies | Advanced → Production | 35–55 | 09, 11, 15, 16 |
| [18](18-ai-optimization/README.md) | AI, Token and Cost Optimization | Production | 18–28 | 10, 13, 16 |
| [19](19-fine-tuning/README.md) | Fine-Tuning and Model Adaptation (optional) | Specialisation | 20–30 | 02, 05, 06, 10 |
| [20](20-capstone-projects/README.md) | Capstone Projects | Expert / Production | 60–100 | Varies per project |

---

## Module 00 — Technical Prerequisites

**Level:** Beginner · **Time:** 20–35 h · **Prerequisites:** None

**Learning objectives**

- Write small Python programs that read files, call an HTTP API and handle errors
- Use a virtual environment, Git and a terminal

**Topics and subtopics**

- **Python:** variables, data types, operators; functions and modules; classes and OOP; lists, dictionaries, sets, tuples; file handling; JSON and YAML; exception handling; package structure
- **Tooling:** virtual environments; pip and uv dependency management; Git and GitHub; basic Linux command line
- **Web and data:** REST APIs; HTTP methods and status codes; JSON request and response; authentication basics; async and await; basic SQL
- **Local AI setup:** install Ollama and pull a small model; first FastAPI endpoint (first look only)

**Theory exercises**

- Explain GET vs POST and what 200, 401, 404, 429 and 500 mean
- Explain why each project gets its own virtual environment

**Hands-on labs**

1. Read and write JSON and YAML files
2. Call a public REST API and handle a failed request
3. Query a SQLite table with a join
4. Stream an answer from a local model

**Deliverable:** A small CLI that calls an API, saves JSON and is committed to Git

**Completion criteria:** You can rebuild the CLI from a blank folder without copying

**Existing material:** [00-setup-and-local-llms.md](notes/00-setup-and-local-llms.md), [01-python-for-ai-engineering.md](notes/01-python-for-ai-engineering.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md), [ask_my_notes.py](lessons/ask_my_notes.py)

**Next:** Module 01 — Artificial Intelligence Fundamentals

---

## Module 01 — Artificial Intelligence Fundamentals

**Level:** Beginner · **Time:** 6–10 h · **Prerequisites:** None

**Learning objectives**

- Explain how AI, ML, deep learning, generative AI, foundation models, LLMs and agentic AI relate

**Topics and subtopics**

- **Basics:** what AI is; history and evolution; narrow vs general AI; rule-based systems; traditional vs modern AI; applications by industry; how computers learn patterns; intelligent systems; core terminology
- **Relationships:** AI, machine learning, deep learning, generative AI, foundation models, large language models, agentic AI

**Theory exercises**

- Draw the AI hierarchy from memory with one example per level
- Classify ten products as rule-based, ML or generative

**Hands-on labs**

1. Write a rule-based spam filter and list the messages it gets wrong

**Deliverable:** One-page glossary in your own words plus the hierarchy diagram

**Completion criteria:** You can explain each term to a non-technical person

**Existing material:** [lessons](01-ai-fundamentals/README.md)

**Next:** Module 02 — Machine Learning and Deep Learning Basics

---

## Module 02 — Machine Learning and Deep Learning Basics

**Level:** Beginner · **Time:** 25–40 h · **Prerequisites:** 00, 01

**Learning objectives**

- Train and evaluate a simple model
- Explain how a neural network learns

**Topics and subtopics**

- **Data tools:** NumPy; Pandas; basic statistics (mean, median, spread, correlation vs causation)
- **Machine learning:** supervised, unsupervised, semi-supervised and reinforcement learning; classification, regression, clustering; training, validation and test sets; features and labels; training vs inference; overfitting and underfitting; evaluation metrics; generalisation
- **Deep learning:** neural networks, neurons, layers; weights and biases; activation functions; forward propagation; backpropagation; loss functions; gradient descent; epochs; GPUs; PyTorch training loop
- **Optional background:** computer vision, CNNs and transfer learning

**Theory exercises**

- Mark each topic as needed for generative AI or optional background
- Explain precision vs recall with your own example

**Hands-on labs**

1. Compare two scikit-learn classifiers with cross-validation
2. Cluster a small dataset
3. Write a PyTorch training loop
4. Optional: build SnapClassify

**Deliverable:** Notebook with model comparison and loss curve

**Completion criteria:** You can diagnose overfitting from train and test scores

**Existing material:** [01a-ml-dl-and-computer-vision-primer.md](notes/01a-ml-dl-and-computer-vision-primer.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 03 — NLP Fundamentals

---

## Module 03 — NLP Fundamentals

**Level:** Beginner · **Time:** 12–18 h · **Prerequisites:** 00, 02

**Learning objectives**

- Turn text into features
- Know when keyword methods still beat embeddings

**Topics and subtopics**

- **Basics:** what NLP is; evolution; text preprocessing; tokenization; sentence segmentation; stop-word removal; stemming; lemmatization; n-grams
- **Representations:** Bag of Words; TF-IDF; word embeddings; Word2Vec; GloVe; semantic similarity
- **Tasks:** named entity recognition; text classification; sentiment analysis
- **Perspective:** traditional NLP vs transformer-based NLP

**Theory exercises**

- Explain why TF-IDF down-weights common words
- List two cases where keyword search wins

**Hands-on labs**

1. Build a preprocessing pipeline
2. Implement Bag of Words and TF-IDF from scratch
3. Compare keyword and semantic search on the same queries

**Deliverable:** Search comparison with queries, results and observations

**Completion criteria:** You can predict which method wins for a new query type

**Existing material:** [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 04 — Generative AI Fundamentals

---

## Module 04 — Generative AI Fundamentals

**Level:** Beginner · **Time:** 10–15 h · **Prerequisites:** 01, 02, 03

**Learning objectives**

- Explain how an LLM produces a response step by step
- Choose between model types

**Topics and subtopics**

- **Landscape:** generative vs discriminative AI; model categories; text, image, audio, video and code generation; diffusion basics; multimodal models
- **Models:** foundation models; large and small language models; open-weight vs proprietary; providers and families; parameters
- **Lifecycle:** training vs inference; pre-training; fine-tuning; instruction tuning; RLHF; DPO; quantization
- **Behaviour:** tokens and tokenization; token counting; context windows; temperature; top-p and top-k; hallucinations; limitations; reading benchmarks

**Theory exercises**

- Write the steps from prompt to response
- Explain why a model can be confidently wrong

**Hands-on labs**

1. Count tokens for English, Hindi and code
2. Sample one prompt at several temperatures
3. Trigger and document a hallucination

**Deliverable:** Short report on temperature, tokens and one hallucination

**Completion criteria:** You can explain tokens, context window and sampling without notes

**Existing material:** [02-llm-architecture-and-ecosystem.md](notes/02-llm-architecture-and-ecosystem.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 05 — Transformer Architecture and LLM Internals

---

## Module 05 — Transformer Architecture and LLM Internals

**Level:** Intermediate · **Time:** 12–18 h · **Prerequisites:** 02, 04

**Learning objectives**

- Explain self-attention and next-token prediction
- Connect internals to cost and latency

**Topics and subtopics**

- **History:** RNNs and LSTMs; why transformers took over; encoder, decoder and encoder-decoder
- **Inside a block:** token embeddings; positional encoding; self-attention; query, key, value; multi-head attention; attention masks; causal attention; feed-forward networks; transformer blocks
- **Inference:** decoder-only models; next-token prediction; context window; inference process; KV cache; quantization

**Theory exercises**

- Trace one sentence to tokens, vectors and output on paper
- Explain why long prompts are slower

**Hands-on labs**

1. Implement self-attention in NumPy
2. View attention heads with BertViz
3. Measure latency against prompt length

**Deliverable:** Annotated diagram plus the NumPy attention script

**Completion criteria:** You can explain query, key and value with an analogy and a formula

**Existing material:** [02-llm-architecture-and-ecosystem.md](notes/02-llm-architecture-and-ecosystem.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 06 — LLM APIs, Models and Prompt Engineering

---

## Module 06 — LLM APIs, Models and Prompt Engineering

**Level:** Intermediate · **Time:** 20–30 h · **Prerequisites:** 00, 04

**Learning objectives**

- Call local and hosted models safely from Python
- Improve prompts with measured evidence

**Topics and subtopics**

- **APIs:** model APIs; authentication; API keys and secrets; OpenAI, Anthropic, Gemini and open-model APIs; OpenAI-compatible APIs; Ollama; Hugging Face; model selection and parameters; streaming; structured output and JSON mode; function and tool calling; retries, timeouts, error handling
- **Prompting:** system, user and assistant messages; zero-shot, few-shot, role, contextual and structured prompting; templates; output constraints; chaining; decomposition; context engineering; injection awareness; prompt versioning
- **First evaluation:** golden dataset; exact-match and LLM-as-judge scoring; comparing latency, quality and cost

**Theory exercises**

- Explain which errors to retry
- Rewrite a vague prompt and justify each change

**Hands-on labs**

1. One client interface over two providers
2. Schema-validated extraction with retries
3. Score three prompt styles on a golden set

**Deliverable:** Provider comparison app with a quality, latency and cost table

**Completion criteria:** You can show one prompt change that improved a measured score

**Existing material:** [01-python-for-ai-engineering.md](notes/01-python-for-ai-engineering.md), [03-prompt-engineering-and-evaluation.md](notes/03-prompt-engineering-and-evaluation.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 07 — Embeddings Fundamentals

---

## Module 07 — Embeddings Fundamentals

**Level:** Intermediate · **Time:** 10–15 h · **Prerequisites:** 03, 05, 06

**Learning objectives**

- Generate, compare and evaluate embeddings

**Topics and subtopics**

- **Concepts:** what embeddings are; text to vectors; word, sentence and document embeddings; dense and sparse; dimensions; semantic meaning
- **Similarity:** cosine similarity; dot product; Euclidean distance; normalisation
- **Choosing:** embedding models; local vs API; multilingual; selection; limitations; evaluation

**Theory exercises**

- Show when dot product equals cosine similarity

**Hands-on labs**

1. Generate embeddings with two models
2. Plot them in 2D with PCA
3. Compare keyword and semantic search
4. Measure recall@k on your own pairs

**Deliverable:** Embedding model comparison with a plot and recall numbers

**Completion criteria:** You can justify an embedding model choice with your data

**Existing material:** [00-setup-and-local-llms.md](notes/00-setup-and-local-llms.md), [04-retrieval-and-vector-infrastructure.md](notes/04-retrieval-and-vector-infrastructure.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md), [ask_my_notes.py](lessons/ask_my_notes.py)

**Next:** Module 08 — Vector Databases and Vector Search

---

## Module 08 — Vector Databases and Vector Search

**Level:** Intermediate · **Time:** 18–26 h · **Prerequisites:** 07

**Learning objectives**

- Store, search, update and back up vectors
- Explain exact vs approximate search

**Topics and subtopics**

- **Foundations:** databases; SQL vs NoSQL; vectors; vector databases; vector vs traditional search
- **Data model:** collections and namespaces; documents and metadata; CRUD; persistence
- **Indexing:** similarity search; ANN; exact vs approximate; HNSW; IVF; product quantization
- **Operating:** metadata filtering; hybrid search; performance; scaling; backup and recovery
- **Tools:** FAISS; ChromaDB first, then pgvector and Qdrant; survey Weaviate and Pinecone

**Theory exercises**

- Explain the recall vs speed trade-off in HNSW

**Hands-on labs**

1. Create, store, search, update, delete, filter
2. Persist and reload
3. Benchmark exact vs HNSW vs IVF
4. Back up and restore a collection

**Deliverable:** Benchmark table and a working CRUD script

**Completion criteria:** You can restore a deleted collection from backup

**Existing material:** [04-retrieval-and-vector-infrastructure.md](notes/04-retrieval-and-vector-infrastructure.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 09 — RAG Fundamentals

---

## Module 09 — RAG Fundamentals

**Level:** Intermediate · **Time:** 25–35 h · **Prerequisites:** 06, 07, 08

**Learning objectives**

- Build a RAG pipeline by hand, then with a framework

**Topics and subtopics**

- **Why:** what RAG is; problems it solves; RAG vs fine-tuning; RAG vs long-context prompting
- **Ingestion:** loaders; preprocessing; text extraction; chunking and overlap; embeddings; vector storage
- **Answering:** query embedding; similarity search; retrieval; context construction; prompt augmentation; generation; grounded answers; citations; conversational RAG
- **Serving basics:** wrap the pipeline in a FastAPI endpoint and a simple Dockerfile

**Theory exercises**

- Draw the ingestion and query pipelines from memory

**Hands-on labs**

1. RAG over text files
2. RAG over PDFs and several documents
3. RAG over web pages
4. Metadata filtering
5. Conversational RAG
6. Rebuild with LangChain or LlamaIndex

**Deliverable:** Mini-RAG with citations and an API

**Completion criteria:** It cites sources and says it does not know for off-topic questions

**Existing material:** [04-retrieval-and-vector-infrastructure.md](notes/04-retrieval-and-vector-infrastructure.md), [ask_my_notes.py](lessons/ask_my_notes.py), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 10 — Advanced RAG and RAG Optimization

---

## Module 10 — Advanced RAG and RAG Optimization

**Level:** Advanced · **Time:** 25–35 h · **Prerequisites:** 09

**Learning objectives**

- Improve retrieval and prove it with numbers

**Topics and subtopics**

- **Chunking:** fixed, recursive, semantic, parent-child, structure-aware; metadata enrichment
- **Retrieval:** query rewriting and expansion; multi-query; HyDE; BM25; dense and sparse; hybrid search; Reciprocal Rank Fusion; reranking with cross-encoders; context compression; contextual retrieval; multi-step retrieval
- **Patterns:** Self-RAG; Corrective RAG; GraphRAG; multimodal RAG; agentic RAG
- **Evaluation:** precision and recall; faithfulness; answer relevance; failure analysis

**Theory exercises**

- Classify five wrong answers as parsing, retrieval, generation or prompt failures

**Hands-on labs**

1. Baseline the Module 09 app
2. Add one technique at a time and re-measure
3. Try semantic chunking and corrective RAG

**Deliverable:** Before-and-after quality report

**Completion criteria:** Every technique you kept has a measured gain

**Existing material:** [05-production-rag-optimisation.md](notes/05-production-rag-optimisation.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 11 — AI Agents Fundamentals

---

## Module 11 — AI Agents Fundamentals

**Level:** Intermediate · **Time:** 18–26 h · **Prerequisites:** 06 (09 for retrieval tools)

**Learning objectives**

- Build an agent in plain Python
- Know when not to use one

**Topics and subtopics**

- **Concepts:** what an agent is; LLM vs chatbot vs workflow vs agent; what makes it agentic; architecture and loop; autonomy levels; deterministic workflows vs agents; limitations
- **Capabilities:** reasoning and planning; tool use; function calling; tool selection and execution; observation and feedback; decision-making
- **State:** state management; short-term and long-term memory (episodic, semantic, procedural); conversation history; agent context
- **Safety:** human-in-the-loop; step limits; tool error handling

**Theory exercises**

- Decide workflow or agent for five tasks and justify

**Hands-on labs**

1. One-tool agent
2. Add several tools and parallel calls
3. Add state and memory
4. Add limits and failure handling

**Deliverable:** Tool-using agent with a visible trace

**Completion criteria:** A failing tool does not crash it and it cannot loop forever

**Existing material:** [08-agents-tools-and-memory.md](notes/08-agents-tools-and-memory.md), [my_first_agent.py](lessons/my_first_agent.py), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 12 — AI Agent Frameworks and Orchestration

---

## Module 12 — AI Agent Frameworks and Orchestration

**Level:** Advanced · **Time:** 22–32 h · **Prerequisites:** 11

**Learning objectives**

- Build stateful, resumable agents with a framework

**Topics and subtopics**

- **Frameworks:** LangGraph (primary); LangChain; LlamaIndex; Microsoft Agent Framework; Semantic Kernel (concepts)
- **Concepts:** framework architecture; chains and orchestration; tool registration; structured output; state; nodes and edges; conditional routing; loops; checkpointing; persistence; memory; error recovery; human approval; streaming; tracing and debugging

**Theory exercises**

- Map each framework feature to what you hand-wrote in Module 11

**Hands-on labs**

1. Tool-using agent
2. Multi-step agent
3. Research agent
4. Document analysis agent
5. Agent with memory
6. Agent with RAG tools

**Deliverable:** LangGraph agent that pauses, restarts and resumes

**Completion criteria:** It resumes from a checkpoint after the process is killed

**Existing material:** [09-agent-orchestration-and-human-oversight.md](notes/09-agent-orchestration-and-human-oversight.md), [08-agents-tools-and-memory.md](notes/08-agents-tools-and-memory.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 13 — Advanced Agents and Multi-Agent Systems

---

## Module 13 — Advanced Agents and Multi-Agent Systems

**Level:** Advanced · **Time:** 22–32 h · **Prerequisites:** 12

**Learning objectives**

- Apply agent patterns
- Measure whether more agents actually help

**Topics and subtopics**

- **Patterns:** planning; reflection; ReAct; plan-and-execute; tool-use; router
- **Teams:** supervisor and worker agents; subagents; collaboration; delegation; parallel and sequential execution; CrewAI
- **Coordination:** shared state; isolated memory; communication; typed messages; A2A; failure recovery; termination; approvals; orchestration
- **Quality:** agent evaluation; cost and latency of multiple agents

**Theory exercises**

- Argue for or against multi-agent on a given task

**Hands-on labs**

1. Supervisor with two specialists
2. Same tasks with one agent; compare
3. A2A discovery and delegation

**Deliverable:** Single vs multi-agent comparison with success rate, tokens and latency

**Completion criteria:** Your recommendation is backed by the comparison

**Existing material:** [10-multi-agent-systems.md](notes/10-multi-agent-systems.md), [08-agents-tools-and-memory.md](notes/08-agents-tools-and-memory.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 14 — MCP and Agent Integrations

---

## Module 14 — MCP and Agent Integrations

**Level:** Advanced · **Time:** 15–22 h · **Prerequisites:** 11

**Learning objectives**

- Build and consume MCP servers safely

**Topics and subtopics**

- **Protocol:** what MCP is and why; architecture; clients and servers; tools, resources, prompts; STDIO; Streamable HTTP; local and remote servers; tool discovery
- **Security:** authentication; authorization; input validation; rate limiting; multi-tenant scoping; safe tool access
- **Integration:** connecting agents; external APIs; OAuth; webhooks

**Theory exercises**

- Explain the difference between MCP and A2A

**Hands-on labs**

1. Simple MCP server
2. MCP client
3. Connect an agent
4. Integrate an external tool
5. Add auth and an allow-list

**Deliverable:** MCP server with tests that prove disallowed calls are rejected

**Completion criteria:** An unauthorised caller cannot use any tool

**Existing material:** [11-mcp-security-and-governance.md](notes/11-mcp-security-and-governance.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 15 — AI Security and Responsible AI

---

## Module 15 — AI Security and Responsible AI

**Level:** Advanced · **Time:** 15–22 h · **Prerequisites:** 09, 11, 14

**Learning objectives**

- Threat-model and defend a RAG app and an agent

**Topics and subtopics**

- **Secrets and access:** API key protection; secrets management; authentication; authorization; least privilege; agent permissions; vector database access control; rate limiting; abuse prevention
- **Data:** privacy; PII protection; data leakage; secure logging
- **Attacks:** prompt injection; indirect injection; RAG data poisoning; tool abuse; unsafe execution; sandboxing
- **Controls:** output validation; guardrails (Guardrails AI, NeMo); human approval; hallucination risk
- **Responsibility:** governance; responsible AI, bias and fairness; DPDP and GDPR (study aid, not legal advice); OWASP LLM Top 10

**Theory exercises**

- Threat-model your RAG app on one page

**Hands-on labs**

1. Attack your own app with injected documents
2. Add guards and re-test
3. Redact PII before indexing

**Deliverable:** Red-team report: attack, result, fix

**Completion criteria:** Every attack that worked has a fix and a regression test

**Existing material:** [11-mcp-security-and-governance.md](notes/11-mcp-security-and-governance.md), [04-retrieval-and-vector-infrastructure.md](notes/04-retrieval-and-vector-infrastructure.md), [08-agents-tools-and-memory.md](notes/08-agents-tools-and-memory.md)

**Next:** Module 16 — AI Evaluation, Monitoring and Observability

---

## Module 16 — AI Evaluation, Monitoring and Observability

**Level:** Advanced · **Time:** 20–30 h · **Prerequisites:** 06, 10, 13

**Learning objectives**

- Trace, score and alert on an AI application

**Topics and subtopics**

- **Why:** why ordinary monitoring is not enough
- **Evaluation:** LLM, RAG and agent evaluation; correctness, faithfulness, relevance, retrieval quality, hallucination; evaluation datasets; human and automated evaluation; regression testing; production feedback loops
- **Operations:** latency, tokens, cost and tool monitoring; agent tracing; distributed tracing; error analysis; drift
- **Tools:** OpenTelemetry; Arize Phoenix (start here); Langfuse; LangSmith; Opik; Prometheus and Grafana

**Theory exercises**

- Define five SLIs for a RAG service

**Hands-on labs**

1. Trace the observability demo
2. Score traces with a judge
3. Calibrate the judge on 20 human labels
4. Add an eval gate in CI

**Deliverable:** Dashboard plus an eval gate that blocks a planted regression

**Completion criteria:** You can find why one specific answer was bad from its trace

**Existing material:** [12-deployment-and-observability.md](notes/12-deployment-and-observability.md), [observability-guide.md](notes/observability-guide.md), [observability demo](projects/observability-demo/README.md), [03-prompt-engineering-and-evaluation.md](notes/03-prompt-engineering-and-evaluation.md)

**Next:** Module 17 — AI Deployment Strategies

---

## Module 17 — AI Deployment Strategies

**Level:** Advanced → Production · **Time:** 35–55 h · **Prerequisites:** 09, 11, 15, 16

**Learning objectives**

- Choose the simplest deployment that meets the need
- Deploy the same app at several levels

**Topics and subtopics**

- **Level 1 local:** Python apps; Ollama; local embeddings and vector DBs; local RAG and agents; configuration; local API; Streamlit
- **Level 2 containers:** FastAPI; Uvicorn; Docker; Dockerfile; multi-stage builds; Compose; persistent storage; environment variables; networking
- **Level 3 server or VM:** Linux VMs; AWS EC2; Azure VMs; process management; Nginx; HTTPS; domains; logs; monitoring; restart and recovery
- **Level 4 PaaS:** Render; Railway; Fly.io; Hugging Face Spaces; Azure App Service; Google Cloud Run; Amazon ECS Express Mode
- **Level 5 serverless:** AWS Lambda; Azure Functions; Cloud Run functions; event-driven flows; statelessness; cold starts; timeouts; limits for agents; background processing
- **Level 6 distributed:** workers; task queues; Redis; brokers; async execution; scheduling; long-running tasks; durable state; retry; idempotency; webhooks
- **Level 7 Kubernetes:** Deployments, Services, ConfigMaps, Secrets, volumes, HPA, Ingress, requests and limits, GPUs, Helm, EKS
- **Level 8 managed AI:** managed inference; agent runtimes (Bedrock AgentCore and others); cloud AI platforms on AWS, Azure, GCP; managed vector DBs and embeddings; managed workflows; SageMaker
- **Delivery:** CI/CD with eval gates; versioning; rollback; runbooks; SLOs

**Theory exercises**

- For three workloads, pick a level and justify it
- Explain why a long agent run does not fit a plain request handler

**Hands-on labs**

1. Levels 1–2 required
2. Level 3 or 4: one deployment
3. Level 6: queue and worker for a long task
4. Levels 5, 7, 8: at least one

**Deliverable:** Deployed app with a runbook and cost estimate

**Completion criteria:** You can redeploy and roll back from your own runbook

**Existing material:** [12-deployment-and-observability.md](notes/12-deployment-and-observability.md), [12a-cloud-ai-on-aws.md](notes/12a-cloud-ai-on-aws.md), [12c-kubernetes-and-sre-observability.md](notes/12c-kubernetes-and-sre-observability.md), [v2-topics-study-guide.md](notes/v2-topics-study-guide.md)

**Next:** Module 18 — AI, Token and Cost Optimization

---

## Module 18 — AI, Token and Cost Optimization

**Level:** Production · **Time:** 18–28 h · **Prerequisites:** 10, 13, 16

**Learning objectives**

- Cut cost and latency without losing measured quality

**Topics and subtopics**

- **Tokens:** input, output and cached tokens; context window; counting; limits; pricing; consumption patterns
- **Prompt and context:** concise prompts; no repeated instructions; template optimisation; removing irrelevant context; window management; history summarisation; sliding window; selective and dynamic context; structured output; fewer output tokens
- **Models:** selection by task; small vs large; routing; local vs cloud; quantization; batching; streaming; speculative decoding; caching
- **RAG:** chunk size; top-k; metadata filters; retrieval and embedding caches; reranking trade-offs; compression; avoiding redundant retrieval; hybrid tuning
- **Agents:** fewer loops; no repeated tool calls; limited tool output; smart tool selection; limited context; termination; subagent and parallel trade-offs; per-task routing; result caching
- **Measurement:** cost per request, user, agent task and RAG query; tokens per stage; latency; throughput; cache hit ratio; model usage; cost vs quality

**Theory exercises**

- Name an optimisation that can raise cost and explain why

**Hands-on labs**

1. Build a cost tracker
2. Baseline an unoptimised app
3. Apply one change at a time
4. Compare tokens, cost, latency and quality

**Deliverable:** Before-and-after report with your measured numbers

**Completion criteria:** Savings are shown at equal or acceptable quality

**Existing material:** [05-production-rag-optimisation.md](notes/05-production-rag-optimisation.md), [12-deployment-and-observability.md](notes/12-deployment-and-observability.md), [02-llm-architecture-and-ecosystem.md](notes/02-llm-architecture-and-ecosystem.md)

**Next:** Module 20 — Capstone Projects

---

## Module 19 — Fine-Tuning and Model Adaptation

**Level:** Specialisation · **Time:** 20–30 h · **Prerequisites:** 02, 05, 06, 10 · **Optional**

**Learning objectives**

- Decide whether to fine-tune, and do it once

**Topics and subtopics**

- **Decision:** prompting vs RAG vs fine-tuning; when it is unnecessary; adaptation trade-offs
- **Data:** dataset preparation; training and validation sets; synthetic data
- **Methods:** supervised and instruction fine-tuning; PEFT; LoRA; QLoRA; quantization; DPO; distillation
- **Delivery:** evaluation; limitations; model cards; GGUF and Ollama; vLLM

**Theory exercises**

- Write a decision log for one use case

**Hands-on labs**

1. QLoRA run on a free GPU
2. Compare with the base model
3. Run the result locally

**Deliverable:** Decision log and comparison table

**Completion criteria:** You can defend the decision either way

**Existing material:** [06-fine-tuning-strategy.md](notes/06-fine-tuning-strategy.md), [07-parameter-efficient-fine-tuning.md](notes/07-parameter-efficient-fine-tuning.md)

**Next:** Module 20 — Capstone Projects

---

## Module 20 — Capstone Projects

**Level:** Expert / Production · **Time:** 60–100 h · **Prerequisites:** Varies per project

**Learning objectives**

- Combine modules into working, documented systems

**Topics and subtopics**

- **Projects:** P1 basic LLM app (after 06); P2 document chatbot (after 09); P3 production-oriented RAG (after 10); P4 tool-using agent (after 11); P5 agentic RAG (after 12); P6 multi-agent research assistant (after 13); P7 production agent platform (after 18)
- **Optional:** P8 AIOps incident agent; P9 autonomous software-engineering agent

**Theory exercises**

- Write a one-page design and success metrics before each project

**Hands-on labs**

1. Build, test, deploy and document each project

**Deliverable:** Per project: architecture, steps, tests, deployment and operating notes

**Completion criteria:** A stranger can run it from your README

**Existing material:** [13-capstone-project.md](notes/13-capstone-project.md), [15-autonomous-swe-agent.md](notes/15-autonomous-swe-agent.md), [observability demo](projects/observability-demo/README.md)

**Next:** Specialisations, or revisit weak modules

---

## Optional specialisations

| Code | Topic | After module | Material |
|---|---|---|---|
| S1 | Voice and real-time agents | 12, 17 | [12b-voice-and-real-time-agents.md](notes/12b-voice-and-real-time-agents.md) |
| S2 | Coding agents | 11, 14 | [13a-coding-agents.md](notes/13a-coding-agents.md) |
| S3 | Interview and career preparation | 20 | [14-interview-sprint.md](notes/14-interview-sprint.md) |
