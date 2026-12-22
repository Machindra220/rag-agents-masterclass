# V3 Changelog

## Added
- `SYLLABUS_V3.md`: 21 modules (00–20) with objectives, prerequisites, topics, exercises, labs, deliverables, time and completion criteria.
- `LEARNING_ROADMAP.md`, `PROGRESS.md`, `TOPIC_COVERAGE_MATRIX.md`, `DEPLOYMENT_STRATEGIES.md`, `AI_OPTIMIZATION_GUIDE.md`,
  `RESOURCES.md`, `IMPLEMENTATION_LOG.md`, `CLAUDE.md`, `references/LESSON_TEMPLATE.md`.
- A folder with an index for each module (`00-prerequisites/` … `20-capstone-projects/`).

## New topics (not covered by V2 lesson files)
AI fundamentals; classical NLP; diffusion and non-text generation; VM, Nginx, PaaS and serverless deployment; queues,
idempotency and webhooks; responsible AI and fairness; backup of vector databases; product quantization; corrective RAG.

## Changed structure
- Module numbers now equal learning order. The V2 → V3 mapping is in the roadmap.
- Order differs from the V3 request: security (15) and evaluation (16) now come before deployment (17) and optimization (18).
- Fine-tuning (19) is optional. Voice, coding agents and interview preparation are specialisations S1–S3.

## Reused unchanged
All of `notes/`, `lessons/`, `projects/`, `SYLLABUS.md`, `CRIO_SYLLABUS.md` and `COMPARISON.md`. Nothing was moved or deleted.

## Known issues in reused material (fix when writing each V3 lesson)
| Where | Issue |
|---|---|
| `notes/10`, `SYLLABUS.md` | Teach ACP as separate from A2A |
| `notes/10`, `notes/v2-topics-study-guide.md` | AutoGen is archived; use Microsoft Agent Framework |
| `notes/v2-topics-study-guide.md` | A2A card path shown as `agent.json` |
| `notes/12a` | Recommends AWS App Runner for new deployments |
| `notes/11` | MCP transport description may lag the current specification |
| `notes/12` | Langfuse code uses an older SDK API |
| `notes/04` | `recreate_collection` may be deprecated (unverified) |
| Most code in `notes/` and `lessons/` | Never run against a real model |

## Fixed in V2 files
- 13 broken links from `notes/` to syllabus headings.
- One Mermaid diagram in `notes/06-fine-tuning-strategy.md` that did not render.

## Lessons written
- Module 01: three lessons and a spam-filter lab (the lab was run with Python 3.13).

## Not included
Lessons for the other modules and new projects; those are written module by module.
