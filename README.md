# RAG & AI Agents Masterclass

## V3: AI, Generative AI, RAG and Agentic AI

Beginner to production in modules `00`–`20`.

**New here? Follow [START_HERE.md](START_HERE.md) step by step.**
Applying it to your SRE agent: [mentorship track](mentorship/README.md).

1. Read the [syllabus](SYLLABUS_V3.md) and [roadmap](LEARNING_ROADMAP.md).
2. Open the folder for your module, for example [`00-prerequisites/`](00-prerequisites/README.md).
3. Do the labs, record them in the [implementation log](IMPLEMENTATION_LOG.md), then update [progress](PROGRESS.md).

Also: [coverage matrix](TOPIC_COVERAGE_MATRIX.md) · [deployment](DEPLOYMENT_STRATEGIES.md) · [optimization](AI_OPTIMIZATION_GUIDE.md) · [resources](RESOURCES.md) · [changelog](V3_CHANGELOG.md)

---

## V2 material (still valid, reused by V3)

Hands-on, brick-by-brick learning path for building production-grade RAG pipelines and Agentic AI systems,
starting with free local models (Ollama) and moving to hosted providers one at a time.

- **Syllabus:** [SYLLABUS.md](SYLLABUS.md): unified IIT Roorkee + Crio.Do path, 20 modules from basics to advanced (~33 weeks plus a setup week), plus an optional bonus capstone.
- **Source syllabi:** IIT programme (base) · 12-month v2 syllabus ([v2] bricks) · Crio.Do: [CRIO_SYLLABUS.md](CRIO_SYLLABUS.md) · **comparison:** [COMPARISON.md](COMPARISON.md)
- **Quick-start lessons:** [`lessons/`](lessons/): Ask My Notes (RAG) and My First Agent, runnable in minutes.
- **Notes:** one file per module in [`notes/`](notes/).
- **Projects** will live in [`projects/`](projects/) (`00-hello-local-llm/`, `01-llm-api-service/`, …) as we build them.

## Get started

```bash
git clone https://github.com/Machindra220/rag-agents-masterclass.git
cd rag-agents-masterclass
```

V3 is developed on the `V3` branch until it is merged into `main`. Start with [`lessons/`](lessons/), then `notes/00-setup-and-local-llms.md`.

## Notes

| Module | Notes |
|---|---|
| 0 Environment and Local Models | [notes/00-setup-and-local-llms.md](notes/00-setup-and-local-llms.md) |
| 1 Python for AI Engineering | [notes/01-python-for-ai-engineering.md](notes/01-python-for-ai-engineering.md) |
| 1A ML/DL Refresher & CV Primer | [notes/01a-ml-dl-and-computer-vision-primer.md](notes/01a-ml-dl-and-computer-vision-primer.md) |
| 2 LLM Architecture and Ecosystem | [notes/02-llm-architecture-and-ecosystem.md](notes/02-llm-architecture-and-ecosystem.md) |
| 3 Prompting, Evaluation, Reliability | [notes/03-prompt-engineering-and-evaluation.md](notes/03-prompt-engineering-and-evaluation.md) |
| 4 Retrieval and Vector Infrastructure | [notes/04-retrieval-and-vector-infrastructure.md](notes/04-retrieval-and-vector-infrastructure.md) |
| 5 Production RAG Optimisation | [notes/05-production-rag-optimisation.md](notes/05-production-rag-optimisation.md) |
| 6 Fine-Tuning Strategy | [notes/06-fine-tuning-strategy.md](notes/06-fine-tuning-strategy.md) |
| 7 Parameter-Efficient Adaptation (LoRA/QLoRA) | [notes/07-parameter-efficient-fine-tuning.md](notes/07-parameter-efficient-fine-tuning.md) |
| 8 Agents, Tools and Memory | [notes/08-agents-tools-and-memory.md](notes/08-agents-tools-and-memory.md) |
| 9 Orchestration and Human Oversight (LangGraph) | [notes/09-agent-orchestration-and-human-oversight.md](notes/09-agent-orchestration-and-human-oversight.md) |
| 10 Multi-Agent Systems | [notes/10-multi-agent-systems.md](notes/10-multi-agent-systems.md) |
| 11 MCP, Security, Governance | [notes/11-mcp-security-and-governance.md](notes/11-mcp-security-and-governance.md) |
| 12 Deployment and Observability | [notes/12-deployment-and-observability.md](notes/12-deployment-and-observability.md) |
| 12A Cloud AI on AWS | [notes/12a-cloud-ai-on-aws.md](notes/12a-cloud-ai-on-aws.md) |
| 12B Voice and Real-Time Agents | [notes/12b-voice-and-real-time-agents.md](notes/12b-voice-and-real-time-agents.md) |
| 12C Kubernetes and SRE Observability | [notes/12c-kubernetes-and-sre-observability.md](notes/12c-kubernetes-and-sre-observability.md) |
| 13A Coding Agents | [notes/13a-coding-agents.md](notes/13a-coding-agents.md) |
| 13 Capstone Project | [notes/13-capstone-project.md](notes/13-capstone-project.md) |
| 14 Interview Sprint | [notes/14-interview-sprint.md](notes/14-interview-sprint.md) |
| 15 Bonus: Autonomous SWE Agent | [notes/15-autonomous-swe-agent.md](notes/15-autonomous-swe-agent.md) |
| [v2] topics study guide (beginner explanations) | [notes/v2-topics-study-guide.md](notes/v2-topics-study-guide.md) |
| Observability guide (Phoenix + Prometheus/Grafana) | [notes/observability-guide.md](notes/observability-guide.md) · demo: [projects/observability-demo](projects/observability-demo/) |
| Reading recommendations (3 books + when to read them) | [notes/reading-recommendations.md](notes/reading-recommendations.md) |
| Not covered + resources | [notes/99-gaps-and-further-resources.md](notes/99-gaps-and-further-resources.md) |

Diagrams use Mermaid and render directly on GitHub. Code targets local Ollama models; blocks that need a model were not executed here, so expect small fixes as library APIs evolve.
