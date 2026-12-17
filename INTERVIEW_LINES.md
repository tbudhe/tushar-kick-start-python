# INTERVIEW_LINES.md — say these OUT LOUD

Rules: answer FIRST in one sentence, then one detail from MY project, then stop.
Every line here comes from something I built or measured (Day N = where in LEARNING_NOTES.md).
Updated at the end of every session. Next session opens with ONE line said cold.

---

## 0. Intro + stories (from STATUS.md interview kit)

**90-sec intro:** "I'm Tushar. I've spent 16 years building production systems end to end. Right now I'm an AI engineer at Autodesk building MSSP, a copilot agent that works directly in Contentful so marketers can set up A/B tests and launch campaigns without waiting on engineering. My background is systems at scale: at Walmart I scaled Scan & Go to 300,000 requests a minute, at Fidelity I built on the DX Exchange crypto platform, and at EY I built global SSO for 300,000+ users. On the side I've built a RAG service over Revit docs with its own retrieval evals, and a LangGraph agent with tools, persistent memory and async ingestion on Celery. What I keep learning is that the model is the easy part — the hard part is the platform around it: serving, throughput, cost, evals and reliability."

**Walmart p99 story:** "Checkout p99 was 5 seconds at peak. Prometheus traced it to the payment path. I reused the payment contract per checkout session instead of creating one each time, resized an under-sized connection pool, and moved non-critical work off the sync path onto a stream. p99 went from 5s to 2.97s at 300K requests a minute, blue/green, zero downtime. LLM serving is the same problem: p99, throughput, cost per request."

**Regression found by my own eval (Day 62):** "After a repo reorganisation, my eval script was the first thing to fail — a stale import meant the API itself was broken. That's why I treat the eval suite as a smoke test on every change."

---

## 1. LLM fundamentals (Days 0–16, 43)

- **Training vs inference:** "Training changes the weights — predict, measure loss, nudge weights with gradient descent. Everything I build with RAG and prompting is inference; it never touches the weights."
- **Overfitting:** "The model memorised the examples instead of the pattern; a held-out test split gives the honest score."
- **How an LLM generates:** "It tokenises the text, uses self-attention to relate every token to every other, and predicts the next token one at a time."
- **Pretraining / SFT / RLHF:** "Pretraining learns language from next-token prediction at scale; SFT teaches instruction-following from curated examples; RLHF shapes behaviour toward what humans prefer."
- **Why LLMs hallucinate:** "Softmax always picks some next token — there's no 'I don't know' option — so without the facts it produces a confident, plausible wrong answer."
- **Prefill vs decode:** "Prefill reads the whole prompt in parallel and sets time-to-first-token; decode generates one token at a time and sets streaming speed."
- **Model choice:** "It's a spec-sheet decision — context window, cost, latency, quality on my task — not 'biggest model wins'."
- **Temperature (Day 76):** "Temperature controls how random the next-token pick is - it divides the scores before softmax. Low, near 0, almost always picks the top token, so I use it for RAG answers, extraction and LLM judges. High, around 1, spreads the picks for creative text. Even 0 isn't perfectly deterministic, so evals still need repetitions. And some newer models, like the one I use, reject temperature entirely, so repeatability has to come from the eval design - more questions and repetitions - not a sampling knob."
- **Fine-tune vs RAG vs prompt:** "One question: did it not know, or did it know and misbehave? Knowledge gap → RAG. Behaviour gap → prompting first, fine-tuning only if prompting maxes out."

## 2. RAG (Days 2–7, 17–21, 38–42)

