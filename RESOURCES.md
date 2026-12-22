# Resources

Books and courses with a reading plan: [notes/reading-recommendations.md](notes/reading-recommendations.md).

## Official documentation

| Topic | Link |
|---|---|
| Python | https://docs.python.org/3/ |
| scikit-learn / PyTorch | https://scikit-learn.org/ · https://pytorch.org/docs/ |
| Hugging Face | https://huggingface.co/docs |
| Ollama | https://github.com/ollama/ollama |
| Model providers | https://platform.openai.com/docs · https://docs.anthropic.com · https://ai.google.dev |
| Vector search | https://github.com/facebookresearch/faiss · https://docs.trychroma.com · https://github.com/pgvector/pgvector · https://qdrant.tech/documentation/ · https://weaviate.io/developers/weaviate · https://docs.pinecone.io |
| RAG frameworks | https://docs.langchain.com · https://docs.llamaindex.ai |
| Agents | https://docs.langchain.com/oss/python/langgraph/overview · https://learn.microsoft.com/en-us/agent-framework/ |
| MCP and A2A | https://modelcontextprotocol.io · https://a2a-protocol.org |
| Deployment | https://fastapi.tiangolo.com · https://docs.docker.com · https://kubernetes.io/docs/ · https://docs.aws.amazon.com · https://learn.microsoft.com/azure/ · https://cloud.google.com/docs |
| Observability | https://opentelemetry.io/docs/ · https://arize.com/docs/phoenix · https://langfuse.com/docs · https://docs.smith.langchain.com · https://github.com/comet-ml/opik |
| Security | https://genai.owasp.org |

## Foundational papers

| Paper | Link |
|---|---|
| Attention Is All You Need | https://arxiv.org/abs/1706.03762 |
| Retrieval-Augmented Generation | https://arxiv.org/abs/2005.11401 |
| ReAct | https://arxiv.org/abs/2210.03629 |
| LoRA / QLoRA | https://arxiv.org/abs/2106.09685 · https://arxiv.org/abs/2305.14314 |

## Verification status of fast-moving facts (checked 22 December 2026)

Several official sites were blocked by the authoring environment's network rules. "Search result" means the claim came
from web search results citing the source, not from reading the page. Re-check before relying on it.

| Fact | How checked | Source |
|---|---|---|
| ACP is now part of A2A; the ACP repository is archived | Page read | https://github.com/i-am-bee/acp |
| AutoGen is archived; Microsoft Agent Framework is its successor | Page read | https://github.com/microsoft/autogen |
| Cloud Functions is now Cloud Run functions | Page read | https://cloud.google.com/functions |
| Vertex AI pages now use "Gemini Enterprise Agent Platform" naming | Page read (Agent Engine rename unverified) | https://cloud.google.com/vertex-ai |
| Azure AI Foundry is now Microsoft Foundry; Agent Framework reached 1.0 | Search result | https://devblogs.microsoft.com/foundry/ |
| MCP standard transports are stdio and Streamable HTTP; HTTP+SSE deprecated; newer revisions change Streamable HTTP | Search result | https://modelcontextprotocol.io/specification/latest/basic/transports |
| A2A agent card path is `/.well-known/agent-card.json` | Search result | https://a2a-protocol.org |
| App Runner closed to new customers from 30 April 2026 | Search result | https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html |
| Langfuse Python SDK is at v5; `update_current_trace` was split into other calls in v4 | Search result | https://langfuse.com/docs/observability/sdk/upgrade-path |
| Lambda timeout limits and durable functions have changed | Search result, figures conflict | https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html |
| Bedrock AgentCore status and CLI | **Not verified** | https://docs.aws.amazon.com/bedrock-agentcore/ |
| `recreate_collection` deprecated in qdrant-client | **Not verified** | https://python-client.qdrant.tech |
