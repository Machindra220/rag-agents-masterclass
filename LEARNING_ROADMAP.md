# Learning Roadmap (V3)

Follow module numbers. Arrows show what you truly need first; anything not connected can be studied in parallel.

## Dependencies

```mermaid
flowchart TB
    M00[00 Prerequisites] --> M02[02 ML & DL]
    M01[01 AI fundamentals] --> M02
    M00 --> M03[03 NLP]
    M02 --> M03
    M01 --> M04[04 Generative AI]
    M02 --> M04
    M03 --> M04
    M04 --> M05[05 Transformers]
    M02 --> M05
    M04 --> M06[06 APIs & prompting]
    M05 --> M07[07 Embeddings]
    M06 --> M07
    M03 --> M07
    M07 --> M08[08 Vector DBs]
    M08 --> M09[09 RAG]
    M06 --> M09
    M09 --> M10[10 Advanced RAG]
    M06 --> M11[11 Agents]
    M11 --> M12[12 Frameworks]
    M12 --> M13[13 Multi-agent]
    M11 --> M14[14 MCP]
    M09 --> M15[15 Security]
    M11 --> M15
    M14 --> M15
    M10 --> M16[16 Evaluation & observability]
    M13 --> M16
    M15 --> M17[17 Deployment]
    M16 --> M17
    M16 --> M18[18 Optimization]
    M17 -. recommended .-> M18
    M10 -. optional .-> M19[19 Fine-tuning]
    M18 --> M20[20 Capstones]
```

## Stages

| Stage | Modules | You can then | Project |
|---|---|---|---|
| Beginner | 00–04 | Explain how AI and LLMs work | — |
| Fundamentals | 05–08 | Call models, measure prompts, search by meaning | P1 |
| Intermediate | 09–11 | Build RAG and a basic agent | P2, P3, P4 |
| Advanced | 12–16 | Orchestrate, secure and evaluate agents | P5, P6 |
| Production | 17–18, 20 | Deploy, optimize and operate | P7 |

## Threads that run through the course

Some skills start early and deepen later, so later modules are not the first time you meet them.

| Thread | Starts | Deepens |
|---|---|---|
| Evaluation | 06 golden set | 10, 13, then 16 |
| Tokens and cost | 04 counting, 06 comparison | 18 |
| Security | 06 secrets and injection awareness | 15 |
| Deployment | 00 FastAPI, 09 Dockerfile | 17 |

P3 needs an API and a Dockerfile before Module 17; Module 09 covers that minimum.

## Deployment progression (inside Module 17)

```mermaid
flowchart LR
    L[Local] --> D[Docker] --> V[VM or PaaS] --> S[Serverless] --> W[Queue + workers] --> K[Kubernetes] --> M[Managed AI platforms]
```

This is a learning order, not a ladder you must climb in production. See [DEPLOYMENT_STRATEGIES.md](DEPLOYMENT_STRATEGIES.md).

## Weekly rhythm (8–10 hours)

~3 h theory · ~5 h labs · ~1 h writing up in [IMPLEMENTATION_LOG.md](IMPLEMENTATION_LOG.md) and updating [PROGRESS.md](PROGRESS.md).

## Moving from V2

| V2 module | V3 module |
|---|---|
| 0 Setup, 1 Python | 00 |
| 1A ML/DL and vision | 02 |
| 2 LLM architecture | 04, 05 |
| 3 Prompting and evals | 06 (deeper evaluation in 16) |
| 4 Retrieval | 07, 08, 09 |
| 5 Production RAG | 10 |
| 6, 7 Fine-tuning | 19 |
| 8 Agents | 11 |
| 9 Orchestration | 12 |
| 10 Multi-agent | 13 |
| 11 MCP and security | 14, 15 |
| 12 Deployment and observability | 16, 17, 18 |
| 12A AWS, 12C Kubernetes | 17 |
| 12B Voice | Specialisation S1 |
| 13A Coding agents | Specialisation S2 |
| 13 Capstone | 20 |
| 14 Interview sprint | Specialisation S3 |
| 15 SWE agent | 20, project P9 |