- **RAG in one breath:** "Chunk and embed the docs, embed the question, fetch the nearest chunks, and have the LLM answer only from those."
- **Why chunk:** "One vector is one meaning — embed 40 pages as one and every question scores weakly. Overlap keeps a sentence cut at a boundary whole in at least one chunk."
- **Threshold:** "Vector DBs return the closest, not the relevant. I calibrated: relevant distances 0.18–0.75, junk 1.69+, so I set 1.2 — the threshold is an experiment's output, not a guess."
- **Metadata filter:** "It's a SQL WHERE that runs before the vector search, so you get a small honest result set instead of padded neighbours."
- **Refusal debugging:** "A refusal can come from three layers — filter, threshold, or the LLM's refusal prompt. I check them in order with evidence."
- **Ranking vs retrieval (Day 39–40):** "Vector search ranks aboutness, not answerhood. My eval showed hit@10 = 1.0 but hit@2 = 0.75 — the right chunk was always there, ranked too low. That's a reranking problem, not a data problem."
- **Frameworks (Day 38):** "LlamaIndex gave me my own pipeline with its defaults — same chunks, same ranking. It buys less code, not better retrieval, and constants don't port: it reports exp(-distance), so my 1.2 became 0.301."
- **Deploy (Day 41):** "The vector DB is derived data — rebuild it from the tracked corpus in the build step. And blue/green only works if someone flips the pointer: production served the toy corpus for two sessions."
- **Health check (Day 42):** "My /health reports identity, not liveness — collection name, count, embedder, threshold — read from the same handle the request path uses."
- **Vector indexes:** "Flat is exact and fine to about a million vectors; beyond that HNSW — a skip-list-like graph, what ChromaDB uses — for speed and recall if RAM allows, and IVF-PQ when memory is the limit at billion scale. Every ANN index trades recall for latency, so I measure recall@k against Flat as ground truth."
- **RAG from scratch (Day 66):** "Chunk by words with overlap, embed once, score with a dot product, keep the top k above a measured threshold - and if nothing passes, refuse in code before the LLM is ever called. That refusal is a guarantee, not a prompt request."
- **Chunk size (Day 66):** "The ceiling is the embedding model's token limit - MiniLM silently drops everything past 256 tokens. The floor is enough context to stand alone. Between those I tune with my retrieval eval."
- **PDF ingestion (Day 66):** "Extraction is lossy - scanned pages have no text and need OCR, and hyphenation and ligatures need cleaning. Each chunk keeps source and page for citations; the file goes to blob storage, the vector DB holds the vector, the text and a pointer."
- **Why rerank (Day 66):** "Embeddings score each chunk before the question exists, so they rank aboutness. A cross-encoder reads question and chunk together and scores answerhood - too slow for every chunk, so I retrieve 20-50 cheaply and rerank to the top 3. My eval showed why: hit@10 = 1.0 but hit@2 = 0.75."

## 3. Structured output + API contracts (Days 22–25)

- **Model output is untrusted input:** "I validate it at the boundary with a Pydantic schema and fail loud there, not silently downstream."
- **Typed response:** "Every branch of my pipeline returns one RagResponse; refusal is a declared field, `refused`, never a magic string clients have to match."
- **Statelessness:** "The Claude API is stateless — conversation memory is the messages list I own and re-send, trimmed with a sliding window."
- **Streaming:** "It's SSE — text arrives in content_block_delta events and stop_reason is the stream's status code."

## 4. Tool use + agents (Days 26–37, 46–52)

- **What an agent is:** "A tool loop plus a budget: the model requests a tool, my code runs it and returns the result, until it answers in text — capped with a max-iteration guard and a forced final answer."
- **Model never executes:** "The model only writes a structured request; my code runs the function."
- **Tool errors:** "A failed tool returns a tool_result with is_error true, so the model can recover — never let the exception escape the loop."
- **Tool descriptions:** "The description is prompt engineering — the model routes on it."
- **Latency:** "Async overlaps waiting, but a chain of dependent tool calls stays serial — the only latency lever is fewer rounds."
- **Grounding leak (Day 50):** "When I wrapped my RAG as an agent tool, the inner pipeline said 'I don't know' and the outer agent answered from training data anyway. Wrapping a grounded pipeline in an agent drops the guarantee unless the agent is forced to answer only from the tool."
- **Memory:** "A checkpointer is a session store for the graph — thread_id is the cookie. LangGraph loads history before the run and saves after. With SqliteSaver it survives a process restart; memory is input to the LLM, not a cached answer."
- **LangGraph vs hand loop:** "ToolNode and tools_condition are my hand-written while loop, prebuilt. I wrote it by hand first so I know what the framework does."

