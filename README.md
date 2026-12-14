# AI/ML Learning Lab

Hands-on curriculum for building LLM applications with the Claude API: tokenization, embeddings, RAG, prompting, agents, MCP, human-in-the-loop, guardrails, evals, and async workers. A running Autodesk Revit example ties it together.

## Structure

| Folder | What's in it |
| --- | --- |
| [revit_rag/](revit_rag/) | **Project 2:** RAG API over Revit help docs (FastAPI + ChromaDB): `app`, `rag_service`, `retriever`, `ingest_corpus`, `corpus/`. Days 62–77: LLM judge, prompt injection, PII, HITL, LangSmith dataset/evals/tracing, CI eval gate |
| [revit_rag/evaluation/](revit_rag/evaluation/) | Deterministic evals, retrieval-precision harness, RAGAS evals, corpus audit |
| [chatbots/](chatbots/) | **Project 1:** streaming multi-turn chatbot, tool use, chain-of-thought, structured output; stocks agent loop |
| [agents/](agents/) | Days 31–52: LangChain tools, ReAct, streaming/async agents, LlamaIndex, LangGraph, memory, persistence. Days 65–81: HITL, supervisor, MCP client/server, **Project 3** (agent + MCP + Postgres checkpointer + HITL over HTTP) |
| [celery_lab/](celery_lab/) | Days 53–59: Celery background jobs, pools, `group`/`chord`, queues, `acks_late` + idempotency, retry/backoff, rate limits |
| [foundations/](foundations/) | ML basics, tokenization, embeddings, vector DB, RAG basics, metadata filtering, prompting, notebooks |
| [system-design/helm-lab/](system-design/helm-lab/) | Helm chart for the RAG service (deployment, probes, HPA, ingress) |
| [system_design/](system_design/) | System-design practice: consistent hashing, DB and Redis notes |
| [DSA/](DSA/) | Python DSA practice: recursion, sorting, graphs, DP, LeetCode |
| [numpy_drills/](numpy_drills/) | Short daily NumPy drills |
| [practice/](practice/) | NumPy/Pandas tutorials, data analysis, LeetCode practice |
| [scratch/](scratch/) | Experiments outside the curriculum |
| [.github/workflows/](.github/workflows/) | `eval-gate.yml`: runs the RAG eval gate on every push to `main` |

## Notes and interview prep

| File | Purpose |
| --- | --- |
| [STATUS.md](STATUS.md) | Current position (source of truth) |
| [LEARNING_NOTES.md](LEARNING_NOTES.md) | Per-day notes |
| [INTERVIEW_LINES.md](INTERVIEW_LINES.md) | Interview one-liners by topic |
| [AI_INTERVIEW_QUESTIONS.md](AI_INTERVIEW_QUESTIONS.md) | AI-interviewer questions with short answers |
| [STAR.md](STAR.md) | Behavioral (STAR) stories |
| [READINESS.md](READINESS.md) | Interview readiness tracker |

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # fill in CLAUDE_API_KEY
```

## Running code (always from the repo root)

Use `python -m folder.file` (no `.py`). Running from the root lets every folder import `revit_rag`, the same way running `node` from the project root lets `node_modules` resolve.

```bash
python -m revit_rag.ingest_corpus              # build the vector DB from corpus/
uvicorn revit_rag.app:app --reload             # serve the RAG API (try revit_rag/api.http)
python -m revit_rag.evaluation.precision_eval  # retrieval precision, $0
python -m revit_rag.day77_eval_gate            # LangSmith eval gate (exit 1 below threshold)
python -m agents.day50_rag_tool                # agent that uses the RAG as a tool

docker start agent-pg                          # Postgres for Project 3
uvicorn agents.day81_hitl_api:app              # Project 3 API: /chat, /approve (409 while paused)

celery -A celery_lab.day53_tasks worker --loglevel=info   # terminal 1 (needs Redis)
python -m celery_lab.day55_group                          # terminal 2
```

Generated output is gitignored: Chroma DB folders (`revit_db_07_25/`, `metadata_filter/`, ...), `memory.db`, `project3.db`, `published.txt`.
