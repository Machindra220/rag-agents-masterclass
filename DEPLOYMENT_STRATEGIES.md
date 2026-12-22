# AI Deployment Strategies

Companion to [Module 17](17-ai-deployment/README.md). **Start with the simplest level that meets the need.**

Product details change often. Items marked **(check)** must be confirmed on the provider's site before you rely on them;
see the verification table in [RESOURCES.md](RESOURCES.md). No prices are quoted here on purpose: use each provider's pricing page.

## Which one do I need?

```mermaid
flowchart TD
    A{Only you use it?} -- yes --> L1[Local]
    A -- no --> B{Short requests,<br/>seconds not minutes?}
    B -- yes --> C{Traffic spiky<br/>or very low?}
    C -- yes --> S[Container PaaS that scales down,<br/>or serverless]
    C -- no --> P[PaaS or a single VM]
    B -- no --> D{Long or resumable<br/>agent tasks?}
    D -- yes --> W[API + queue + workers<br/>with durable state]
    W --> E{Many services, teams,<br/>or GPUs to schedule?}
    E -- yes --> K[Kubernetes]
    E -- no --> P2[Keep workers on VMs or PaaS]
```

## Comparison

| Method | Suitable workload | Complexity | Infrastructure | Scaling | Ops effort | Cost shape | Main limitations | Best use |
|---|---|---|---|---|---|---|---|---|
| Local | Learning, prototypes | Very low | Your laptop | None | Minimal | Hardware you own | Not reachable by others; model size limited by RAM | Modules 00–16 |
| Docker Compose | One-machine multi-service app | Low | Docker | Manual | Low | Host cost | Single point of failure | Reproducible demos |
| VM + Nginx | Steady small or medium service | Medium | Linux VM, domain, TLS | Vertical | You patch and monitor | Fixed per hour | You own recovery | Full control, self-hosted models |
| PaaS | Web APIs and UIs | Low | Provider runs it | Automatic within plan | Low | Per instance or per use | Instance limits, ephemeral disks, sleep on some tiers **(check)** | First public deployment |
| Serverless | Event-driven, bursty, short | Medium | Functions, triggers | Automatic | Low | Per invocation | Time limits, cold starts, stateless, large packages | Ingestion jobs, webhooks |
| Queue + workers | Long-running agent tasks | High | Broker, workers, state store | Add workers | Medium–high | Workers + broker | Retries need idempotency | Research and multi-step agents |
| Kubernetes | Many services, high scale | Very high | Cluster | HPA and node scaling | High | Cluster + nodes | Steep learning curve | Platform teams |
| Managed AI platform | Models, agents, vector search as services | Low–medium | Cloud account | Managed | Low | Per token, request or capacity | Lock-in, regional availability | Fast production on one cloud |

## The levels

### 1. Local
Ollama, local embeddings, an embedded vector DB, FastAPI and Streamlit. Keep configuration in `.env`.

### 2. Containers
Dockerfile (multi-stage, non-root), Compose for API + vector DB + Redis, volumes for data, secrets passed as environment variables.
Example: [Module 12 notes](notes/12-deployment-and-observability.md) (not yet run here).

### 3. Single server or VM
AWS EC2 or Azure VM. Run the app under systemd or Compose with a restart policy, put Nginx in front for HTTPS,
ship logs off the box, monitor disk and memory, and write down how to rebuild the server.

### 4. PaaS
Render, Railway, Fly.io, Hugging Face Spaces, Azure App Service, Google Cloud Run.
Fine for light APIs that call a hosted model. Poor for large local models, and for long agent runs inside a request.

**AWS note:** AWS App Runner stopped accepting new customers on 30 April 2026 (search result of AWS's availability notice; **check**).
AWS points new users to **Amazon ECS Express Mode**. The [AWS notes](notes/12a-cloud-ai-on-aws.md) still recommend App Runner and need updating.

### 5. Serverless
AWS Lambda, Azure Functions, Cloud Run functions (formerly Cloud Functions). Good for document ingestion triggered by an upload.
Execution time limits apply per invocation; Lambda's limits and its durable-function options have changed recently, so **check** the current quota.

### 6. Distributed agent architecture

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant Q as Queue
    participant W as Worker
    participant S as State store
    C->>A: POST /tasks (idempotency key)
    A->>S: create task: queued
    A->>Q: enqueue
    A-->>C: 202 + task id
    Q->>W: deliver (may repeat)
    W->>S: checkpoint each step
    W->>S: result: done
    W-->>C: webhook, or client polls
```

Rules: every step safe to repeat, state outside the worker, bounded retries with a dead-letter queue, a way to cancel.

### 7. Kubernetes
Separate deployments for API and workers, ConfigMaps and Secrets, persistent volumes, HPA (request rate or queue depth often
beats CPU for LLM apps), Ingress, requests and limits, GPU node pools only when you serve models yourself.
See [Kubernetes notes](notes/12c-kubernetes-and-sre-observability.md).

### 8. Managed AI and agent platforms

| Need | AWS | Azure | Google Cloud |
|---|---|---|---|
| Foundation models | Bedrock | Microsoft Foundry (formerly Azure AI Foundry) | Gemini Enterprise Agent Platform (Vertex AI naming is changing, **check**) |
| Agent runtime | Bedrock AgentCore **(check status)** | Foundry agent service **(check)** | Agent platform runtime **(check)** |
| Custom model hosting | SageMaker | Azure Machine Learning | Model endpoints |
| Managed RAG and vector search | Bedrock Knowledge Bases | Azure AI Search | Vertex search and vector services **(check names)** |
| Workflows | Step Functions | Logic Apps / Durable Functions | Workflows |

Third-party managed options include Pinecone, Qdrant Cloud and Weaviate Cloud. Treat anything labelled preview as not production-ready.

## Before any public deployment

- [ ] Authentication and rate limits ([Module 15](15-ai-security/README.md))
- [ ] Secrets outside the image and repository
- [ ] Tracing, error alerts and a spending alarm ([Module 16](16-ai-observability-evaluation/README.md))
- [ ] Rollback steps written down
- [ ] Delete what you are not using