## 5. Celery + Redis (Days 53–61)

- **Why Celery:** "The caller gets a task_id instantly; the slow job runs in a worker, so it survives API restarts, doesn't steal request capacity, and scales on its own."
- **Pool choice:** "I measured it: threads took IO-bound work from 8s to 2s and did nothing for CPU work; processes took CPU work from 6.3s to 1.9s. LLM-calling workers get threads, CPU-heavy ingestion gets prefork."
- **Queues:** "LLM calls and ingestion go on separate queues, each with the right pool, so a 1,000-document ingest can't starve user-facing LLM calls."
- **Chord:** "Ingest fans out as a chord — chunks embed in parallel and the callback flips the collection pointer only when every chunk succeeded."
- **acks_late:** "Ingest tasks ack after they finish, so an OOM-kill doesn't drop work — the message is redelivered. That's at-least-once, so the tasks are idempotent."
- **PENDING:** "PENDING means Celery found no record of that id — not 'queued'. A real status API keeps its own status row."
- **visibility_timeout:** "It must be longer than the slowest task, or Redis assumes the worker died and hands the task to a second worker — a duplicate."
- **Retries on 429:** "Exponential backoff with jitter, so 500 throttled workers don't retry in lockstep — and rate_limit so the 429 doesn't happen in the first place."
- **Redis durability:** "Redis as a broker isn't durable by default — I'd turn on AOF and set maxmemory-policy noeviction. If loss is unacceptable, like payments, RabbitMQ or SQS."
- **Rate limit across servers:** "INCR a per-user-per-minute key with a 60s expiry and check the returned value; over the limit returns 429. A sliding window uses a sorted set to avoid the boundary burst."

## 6. Evals + observability (Days 18–21, 40, 62)

- **Two layers:** "Retrieval I test deterministically with a golden set and hit@k / MRR — no LLM, free in CI. Generation I test with an LLM-as-judge for faithfulness."
- **LLM-as-judge:** "A narrow binary rubric — is every claim supported by the retrieved chunks — and I spot-check the judge against my own labels first, because an unvalidated judge is just a second unverified model."
- **Faithfulness ≠ truth:** "Faithfulness measures grounding in the retrieved context, not truth. Refusals score 0 on it, so I exclude them and track refusal_rate separately."
- **The RAGAS triad:** "Context precision grades retrieval, faithfulness grades grounding, answer relevancy grades direction."
- **The label set IS the test (Day 40):** "My first golden set labelled by topic and scored 100% on a known bug. Label the chunk that ANSWERS, not the one ABOUT the topic."
- **Grade the real evidence (Day 19):** "The judge grades the chunks the pipeline actually returned — re-retrieving in the eval is a guess about the past."
- **Offline + online:** "Offline, I run the golden set plus judges on every prompt or model change, as a regression gate. Online, I trace production with LangSmith and sample real traffic into the dataset, so the eval set grows from real failures."
- **Test the tester (Day 63):** "Before trusting my judge, I fed it my real chunks with a fabricated answer — it said NO. Faithfulness came out 4/4 on answered questions, refusals tracked separately at 1/5."

- **Eval gate (Day 74):** "My eval gate runs the golden set through LangSmith with a faithfulness judge and exits non-zero below a threshold, so CI blocks the deploy even when every unit test passes - swapping Haiku for Opus is a deploy too."
- **Flaky gate (Day 74):** "With only four judged questions one vote moves the score 25 percent, so the gate flips on noise. I fix that with 30 to 50 questions and three repetitions per question, averaged."

- **Unit tests vs eval gate (Day 76):** "Unit tests are deterministic, so one failure blocks. LLM evals are probabilistic, so I gate on a threshold over enough samples - 30 to 50 questions, three repetitions - that one random judge vote can't flip the build."

## 7. Guardrails (Days 63–65)

- **Prompt injection:** "Instructions and data reach the LLM as one token stream, so text in the data can act as an instruction — it's SQL injection with no parameterized query."
- **Indirect injection:** "In RAG the dangerous one is indirect: a poisoned document gets ingested and retrieval hands it to the model — stored XSS for LLMs. Retrieved chunks are untrusted input."
- **Injection defense (Day 63):** "Tags and scanning lower the odds; limiting what the model can do limits the damage. I planted an injection in my Revit RAG — Opus and Haiku both ignored it 0 for 3 even untagged — but I don't count model training as my defense. My RAG has no tools, so the worst case is a wrong answer; in my agent, write tools need human approval."

- **PII redaction (Day 64):** "I redact PII before the LLM call, because the prompt leaves my trust boundary — vendor API, logs, traces. Regex swaps emails and phones for placeholders and my code restores them after; names need NER like Presidio. User questions get redacted per request, the corpus once at ingest." Proof (Day 64): I asked the model for the user's email — redacted it could only say [EMAIL_0], the raw control said the real address.

- **Output + agent guardrails (Day 65):** "Input guardrails lower the odds; output and agent guardrails limit the damage. I validate output with a Pydantic schema, force the agent to answer only from tool results, give it a tool allowlist and a step budget — all already in my code — and any irreversible write pauses for human approval."
- **Human-in-the-loop (Day 65):** "Reads run free; irreversible writes, like publishing a campaign in my Autodesk copilot, pause for a human. In LangGraph that's interrupt() plus a checkpointer, so the run can resume hours later on the same thread_id — and a denial goes back to the model as a tool result, not an exception." Proof (Day 65): I gated a publish tool — on deny the agent told the user it was not published and suggested next steps, no crash.
- **Prompt asks, gate enforces (Day 71):** "When I assembled my agent, the model asked the user to confirm the publish on its own - because my tool description says 'Irreversible' - so my approval gate never fired. That's a courtesy, not a control. The prompt asks; the gate in code enforces, because a different model or an injected instruction skips the courtesy."

## 8. Multi-agent (Day 67)

- **Supervisor (Day 67):** "A supervisor is a router whose branches are full agents, each with its own prompt, tools and history. Same model is fine - an agent is prompt plus tools, not a model. The split buys isolation and least privilege, and costs one extra LLM hop."
- **When to split (Day 67):** "Start with one agent; split only when the tool list or permissions demand it. In my copilot the reader can't publish because publish isn't in its tool list - architecture, not a prompt request - and unknown routes fall back to the read-only agent."

## 9. MCP (Days 68–70)

- **MCP in one breath (Day 68):** "MCP is a standard protocol that moves tools out of my agent into a separate server, and every server answers the same two calls: tools/list and tools/call. I built one - a Contentful server exposing get_entry, and a client with no tool code that discovered it and called it. The agent loop doesn't change; it forwards the call instead of running the function."
- **Why MCP (Day 68):** "Reuse and a clean boundary. The tool is written once in the server, and my agent, a teammate's agent and Claude Desktop all connect to it instead of each copying the schemas."
- **stdio vs HTTP (Day 68):** "Stdio starts the server as a child process - fine on a laptop. In Kubernetes a child lives inside its parent's container and shares its memory limit - I've seen spawned browser processes take pods down under Playwright - so in production the MCP server is its own Deployment behind a URL."
- **Who calls the tool (Day 69):** "The model never calls anything. It returns a tool name and an arguments dict - that's all. My own loop does the call: one line, FUNCTIONS[name](**args) for a local tool, or client.call_tool(name, args) over MCP. Same position in the same loop."
- **Why no URL per tool (Day 69):** "An MCP server isn't N routes - it's two endpoints with the tool name inside the message. That's what lets one client talk to GitHub, Drive and my own notes server without learning three URL layouts."
- **Registering a tool (Day 69):** "`@server.tool()` is registration, like app.get at startup - not a call. The type hints become the JSON schema and the docstring is shipped to the model as the description, so the docstring is load-bearing, not a comment."
- **MCP wired to the model (Day 70):** "I list the server's tools and pass them straight to the model as its tool list - the description is my docstring, the schema is my type hints. The model returns a name and arguments, and my client forwards that to the server with call_tool. I built it over my own notes repo and the model picked the right tool from the docstrings alone."
- **@tool vs MCP (Day 70):** "Both generate the schema from type hints and a docstring. A LangChain @tool lives inside one app; an MCP tool lives in a server any client can share. One agent, one codebase - @tool. Several agents or teams - MCP."

## 10. GenAI vs Agentic AI (Day 70)

- **GenAI vs Agentic (Day 70):** "GenAI generates, agentic AI acts. In GenAI my code owns the control flow - my RAG service is a fixed path: retrieve, prompt, answer. In agentic AI the model owns the control flow, inside guardrails that I set - tool allowlist, step budget, human approval on writes."

## 11. Project 3 assembled agent (Day 71)

- **Project 3 in one breath (Day 71):** "My Project 3 agent is one LangGraph loop with three tools - a price lookup, my Revit RAG pipeline wrapped as a tool, and a publish action behind a human-approval gate - plus a SQLite checkpointer, so the thread_id carries memory across turns. One four-turn run proved memory, RAG, tool use and the write gate."
- **Why the gate is in code (Day 72):** "Because the model is non-deterministic - with the same prompt, one run asked for confirmation in text and the next called the publish tool directly. The prompt is a suggestion; the approval gate in my tools node is the control, and it caught every real attempt."
- **Checkpoint before the call (Day 72):** "LangGraph checkpoints the input before the node runs, so a run that crashed on a network error still left the user message in the thread - same as a DB write that commits before a downstream API call fails. So retries on an agent thread need to be idempotent."

## 12. AI system design - RAG at scale (Day 73)

- **KNN vs ANN (Day 73):** "KNN is an exact full scan - fine under about 100K vectors or for eval ground truth. At 40 million chunks I'd use ANN, an HNSW index, which trades about one percent recall for millisecond lookups, and then I rerank the top 50 to win the precision back."
- **Two paths (Day 73):** "RAG at scale is two paths, like CQRS: an offline write path where change events go through Kafka to workers that parse, chunk, embed and index, and an online read path that embeds the question, does ANN search with a permission filter, reranks, and has Claude answer with citations."

## 13. Latency - TTFT (Day 75)

- **TTFT (Day 75):** "I measure TTFT by streaming and timestamping the first chunk, and track p95, not the average. TTFT grows with input - prompt size and queueing - so I cut it with prompt caching, smaller prompts and parallel retrieval. Total time grows with output, so I cap max_tokens and stream."

## 14. Tracing (Day 76)

- **Tracing (Day 76):** "I trace each step of a RAG request. In mine, retrieval was 0.1 seconds and the LLM call was 1.45 of 1.59 seconds - about 91% - so I optimise the LLM call with a smaller prompt, prompt caching and streaming, not the vector search."

## 15. Eval gate in CI (Day 77)

- **Eval gate in CI (Day 77):** "My eval gate runs in GitHub Actions on every push to main: it rebuilds the vector index from the repo, runs my golden questions three times each through an LLM judge, and exits 1 below 0.75 faithfulness, so the build goes red."
- **Stability (Day 77):** "LLM output isn't repeatable, so the gate gets stability from sample size and repetitions, and the judge returns the unsupported claim with every NO so a red build is debuggable. It sits before docker build, so a regression never becomes a deployable image."

## 16. Postgres checkpointer (Day 78)

- **Agent memory in production (Day 78):** "My LangGraph agent keeps its conversation state in a Postgres checkpointer, not SQLite, so any replica can resume any thread and conversations survive pod restarts. SQLite is a file inside one process, so it's for local dev only."
- **What a checkpoint is (Day 78):** "The checkpointer saves a snapshot of the state after every graph step, keyed by thread_id, like a commit log. If a pod dies mid-turn, another pod picks the thread up from the last step."

## 17. Tools via MCP (Day 79)

- **Tools via MCP (Day 79):** "My LangGraph agent gets its tools from an MCP server at startup - tools/list gives the names and schemas, and the tools node calls tools/call by name. The agent ships no tool code, so the same server can serve any agent."
- **Where the approval gate lives (Day 79):** "The human-in-the-loop gate stays in the agent, before the call leaves - irreversible writes like publish_campaign need approval, reads run free."

## 18. HITL over HTTP (Day 80)

- **Approval over HTTP (Day 80):** "In production approval can't be a blocking input(). My tools node calls interrupt(), which checkpoints the state to Postgres and returns 'waiting for approval'. Later a separate request resumes the same thread_id with Command(resume=True) - from any pod."
- **Approval endpoints (Day 81):** "Two endpoints: /chat runs until interrupt() and returns 'waiting for approval'; /approve resumes the same thread_id with Command(resume=true or false)."
- **Paused thread guard (Day 81):** "/chat first reads the checkpoint with aget_state - if the thread is paused it returns 409, because a new message after an unanswered tool call corrupts the thread."
- **Stateless model (Day 81):** "The model remembers nothing - every call resends the whole thread; the checkpointer is where history lives, which is why cost grows per turn."
- **Resume gotcha (Day 80):** "On resume LangGraph re-runs the paused node from its first line, so nothing with a side effect may sit above interrupt() - otherwise it runs twice."

## 19. Cosine similarity (Day 82)
- **Cosine similarity (Day 82):** "Cosine compares direction, not length - the dot product divided by both lengths - so a one-line question and a long paragraph about the same topic score close to 1; that's the score a vector store ranks chunks by."

## 20. argsort -> top-k (Day 83)
- **Top-k (Day 83):** "argsort returns positions, not scores - flip it and slice k, and those positions map back to chunk IDs; scores @ query plus argsort is exact KNN, and a vector DB does the same with an HNSW index."

## 21. MSSP copilot - agent design end to end (Day 83, his real Autodesk build)
- **ReAct in one line:** "The agent reasons, calls a Contentful tool through MCP, reads the result, and repeats - and when the request is ambiguous, like 'update the AutoCAD hero banner', it lists the matching pages and asks the user to pick instead of guessing."
- **HITL:** "The agent never publishes - it drafts, and a human clicks 'publish for review', so nothing reaches the live site unapproved."
- **Evals + observability:** "LangSmith traces every step with an LLM judge, Splunk has the service logs, and admin feedback after every submit is mandatory, so success rate is measured on real requests."
- **Deploy:** "It runs on AWS EKS - Jenkins for CI, Argo for CD - with DynamoDB for request tracking and S3 for uploads."
- **Why 100 steps:** "A Contentful page is a tree of linked entries, so cloning one means walking the references - the agent creates the linked entries first, then wires the links, like inserting child rows before the foreign key points to them; that walk takes many tool calls, so the loop is capped at 100 steps as a safety net."
- **HITL + A/B (Day 84):** "The agent only drafts; the marketer runs an A/B experiment on the draft and publishes only when the numbers hold up - so a human approves with real data, not a guess."

## 22. L2 normalize (Day 84)
- **Normalize:** "A norm is a vector's length; dividing by it gives a unit vector with the same direction, so once embeddings are normalized at write time, cosine similarity is just a dot product - which is why vector databases store unit vectors."

## 23. Min-max normalize (Day 85)
- **Min-max:** "Min-max scales every score to 0 to 1 with (x minus min) over (max minus min), which is how hybrid search blends BM25 scores with cosine scores that live on different scales."

## 24. BM25 vs vectors - hybrid search (Day 85)
- **When BM25:** "I use BM25 when exact words matter - IDs, error codes, product names, acronyms - because embeddings blur those; in production I run BM25 and vector search together and blend them, since each catches what the other misses."
- **Combining scores:** "Two ways: min-max both score lists to 0-1 and take a weighted blend, or Reciprocal Rank Fusion, which ignores the scores and fuses only the ranks, so the scale problem disappears."
- **My example:** "Revit error codes and Contentful entry IDs are exact-match cases, so BM25 finds them; 'make a wall taller' vs 'adjust wall height' is a meaning match, so vectors find that."

