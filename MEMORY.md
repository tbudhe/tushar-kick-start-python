**Purpose & context**

Tushar is a Staff Engineer with ~16 years of backend engineering experience (payment infrastructure, fraud detection, Scan & Go at Walmart) who is now working at Autodesk as an AI Engineer. His primary goal is to reach a Staff/Principal AI Engineer role at Walmart by July 2027. Claude serves as structured tutor and accountability partner for an 18-week self-study AI/ML curriculum, approximately 1.5 hours/day on weekdays.

**Career target ("Walmart 2027"):** Return to Walmart at Staff/Principal AI Engineer level. Autodesk context (particularly Revit, building design software) is used throughout as the applied domain for exercises and examples.

**18-week plan structure:**
- Phase 1 — AI/ML Foundation (Weeks 0–4): ML basics, LLMs, embeddings, RAG, ChromaDB, prompt engineering
- Phase 2 — LLM Engineering (Weeks 5–10): Claude/OpenAI APIs, LangChain/LlamaIndex, FastAPI, production patterns
- Phase 3 — Agentic AI (Weeks 11–18): LangGraph, LangSmith, CrewAI, AutoGen, MCP (Weeks 14–15)
- Phase 4 — Portfolio & Job Readiness (ongoing from Week 12)

**Four GitHub portfolio projects:**
1. Streaming CLI chatbot (Anthropic API, multi-turn memory) — SHIPPED (chatbots/revit-chatbot/)
2. RAG API over Autodesk documentation — v1 SHIPPED; real corpus + precision harness + serving config done (Day 41); Render deploy in progress
3. LangGraph Autodesk agent
4. Production AI backend with observability and evals

**Key people/context:** Autodesk Revit is the recurring domain; Walmart Scan & Go fraud detection system is the primary analogy anchor from his engineering past.

---

**Current state**

Tushar has completed Day 0 through Day 26 of the curriculum — Phase 1 FULLY COMPLETE; Phase 2 in progress since Day 22 (running roughly 2x the original day-per-topic pace; treat "18-week" boundaries as loose and track by topic completion instead):

- Day 0: ML basics (supervised/unsupervised, neural net forward pass)
- Day 1: Tokenization, embeddings, self-attention (Q/K/V), next-token prediction
- Day 2: Embeddings & cosine similarity
- Day 3: RAG pipeline end-to-end
- Day 4: Prompt engineering (system vs. user prompt, few-shot)
- Day 5: ChromaDB (persistence, distance vs. similarity)
- Day 6: Chunking & overlap
- Day 7: Metadata filtering (`where` clause, pre-filter before vector search)
- Day 8: Loss, gradient descent, overfitting (Week 0 gap session — closed)
- Day 9: Weight/bias, underdetermined systems
- Day 10: Transformers (multi-head attention, layer stacking, positional encoding)
- Day 11: Pretraining → SFT → RLHF pipeline
- Day 12: Chain-of-thought & function calling (tool_use_id mechanics)
- Day 13: Hallucinations (softmax-always-answers, RAG grounding vs. refusal prompting)
- Day 14: Model comparison (Fable 5 / Opus 4.8 / Sonnet 5 / Sonnet 4.6 / Haiku 4.5 spec sheet)
- Day 15: Fine-tuning vs. RAG vs. prompting (knowledge gap vs. behavior gap test)
- Day 16: Inference in production (prefill vs. decode, TTFT vs. tokens/sec, why output costs ~5x input)
- Day 17: Phase 1 capstone + Project 2 v1 SHIPPED — RAG API (FastAPI + ChromaDB + Claude), deterministic evals 5/5
- Day 18: RAGAS faithfulness evals wired into Project 2 (judge=Claude via LangchainLLMWrapper); found refusal-scoring distortion (correct "I don't know" scores 0.0)
- Day 19: Double-retrieval refactor — answer_question returns (answer, sources, chunks), all 3 callers updated; category-filtered eval surfaced a likely miscategorized floor-plan chunk
- Day 20: Floor-plan finding closed via three-layer refusal debugging (filter → threshold → LLM); two hypotheses falsified with printed evidence; correct LLM refusal exposed a coverage gap — fixed with data (doc6), not code; evals 5/5
- Day 21: Retrieval audit loop in debug_floor.py (top-k distances + coverage-risk flag); RAGAS triad completed (answer_relevancy + context_precision, with embeddings model and reference ground truths); sabotage test proved refusal_rate catches what judge metrics miss (broke retrieval → judge metrics stayed perfect, refusal_rate 0.5); layer-2 refusal proven with distances 1.636/1.653 > 1.2
- Day 22: PHASE 2 START — streaming (SSE event lifecycle, stop_reason in message_delta) + async (asyncio.gather = Promise.all); sync/async client-mixing bug caught live; display-vs-API truncation settled with printed evidence (async_batch_questions.py)
- Day 23: Multi-turn state + system prompts — messages list = conversation store (stateless API), sliding-window trim in pairs; odd/even trim bug found + fixed in multi_turn_chat.py; the "400 at turn 11" claim later FALSIFIED by experiment (API accepts assistant-first; role-check downgraded to hygiene)
- Day 25: Typed pipeline responses — answer_question returns one RagResponse (answer + nested list[Source] with id/text/distance + category) instead of a 3-tuple; both branches return the same contract; all 3 callers (app.py, evals.py, ragas_evals.py) read fields by name. Exercise proved the payoff: adding a field broke zero callers, where Day 19's tuple change broke all three. Also closed both overdue weekend items — debug_floor.py audit loop restored, retrieval verified healthy, Day 21 indentation bug confirmed gone
- Day 24: Structured outputs + Pydantic — boundary validation (model_validate_json), prefill "{" + re-attach gotcha, Field constraints (planted 1.7 → less_than_equal), Optional vs = None (null vs absence), nested models with tree error paths (sources.1.score); exercises: structured_output.py, nested_practice.py
- Day 26: Tool use / function calling in production — while-True loop until stop_reason != "tool_use", tool schemas as OpenAPI specs (description = prompt engineering), dispatch dict + tool_use_id correlation, tool results as role="user", RAG=push vs tools=pull, agents = loop + catalog; exercise tool_loop.py (chatbots/stocks_chatbot/) VERIFIED with printed output (tool_use → tool_use → end_turn, sequential dependency chain); Day-25 review fixes verified (evals 5/5, debug_floor healthy); COLD quiz Optional/= None PASSED after two prior failures
- Day 27: Tool errors + input validation in the loop — a tool that RAISES and a tool called with BAD ARGUMENTS both end as a tool_result with is_error: True (a FIELD, not an exception; identical shape to a success). try wraps the SINGLE call not the loop; except ValidationError before except Exception; the error string is prompt engineering and never a raw traceback (internals = untrusted OUTPUT); block.input is a request body validated with Pydantic at the boundary. The protocol rule anchoring all of it: every tool_use block must be answered, so there is no "skip it" branch. HEADLINE FINDING — the sentinel-string bug caught live and A/B'd: NAMES.get(ticker, "unknown ticker") cannot fail, so failures shipped with is_error=False and the model guessed tickers across 3+ paid iterations; switching to raise + an actionable message ("known: ['AAPL','MSFT']") produced ONE call and a clean end_turn. Day 25's own rule violated three weeks after writing it down. Also flagged: the unbounded while True over a paid API is a production incident (Day 28 hook)

**Active open items:**
- **Phase 1 recap owed:** explain embeddings → RAG → prompting → evals out loud, plain English (overdue since the weekend of 2026-08-08 — 6 days as of Day 27, and it is the direct intervention for the recall problem below).
- **Project 2 v2 remaining:** real Autodesk doc chunks, model cost decision (opus → sonnet/haiku), ragas upgrade to drop the vertexai stub, wire typed RevitAnswer into the eval pipeline (Day 25 warm-up).
- **tool_loop.py final-answer check:** the Google run printed the final assistant text; the AAPL run still never did. Confirm 189.50 appears in the FINAL text, not just in a tool_result.
- **tool_loop.py line 22:** get_company_name's description is STILL inverted (says it returns a ticker; it takes a ticker and returns a name). Fifth direction inversion.
- **Day 27 sabotage step not done:** force block.input = {"ticker": ["AAPL"]} to prove the ValidationError branch fires instead of a TypeError crash. The exception path is verified; the validation path is not.
- **tool_loop.py StockPriceInput:** one Pydantic model validating input for BOTH tools. Works only because both take `ticker` — needs per-tool models keyed by block.name before a tool takes different arguments.
- **Revision protocol (agreed 2026-08-10):** every quiz = 3 questions on the last day + 1 COLD question from a random earlier day (rotate Days 0–26, prioritise weak-spots). Retention is the identified risk, not pace. Log the rotation pick in the day's notes. Picks so far: Day 24 (2026-08-11, PASSED), Day 20 (2026-08-14, FAILED — named RAGAS metrics instead of the three refusal mechanisms; re-ask ~2026-08-21). Optional/= None needs one more cold check ~2026-08-18.
- **Weak spot — ADJACENT VOCABULARY (new, Day 27):** every wrong quiz answer used real terms from the correct neighbourhood (TOOL_FUNCTIONS for "why a loop", stop_reason for "how does a result go back", RAGAS metrics for "what causes a refusal"). Drill before answering: name the MOMENT IN TIME the question is about.
- **Weak spot — direction inversions:** five occurrences now (name vs ticker, in vs out, push vs pull, line 22 twice). Rule: say the signature or flow out loud, then transcribe.
- **Pattern to coach against:** recall lags application badly. He rebuilds concepts correctly at the keyboard and debugs with real rigour, but cannot retrieve them cold. Quizzes are the weak surface, not the exercises.
- **Milestones (set 2026-08-10):** Sep 2026 Phase 2 done; Nov 2026 Phase 3 done; Dec 2026 projects 3+4 shipped; Feb 2027 job search opens; Jul 2027 Walmart target with ~5 months buffer. Tushar asked "am I behind?" — he is not: Phase 1 took 21 sessions against 25 budgeted, and 2 of 4 projects are shipped. Reassure with numbers when this recurs, and redirect the worry to retention and consistency.
- **Doc protocol (agreed 2026-08-10):** ONE SESSION = ONE DAY NUMBER, sequential. Never reopen a day as partial/complete/check-in — that is what made Days 24–25 feel stalled (7 headings for 2 "days"). LEARNING_NOTES headings are `## Day N — Topic Name`, no dates or qualifiers. Update all three docs + commit at the end of every session.
- **git push** of Days 22–25 work — commits made locally (through 2ff02c4), Tushar pushes; the sandbox has no GitHub credentials.

**Resolved since last update:**
- **structured_output.py lines 33–34 deleted (2026-08-14):** the commented-out no_topics experiment is gone. Carried item closed.
- **Day 25 review fixes VERIFIED (2026-08-11):** evals.py 5/5 (refused=True, sources=[] on France), debug_floor.py healthy (real queries rank #1 under 0.7, France 1.896/1.973 drop + coverage flag). evals.py TEST_CASES order item closed with it.
- **Floor-plan category finding** (Day 20): not a bug — correct LLM refusal revealing a coverage gap; doc6 added, evals 5/5 green.
- **RAGAS triad complete** (Day 21): answer_relevancy + context_precision wired and sabotage-tested; judge non-determinism observed (relevancy 0.75–0.92 same code) — read as trends, never absolutes.
- **evals.py green run** after the 3-tuple refactor (Day 20).
- **Project 1 VERIFIED AND SHIPPED** — streaming CLI chatbot in chatbots/revit-chatbot/ (memory, streaming, TTFT). The long-standing "content outpacing builds" risk is closed: 2 of 4 portfolio projects shipped.
- Refusal-exclusion in RAGAS evals (Day 18 exercise, done correctly: skip refusals, refusal_rate separate metric, all-refusals guard).
- Double-retrieval bug in ragas_evals.py (Day 19 refactor).

**Recall/articulation quality:** Markedly improved since Day 7. Tushar is now producing full, precise restated sentences unprompted (e.g., Day 16 Q2 self-corrected "prompts drive it" → "prompt size drives it" in the same pass). The "precision gap" pattern flagged below is closing — keep watching, don't assume fully resolved yet.

**Next content block:** Day 27 — quiz on Day 26 + cold pick, then multi-tool + error handling in the tool loop: tool_result with is_error when a tool raises, letting the model recover, validating tool input (schema is a request, not a guarantee). Bridges toward Phase 3 agents. The current mode (build → eval surfaces a finding → fix → learn) is working well and should continue.

---

**On the horizon**

- **Immediate next step:** GPU fundamentals micro-topic (inference at scale, VRAM, batching, cost) — now well-motivated by Day 16 and a natural bridge before Phase 2. Also relevant: Autodesk-specific GPU contention between Fusion rendering and AI inference workloads.
- **Weeks 5–6 (Phase 2 start):** Claude/OpenAI API engineering; Anthropic Academy "Building with the Claude API" applicable here.
- **Weeks 9–10:** FastAPI and production patterns — secondary GPU fundamentals touchpoint.
- **Weeks 11+:** Anthropic Academy "Intro to MCP + Agent Skills" applicable.
- **Post-plan exploration:** Hybrid Ollama architecture — Tushar's own idea: local Ollama model for cheap/fast tasks (routing, classification, summarization) + Claude/OpenAI API for complex reasoning. Deferred deliberately to keep current plan clean. GPU/VRAM relevance resurfaces here.
- **Anthropic Academy:** Claude 101 (recommended immediately, ~1 hour), Building with the Claude API (Weeks 5–6), Intro to MCP (Week 11+).

---

**Key learnings & principles**

- **Tushar self-reports forgetting easily** — this is why the quiz-first protocol exists and why one-day-at-a-time pacing is enforced. Compressing the plan increases forgetting.
- **Precision gap pattern:** Tushar's conceptual instincts are generally correct, but verbal articulation was historically imprecise — directionally right but losing the specific outcome or mechanism. Improving markedly as of Day 16 (self-corrections happening unprompted); Claude should keep pushing for full clean sentences but can ease off the correction frequency if the trend holds.
- **Skipping articulation sentences:** Historically, Tushar had a recurring pattern of skipping restatement exercises after corrections. Not observed recently (Day 7 Q3 was completed cleanly) — Claude should still hold the boundary if the pattern recurs.
- **Current error pattern — Python indentation/block scope (Day 21, 3 incidents in one session):** dedented blocks running once on leaked loop variables (output looked right by accident), for...else trap, per-chunk vs per-question placement. Watch every new block's level; anchor = "indentation is how many times this line runs; you are the closing brace."
- **Evidence-over-guess is landing:** Day 20 falsified two hypotheses; Day 21 Tushar guessed layer 3 for the sabotage refusal and the printed distance (1.636 > 1.2) proved layer 2. Keep demanding printed numbers before verdicts.
- **Analogy anchors that work:** Kafka pipelines, SQL queries (ORDER BY / WHERE), distributed systems, cache-aside pattern (Redis vs database), Express middleware vs HTTP request body, TCP sliding window for chunk overlap, PostGIS for embeddings, event loop with dynamic dispatch (agent tool loop), Redux store (LangGraph state, not yet covered). Walmart fraud detection system is the strongest recurring anchor.
- **ChromaDB threshold principle (repeatedly reinforced):** The vector database always returns n results — it does not filter by relevance. Threshold filtering is the application's responsibility, not the database's. This concept is now solid across Days 5–7; treat as internalized rather than needing repeated correction.
- **Metadata filtering mechanics:** The `where` filter runs before vector search — documents that fail the filter are excluded entirely and never reach similarity ranking. Closest allowed result is always returned regardless of actual relevance.
- **Pacing vs. building gap:** CLOSED — Projects 1 and 2 both shipped; every Phase 2 day since has ended with working committed code.
- **Happy-path-as-proof pattern (Day 24):** offered a topics-present run as evidence for the topics-absent case — rule: to test absence, feed absence. Watch in every exercise.
- **Dead-code residue pattern (Day 24, caught 3x; NOT observed Day 25):** stale/commented lines left in file after fixes — rule: when a fix replaces a line, delete the old line in the same edit. Broken as of Day 25; keep watching.
- **Verification-of-own-work gap (Day 25, 3 incidents):** declared P1 fixed while the file still read category=None; predicted "all tests pass" for a refactor that would have crashed; offered a green evals.py as proof for a debug_floor.py question. His evidence habit is strong when DEBUGGING and switches off when CONFIRMING his own fixes. Coaching line that landed: "verify your fixes with the same skepticism you apply to your bugs."
- **Pushback is developing (Day 25):** Tushar challenged a claim about which file/lines were being referenced and was right to check. Encourage this — it is the same evidence-over-assertion habit, now applied to the teacher.
- **Overwhelm signal (Day 25):** when several findings stack up he says "I am not getting what you are trying to say — go step by step." Response that worked: Where you are / Goal right now / ONE action / explicitly parked items. Park secondary findings out loud rather than dropping them silently.

---

**Approach & patterns**

- **Session protocol (strict, no exceptions):** Quiz on prior day's material → verify any open items → advance to new content. New teaching is withheld until quiz criteria are met.
- **Teaching sequence:** Plain-English explanation with backend/infrastructure analogy → hands-on coding exercise → closing recall questions for next session cold open.
- **Analogy-first for abstractions:** Every abstract ML concept is grounded in Tushar's backend experience before code is shown.
- **Accountability on open items:** Claude tracks deliverables explicitly across sessions (Project 1, ChromaDB hygiene) and does not let them drop.
- **Note format preference:** Plain text shown directly in chat — one-sentence day summary followed by numbered Q&A pairs with Tushar's own answers.
- **Plan discipline:** Tushar prefers keeping the current 18-week plan clean rather than adding scope mid-execution (demonstrated when deferring Ollama and GPU topics).

---

**Tools & resources**

- **Libraries/tools in use:** `tiktoken`, `sentence-transformers` (`all-MiniLM-L6-v2`), ChromaDB (persistent, `./revit_db`), Anthropic Python SDK, `python-dotenv`
- **Repo structure:** `week-0/`, `week-1/`, `week-2/day-7/metadata_filter.py`, `project-1/`
- **Environment:** `.env` file with `ANTHROPIC_API_KEY`
- **Planned tools (later phases):** LangChain (`RecursiveCharacterTextSplitter` already referenced), LlamaIndex, FastAPI, LangGraph, LangSmith, CrewAI, AutoGen, MCP, Ollama (post-plan)
- **Reference resources:** Anthropic Academy (Claude 101 recommended now); 3Blue1Brown neural network video and StatQuest used in early sessions
---

**Session addendum — 2026-08-17 (Day 28)**

- Day 28: Max-iteration guards — agent = tool loop + budget + catalog + goal. agent_loop.py created (run_agent), sabotage-verified both ways: MAX_ITERATIONS=1 forced give_up()'s forced landing (final call with tools disabled → useful text with $189.50); restored to 10 → clean normal exit. Both tools ran in ONE iteration (independent args → parallel calls, Day 26 rule observed live). Ceiling = backstop, error-message quality = fix.
- PLAN CHANGE: after Phase 2 completes, ONE FULL WEEK of Phase 1+2 revision before Phase 3 (Tushar's request, targets the recall gap). Milestones updated in STATUS.md.
- Quiz: Day 20 re-ask — three refusal layers PASSED in order (big improvement from the 08-14 cold fail); first-print (raw query COUNT) still missed. Day 27 Q3 sentinel mechanics FAILED (can fix, can't explain); Q2 sibling-tools not retrieved.
- New pattern named: answers check questions with pasted RUNS instead of SENTENCES (3x this session). A run is evidence, not an explanation.
- Open: Day 27 ValidationError sabotage = Day 29 take-home; line-22 description inversion now in BOTH tool_loop.py and agent_loop.py; per-tool Pydantic models; Optional/= None cold check due 2026-08-18 (Day 29's cold pick). CLOSED: AAPL final text contains 189.50.
- Next: Day 29 — multi-step planning (dependency chains the agent discovers itself, how it decides it's done); last bridge before LangChain/LangGraph.

**Session addendum — 2026-08-18 (Day 29)**

- Day 29: Multi-step planning / dependency chains — STARTED, NOT COMPLETED (session ended early on frustration; Day 30 = "(cont.)"). Core lesson landed: a dependency chain exists only when the model cannot produce tool B's argument without tool A's output; world knowledge is a bypass (model filled AAPL from pretraining, so both calls batched in one turn); chain of N tools = N sequential iterations. Direction lesson: get_company_name (ticker→name) cannot serve name→ticker — two directions, two tools.
- Day 27 ValidationError sabotage take-home: VERIFIED AND CLOSED (forced list-for-string → ValidationError branch, field-level message, loop survived). Pydantic-vs-TypeError tell = specificity (schema/field names vs Python internals).
- Quiz: Q4 cold Optional/= None PASSED clean — weak spot CLOSED (third attempt, first unassisted). Q1 sentinel-spiral PARTIAL, Q2 parallel-calls PARTIAL (code half only), Q3 why-give_up-disables-tools FAILED — re-ask ~2026-08-21 with sentinel mechanics, sibling-tools, Day 20 first-print.
- Exercise incomplete: get_ticker_symbol never registered (data added to wrong dict; no function/TOOLS/dispatch entries) — "a tool needs THREE registrations" lesson. Model guessed the fictional company as a ticker, Day 27 error message handled it gracefully. Day 30 finishes the chain exercise; the shared-StockPriceInput landmine (carried item 4) is left in deliberately and will fire on iteration 0.
- File findings: agent_loop.py line-22 inversion FIXED (verified); tool_loop.py still owed. Self-added get_company_minimum_stock_price is broken 3 ways (str>int compare → TypeError; returns name not price; description promises absent param) — agreed action: DELETE it.
- **NEW COACHING RULE (2026-08-18):** state the exercise GOAL first (what the final printout looks like), then a NUMBERED step list, ONE step at a time with confirmation between steps. The destination-in-prose style caused the frustration that ended the session. Also: sentences-vs-runs recurred twice — keep demanding the sentence before accepting the run.

**Session addendum — 2026-08-20 (Day 30)**

- Day 30: Multi-step planning FINISHED — the chain RAN, goal printout matched exactly (iteration 0 get_ticker_symbol→YNXT, iteration 1 get_stock_price→42.0, iteration 2 "$42.00"); MAX_ITERATIONS ≥ N+1 verified live. Landmine fired as planted: one shared StockPriceInput rejected the lookup tool's valid input; fixed with INPUT_MODELS per-tool validator dispatch (the FOURTH registry, keyed by block.name — carried item since Day 27 CLOSED). Key lesson: the wrong validator's well-formed error message steered the model into calling the wrong tool — error text is prompt engineering even when the error is your bug. Bonus self-found bug: hardcoded AAPL allowlist in get_stock_price replaced with PRICES membership check + known-tickers error. get_company_minimum_stock_price deleted (all 3 registrations).
- NEW RULE (Tushar's request): quiz capped at MAX 5 questions/session (2 last-day + 1 cold + ≤2 follow-ups). STATUS.md shortened same day; full mental-model list archived into LEARNING_NOTES.md.
- Quiz: Q1 chain-vs-parallel PASSED; Q2 three-registrations FAILED (re-ask cold); Q3 Pydantic-vs-TypeError PARTIAL; cold Day 20 count-print missed a THIRD time ("layer = filter, print = count").
- Open: give_up-WHY, sentinel mechanics, sibling-tools re-asks all DUE next session; tool_loop.py line-22; Phase 1 out-loud recap; trim/prefill re-test.
- Next: Day 31 — LangChain intro (map hand-built loop onto framework abstractions) or Project 2 hardening; decide at session start.

**Session addendum — 2026-08-21 (Day 31)**

- Day 31: LangChain intro — `@tool` collapses all FOUR hand-built registries (TOOLS schema, function, TOOL_FUNCTIONS dispatch, INPUT_MODELS validator) into one decorator generated from the function signature; one source of truth means the Day 30 wrong-validator bug is structurally impossible. Spring analogy anchored it: hand-built loop = raw servlets, @tool = @RestController — nothing removed, everything automated (validation still runs, never written). Exercise `exercises/day31_langchain_tool.py` COMPLETED AND VERIFIED (goal-first format, no API call): printed generated registries, re-ran the Day 30 chain via `.invoke()` (YUNextGenAI→YNXT→42.0), fired the free validator on bad input — "company_name Field required", correct this time because the validator is generated from the tool's own signature.
- Direction-inversion weak spot fired LIVE: wrote get_stock_price description as "Look up the ticker symbol to get prices" (both tools opened with identical words); caught via the printed catalog and fixed. Rule reinforced: say the arrow out loud BEFORE writing the description.
- NEW RULES (Tushar): quiz cap = MAX 5 QUESTIONS PER DAY-TOPIC (not per session); LEARNING_NOTES.md day blocks = MAX 5 POINTS each.
- Quiz: Day 30 error-text-is-prompt-engineering LANDED after 3 nudges; four-registries still shaky (3 of 4, missed the function itself; "model only sees TOOLS because it only WRITES a JSON request" missed — both re-ask cold). Day 28 give_up()-WHY PASSED cleanly — CLOSED. Sentences-vs-code recurred (Step-5 prediction skipped).
- Session deliberately short (low-energy day): one concept + exercise, clean stop. Model for future heavy days.
- Next: Day 32 — LangChain cont. (bind tools to a model; what replaces `while stop_reason == "tool_use"`) or Project 2 hardening; decide at session start.

**Session addendum — 2026-08-24 (Day 32)**

- Day 32: LangChain cont. — `.bind_tools()` staples the TOOLS menu onto the model (config-time) and parses replies into `response.tool_calls`; `tool.invoke(tc)` fires validator+function+dispatch in one call and returns a ToolMessage with the id pre-threaded. THE LOOP SURVIVES: "loop again or done" (`if not response.tool_calls:`) is runtime orchestration and still hand-written — agent frameworks take it later. Exercise `exercises/day32_bind_tools.py` COMPLETED AND VERIFIED: round trace get_ticker→YNXT, get_price→42.0, empty tool_calls → "$42.00".
- AGENT-BROKEN CODE INCIDENT: Tushar had an outside AI agent modify the exercise mid-session; it deleted `return response`, the `for range(MAX_ITERATIONS)` wrapper, and `messages.append(response)`. Turned into a guided three-bug hunt he substantially solved (found the missing return himself; articulated that only the MODEL, on the NEXT invoke, can request the second tool). Pedagogically excellent — but watch for outside-agent use on exercises; the deal is he writes, agents don't.
- Menu-vs-trips confusion resolved: he conflated bind_tools tool COUNT with MAX_ITERATIONS. Anchor that landed: menu size (config) vs trips to the kitchen (runtime, sized by the question's dependency chain, N links → MAX_ITERATIONS ≥ N+1). Verify once cold.
- Quiz 4/4 — THREE weak spots CLOSED: four-registries + model-only-sees-TOOLS (clean, unprompted); Day 27 sentinel mechanics (cold, exact mechanism); Day 20 count drill (with the why, after 3 prior misses). NEW OPEN: fallthrough guard vs give_up() — bare `return response` after the guard exhausts hands back an AIMessage still full of tool_calls; give_up() re-calls with no tools → honest end_turn text. He answered half, in code — re-ask cold. Sentences-vs-code recurred twice.
- MORALE: ended the session saying "I am not able to grasp much / why can't I learn quickly." Countered with same-session evidence (4/4, three closures, self-diagnosed broken code). Pattern to watch: he undercounts his own wins — open future sessions by naming a concrete previous win before the quiz.
- Next: Day 33 — LangChain cont. (what finally replaces the hand loop: agent abstractions) or Project 2 hardening; decide at session start.

**Session addendum — 2026-08-25 (Day 33)**

- Day 33: Agent abstractions — `create_agent` (né `create_react_agent`; deprecation to the langchain.agents import fired live mid-exercise) is the Day 32 loop shipped as a library function. ReAct = Reason+Act (not React JS — he asked, good question). Raw model in, no bind_tools, no loop in the file; `agent.invoke()` runs the rounds and `result["messages"]` is the proof transcript. Exercise `exercises/day33_react_agent.py` COMPLETED AND VERIFIED (6-line transcript matched GOAL).
- Bug caught by TRACING before running: dict key "YUNextGenAI" vs question "Yieldnext"; his first fix attempt was `TICKERS[x] or None` — Java habit; landed that Python `dict[key]` throws KeyError before `or` evaluates, `.get()` is the null-returning form.
- Quiz 3/4: Q1 config-vs-runtime PASSED (1 nudge; excellent closing sentence: "binding is static, dispatch is dynamic — the lookup input doesn't exist before execution"). Q3 fallthrough-vs-give_up PASSED clean in SENTENCES — weak spot CLOSED. Q4 sibling-tools PASSED cold, both halves — weak spot CLOSED (open since Day 27). Q2 menu-vs-trips NOT clean (said 1 round, missed the N+1 final trip, then drifted to range() mechanics); topic cap hit, answer given — STAYS OPEN, re-ask cold next session.
- Session tone: steady; no morale dip this time. Morale opener (named the Day 32 self-found `return` win) used per protocol.
- Next: Day 34 — agent abstractions cont. (system prompt / state / streaming on create_agent) or Project 2 hardening; decide at session start.

**Session addendum — 2026-08-26 (Day 34)**

- Day 34: create_agent cont. — `system_prompt=` is KEYWORD-ONLY and is Day 32's `messages[0]` moved to config time (factory.py:1417 prepends the SystemMessage on every model call; it never appears in `result["messages"]`). State did NOT move: the agent is stateless between invokes. Exercise `exercises/day34_react_agent.py` COMPLETED AND VERIFIED — same agent object, part B (one message in) had amnesia, part C (`result["messages"] + follow_up`) answered correctly. His sentence: "conversation memory isn't something it has, it's something I pass in on every call."
- THE DAY'S REAL FIND (a coaching miss worth reusing): the proof marker I chose — "always begin your reply with [YNXT-BOT]" — was silently deprioritized by the model on the turn concluding a tool loop, producing a false "framework is broken" verdict that survived three tests. A BEHAVIORAL marker ("always reply in French") proved delivery instantly. Rule: probe config with behavior the model cannot half-comply with. I told him plainly the flawed instrument was mine, not his code.
- DEBUG SEQUENCE HE NOW OWNS: layer split (raw-model probe vs agent) → shrink to minimal failing case → read the installed library source in `.venv`. The source settled a dispute both our hypotheses got wrong. Separate habit installed: when a result does not move after an edit, verify the file on disk is the code that ran (his French edit lived only in chat for one round; I caught it by reading the file).
- Self-found bug: duplicated `model`/`agent` definitions in one file (Python takes the last assignment silently; Java's compiler would refuse). Second self-catch in two days — the tracing habit from Day 33 is holding.
- Quiz 4/4. Q4 menu-vs-trips PASSED COLD with the dependency-chain sentence — WEAK SPOT CLOSED (open since Day 32). Direction inversion fired twice: ReAct's Act half ("request a tool" = still the model) and the step-5 fill-in-the-blank slots swapped — stays the top open weak spot, drill it cold next session.
- Next: Day 35 — `checkpointer` + `thread_id` (framework session store, the Redis analogy writes itself) or streaming on create_agent, or Project 2 hardening; decide at session start.

**Session addendum — 2026-08-27 (Day 35, IN PROGRESS)**

- Day 35: `checkpointer` + `thread_id` — the framework's session store. `create_agent(..., checkpointer=InMemorySaver())` plus `config={"configurable": {"thread_id": ...}}`. The agent did NOT become stateful: a store remembers and he passes a KEY instead of a TRANSCRIPT. Spring mapping he accepted immediately: agent = stateless @RestController (unchanged), checkpointer = Spring Session + Redis, thread_id = JSESSIONID, graph loads before the run and appends after. `InMemorySaver` is debug-only per its own docstring — a dict in one process.
- Exercise `exercises/day35_react_agent.py`: Parts A (no checkpointer → amnesia), B (checkpointer + thread_id → recalled from ONE message), C (different thread_id → amnesia, key isolates) WRITTEN UNAIDED, ahead of the step gate, correct first run. Part D pending: `agent.get_state(cfg).values["messages"]` counts per thread + check for any stored SystemMessage (expected False — verifies Day 34's Q1 against the store rather than a printed transcript).
- UNPLANNED WIN: his own output reproduced Day 34's proof-marker finding WITH A CONTROL GROUP — `[YNXT-BOT]` present on every turn that did not conclude a tool loop (A, B-turn-2, C), dropped on the one that did (B-turn-1). One run of this file would have settled the entire Day 34 dispute. Second observation: B turn 2 answered "YNXT" without calling get_ticker — stored state skipped a tool call, i.e. memory is a latency/cost argument too.
- Quiz 4/4 (Day 34 topic + cold). Q1 system-prompt location (2 nudges; first said it DOES appear in result["messages"], then produced a better framing than the notes had: "it stopped being conversation data and became request-building configuration"). Q2 stateless B/C clean first try. Q3 proof markers (1 nudge) → generalised rule: A GOOD INSTRUMENT HAS EXACTLY ONE EXPLANATION FOR ITS FAILURE. Q4 direction-inversion drill PASSED COLD, no nudge, resisting the description's word-order bait by reading the signature.
- WEAK SPOT 1 (direction inversion) DOWNGRADED PRIORITY → WATCH: clean cold pass, but he inverted `thread_id` in the check question ("passed to the model") and needed one nudge. One more clean cold pass closes it. Answer depth notable: the thread_id-collision answer was a full cross-tenant-leak + race analysis, unprompted.
- ENV: the repo `.venv` python symlink does not resolve from Claude's mounted shell — Claude cannot execute his code. Reads `.venv` source, Tushar runs everything.
- Next: finish Day 35 Part D (~15 min), then Day 36 — streaming on create_agent or Project 2 hardening; decide at session start.

**Session addendum — 2026-08-31 (Day 36)**

- Day 36: streaming on `create_agent`. `.stream()` is request-time, `create_agent()` is build-time — he first wrote `create_agent(...).stream()` chained, corrected via the Day 34 config-vs-state distinction. Three modes measured in one file: `updates` (5 yields, node-keyed delta), `values` (6 yields, whole growing list, no node key), `messages` ((token, metadata) tuple, sub-message). Ship verdict: `stream_mode=["updates","messages"]`; `values` is a debugger.
- Exercise `exercises/day36_streaming_agent.py` COMPLETE — Parts A, B, C all green.
- Quiz 3/3 (the new 3-question cap, honored). Q1 thread_id four-blank frame — all four correct, no nudge. Q2 shared thread_id in prod — answered "cross-user data leakage in both directions", the leak framing unprompted. Q3 cold Day 27 orphaned tool_use — he did not just answer, he RAN A FOUR-CASE CONTROL SET including the inverted error (tool_result with a bogus id → "unexpected tool_use_id"). CARRIED-FORWARD ITEM 5 CLOSED (that question was previously answered by Claude, not him).
- FRICTION THIS SESSION, CLAUDE'S FAULT, TWICE: (a) traced the example with `get_ticker` returning a price, contradicting his own Day 30 two-tool chain — he caught it and said he was confused; redrawn with his real chain fixed it. (b) Handed him a code FRAGMENT referencing `msg`/`node` when his file had `m`/`label` — he pushed back ("I don't see msg... be specific and correct") and was right. RULE: when he is mid-exercise, paste COMPLETE blocks with every variable's origin named, never fragments.
- `getattr` vs `.get()` swap: he wrote `getattr(TICKERS, "tool_calls", None)` on a dict. Attribute access vs key access. Failure mode named as the teaching point — both tools returned None for every input with NO exception (Day 30's silent-wrong-beats-KeyError, live). Later he used `getattr(msg, "tool_calls", None)` correctly — both cases now sit in one file.
- Next: Day 37 — async agent (`ainvoke`/`astream`, concurrent tools, where async does NOT help). Short day, Node.js background carries it. Optional 60-second opener: the deferred `input_json_delta` check from Day 36 Part C.

**Session addendum — 2026-09-01 (Day 37)**

- Day 37: async agent. Three cases MEASURED, not argued. (A) two INDEPENDENT `get_price` calls in one round → both START t+1.57, both END t+3.57: 4s of sleep in 2.0s of wall clock. (B) DEPENDENT chain name→ticker→price → `get_ticker` 0.77-2.77, `get_price` 3.48-5.48, zero overlap; `gather` can only start calls that EXIST, and `get_price(ticker=?)` doesn't exist until `get_ticker` returns. **Async overlaps WAITING, never CAUSALITY.** (C) two SEPARATE agent runs: 13.8s serial vs 6.9s via `asyncio.gather` — exactly 2x, and the only reason to go async at all (FastAPI + `agent.ainvoke` = N coroutines on one loop, not N blocked threads).
- Read from his own `.venv`, not the docs: `ToolNode._func` (sync, `.invoke`/`.stream`) uses `executor.map` — a THREADPOOL; `_afunc` (async) uses `await asyncio.gather` — one thread. Both parallelize tool calls; async's win is not burning an OS thread per blocking wait. Also: `langchain/tools/tool_node.py` is a 3-line re-export of `langgraph.prebuilt.tool_node` → LangChain is the model/tool layer, LangGraph is the runtime that owns the loop.
- UNPROMPTED HYPOTHESIS TEST (his, third session running where an explanation became an experiment): he noticed `part_a` and `part_b` were byte-identical except one string, predicted that pasting B's question into A would yield B's timing, ran it, confirmed. Generalised: **concurrency is a property of the REQUEST shape, not of the code.** The lever he controls is tool design — a batch `get_prices(tickers: list[str])` collapses 10 round trips to 1.
- Closed Day 36's deferred question with data: the "silent gaps" were discarded `input_json_delta` chunks carrying `partial_json` (streamed tool ARGUMENTS). Unfiltered, gaps collapsed to ~0.6s except two genuine ~5s API stalls. The filtered instrument was reporting the filter. Companion finding: wall clock swung 4.4s → 8.6s across IDENTICAL Part A runs while the tool interval stayed 2.00s every time — model latency is the noise.
- Quiz 3 asked. Q1 (updates vs values count) and Q2 (ship decision) got definitions/descriptions but not the answer — completed by Claude per the rule, no follow-ups. Q3 cold menu-vs-trips **REGRESSED**: correct transcript trace, wrong cause ("number of tools (2)"). Corrected in place; Day 37 Part B then measured the correction. Weak spot REOPENED — re-ask cold in 2-3 sessions with 3 tools and 2 dependent steps so count and depth can't be confused.
- PROCESS NOTE, CLAUDE'S GAP: he stopped twice with "why are we doing this / what are we going to prove?" — both times the instrument (the `stamp()`, the fake `asyncio.sleep`) arrived before its purpose. New rule: every non-obvious piece of scaffolding gets ONE sentence of purpose BEFORE the code — what claim it tests and what the two possible outcomes look like. Once explained, he engaged hard and generated the hypothesis test himself.
- Next: Day 38 — LlamaIndex vs LangChain (last untouched Phase 2 item): rebuild the existing retrieval in LlamaIndex over the same chunks + a 5-line "when I'd pick which" verdict.

**Session addendum — 2026-09-02 / 2026-09-04 (Day 38 + Day 38b)**

- Day 38 Part A (09-02): rebuilt the existing RAG in LlamaIndex over the IDENTICAL 6 chunks and the same MiniLM embedder -> same top chunk, same ordering (`MATCH: True`). The framework buys CODE, not better retrieval. Findings: `score = math.exp(-distance)` (chroma/base.py:472) so `THRESHOLD=1.2` becomes `score > 0.301` and constants do NOT port across frameworks; LlamaIndex embeds METADATA with the text by default (`MetadataMode.EMBED`), inflating doc4's distance 0.128 -> 0.365 non-uniformly until `excluded_embed_metadata_keys` fixed it (diagnosis confirmed by PREDICTING the exact number); `chat_content_qa_template` silently replaced his SYSTEM_PROMPT including the `refused=True` contract; `refine` = one LLM call per chunk, sequential.
- Day 38 SESSION ENDED EARLY on burnout — "I am burning out. Can't understand this LlamaIndex. I think I am lost." Cause was CLAUDE'S: two back-to-back `.venv` internals dives, both chasing a discrepancy Claude's own example introduced. New CONTENT DENSITY protocol: at most ONE library-internals dive per session; teach a framework's SHAPE before its footnotes. Two other rules came out of the same session: anchor analogies in Node/TypeScript or C#, NOT Java/Spring ("I am not from Java"); and PASTE his own code inline when referencing his files.
- Day 38b (09-04): short recovery session, protocols honored — shape first (`Document -> Node -> Index -> Retriever -> QueryEngine` in one screen, EF Core analogy), no `.venv` at all. Part B ran green: a 768-wide vector into the 384-wide collection -> `InvalidArgumentError` FROM CHROMA. The store owns the embedding contract; the framework has no opinion. Quiz 3/3 cold again (second session running), all three answered at mechanism level, nothing to complete.
- HIS UNPROMPTED ADDITIONS this session: (a) traced the failure forward — unpinned, `Settings.embed_model` defaults to OpenAI at 1536, so the unpinned script IS that error; (b) named the parity fix for the missing threshold himself — `SimilarityPostprocessor(similarity_cutoff=0.301)`, using the number the script already computes. Fifth session running where an explanation becomes his own experiment or extension.
- CARRIED FORWARD from this session: the QUIET twin of Part B (same 384 width, different vector space — `bge-small-en-v1.5` vs MiniLM — no error, silently wrong neighbours) is named but NOT tested. Also still open: `.vscode/launch.json` with PYTHONPATH (creation unconfirmed), the `time.sleep(2)` deletion in day36, the batch-tool extension from Day 37, and the Phase 1 recap out loud (owed since 2026-08-08).
- Next: Day 39 — Project 2 hardening I (real Autodesk chunks through ingest.py). EXTERNAL DEPENDENCY: a real Autodesk corpus must be staged before the session starts.

**Session addendum — 2026-09-04 (Day 39)**

- Day 39: Project 2 hardening I — the toy corpus finally replaced. EXTERNAL DEPENDENCY was unmet at session start (no real corpus existed; `ingest.py` still held 6 hardcoded one-liners), so Claude fetched 7 real Autodesk Revit help pages into `corpus/revit_help/` + `manifest.json` (1,734 words vs ~90). Caveat recorded: two pages came back partly paraphrased by the fetch — fine as corpus, not citable.
- He wrote `ingest_corpus.py` (repo root, so `from retriever import client` works with no `sys.path` bootstrap — the fix for Day 38's VS Code import breakage) and `audit_corpus.py`. 18 chunks into a NEW collection `revit_docs_v2`; `revit_docs_project_2` untouched so the comparison is data, not memory.
- TWO OF CLAUDE'S HYPOTHESES FALSIFIED BY HIS RUNS IN ONE SESSION: (1) "real prose will collapse the distance band and break THRESHOLD=1.2" — WRONG, hits 0.57-0.84 vs miss 1.48-1.62, the gate held; (2) "long chunks rank worse through dilution" — WRONG, the 2,623-char chunk ranked 5th of 8, above three shorter ones.
- THE ACTUAL FINDING (the best of the session): PRECISION failure with every guard silent. "How do I create a wall?" ranked a footnote about auditing project files FIRST (0.619) and a doors chunk SECOND (0.827); the answering chunk ranked 7th (1.106). Distance gate PASSES, `refused=True` never fires, RAGAS faithfulness would score high — the answer is faithfully grounded in the WRONG chunk. Model: vector search ranks ABOUTNESS, not ANSWERHOOD; a threshold measures COVERAGE and can never measure PRECISION.
- Quiz 3/3 for the FOURTH consecutive session, nothing needing completion. Q2 in particular ("the store accepts every write, and retrieval silently rots — distances still computed, still ranked, no longer meaning anything") was the quiet-failure case answered cold before it was ever taught.
- CARRIED FORWARD from Day 39: (a) retrieval precision eval with EXPECTED CHUNK IDS — the instrument he has never had; (b) hard-bounded chunker (split inside an oversized paragraph); (c) the title-prepend experiment left as his call in `ingest_corpus.py`; (d) `category` metadata is written but unused by the audit; (e) reranking as the real precision fix (Phase 3).
- Next: Day 40 — Project 2 hardening II (model cost decision measured not guessed, ragas upgrade, ONE paid ragas_evals.py run). EXTERNAL DEPENDENCY: the paid run must be budgeted.

**Session addendum — 2026-09-08 (Day 40)**

- PLAN CHANGE, Claude's recommendation and his go: Day 40's planned model-cost decision + paid ragas run had an unmet budget dependency, so it was swapped for the retrieval precision eval (Day 39's biggest carried-forward item) — $0, deterministic, no LLM. Day 41 takes the deferred work; PHASE 2 CLOSE moves to Day 42, still inside September.
- He wrote `precision_eval.py` at repo root: chunk inventory -> labelled `CASES` (question -> expected chunk ids, `[]` = nothing should answer it) -> rank loop at DEPTH=10 -> hit@2 / hit@10 / MRR -> hit@k sweep.
- THE HEADLINE, and it is a lesson about instruments, not about Chroma: his first label set labelled by SOURCE DOCUMENT (every chunk from each file), which INCLUDED `about_walls_2` — the auditing footnote that ranked 1st on Day 39 — and EXCLUDED `walls_overview_0`. Scored against those labels, Day 39's bug reads as hit@1 = TRUE, precision 100%. The label set IS the test. Honest rule adopted: "if a reader got ONLY this chunk, could they do the thing?"
- MEASURED: hit@10 = 1.000, hit@2 = 0.750 — retrieval is not broken, RANKING is. The wall answer sits at 1.082, UNDER `THRESHOLD = 1.2`; `N_RESULTS = 2` is what excludes it. THRESHOLD is a quality gate, N_RESULTS is an admission gate, and only the first had ever been measured. hit@k sweep: flat 0.750 for k=2..5, 1.000 at k=6 — widening is a cliff, not a dial, which is the measured case for reranking in Phase 3.
- Quiz 3/3 for the FIFTH consecutive session. Q2 specified the entire day's exercise cold, before it was taught: labelled expected chunk IDs, depth past N_RESULTS, record the RANK, `retrieve()` direct with no Claude in the loop.
- CLAUDE'S OWN MISS, recorded: the re-label was asked twice and failed twice (second paste unchanged plus a copy slip). Correct move was to hand over the finished CASES block after ONE worked example. Labelling judgment gets taught once with a worked table, then delivered.
- CARRIED FORWARD from Day 40: (a) grow CASES to 15-20 questions — at n=4 each question is 25 points; (b) decide `N_RESULTS` 2 -> 6 as a measured cost/precision trade; (c) reranking stays Phase 3, now with his own hit@k cliff as the argument; (d) Day 39's chunker hard-bound, title-prepend experiment, and unused `category` metadata all still open.
- Next: Day 41 — Project 2 hardening II. EXTERNAL DEPENDENCY: the paid ragas run must be budgeted BEFORE the session; it went unmet on Day 40 and cost the day's original plan.

**Session addendum - 2026-09-09 (Day 41)**

- DEPLOY, part 1. THE HEADLINE: production had been serving the 6-chunk TOY corpus the whole time - `retriever.py` hard-coded `revit_docs_project_2`, so Days 39-40's corpus and precision work in `revit_docs_v2` had never been on the request path. Blue/green worked as designed on Day 39; the POINTER FLIP was the step nobody wrote down. Fixed as `COLLECTION_NAME = os.environ.get("REVIT_COLLECTION", "revit_docs_v2")`.
- The vector DB is DERIVED data (`revit_db_07_25/` gitignored); the corpus is source (`corpus/revit_help/` tracked), so the deploy build step is `python ingest_corpus.py`, proven from empty (0.720/0.756 reproduced to 3 decimals). The first "passing" rebuild was caught as a test that never ran - the `mv` had not happened and identical distances looked like success.
- Serving deps measured by `sys.modules` after a live `retrieve()`, not guessed: 1.8GB dev venv, 7 packages actually imported. Chroma embeds with ONNX MiniLM at query time, so torch/transformers are dead weight; `onnxruntime` pinned deliberately because it IS the embedder.
- 3/3 quiz (sixth running); 4 predictions stated before running, 4 matched. `READINESS.md` written after his "when do I become a good AI engineer?" - 9-row scorecard, six held, estimate Jan-Feb 2027.
- Claude's miss: gave a Render Start Command in a table labelled "paste these exactly" and he ran `uvicorn --port $PORT` in his own shell where `$PORT` is unset. Deploy-target commands must be labelled with WHERE they run.

**Session addendum - 2026-09-10 (Day 42)**

- DEPLOY HARDENING, all local; the Render service was NOT created and 69fe01d is NOT pushed. Both carry to Day 43.
- `/health` added to `app.py`: collection, `count()`, db_path, embedder class, `chromadb.__version__`, THRESHOLD, N_RESULTS - read from the SAME `collection` handle `retrieve()` queries. The lesson: `/heartbeat` returned OK on every day production served the toy corpus, so liveness certifies nothing about identity.
- `refused` now crosses the HTTP boundary (it had lived in `RagResponse` since Day 40 while `AskResponse` shipped only `answer` + `sources`, forcing HTTP clients to string-match the refusal prose - the exact thing his own comment at `rag_service.py:16` forbids). One `{code, message}` envelope now covers 422 BAD_REQUEST (empty question) and 502 UPSTREAM_ERROR (Claude raises); a second handler on `HTTPException` is what keeps the 502 from arriving wrapped in `detail`.
- HIS CATCH, and it is the win of the day: after the rewrite he asked "we didn't ask correct question?" - we had proven both FAILURE paths and never re-run the SUCCESS path, so `refused:false` was untested code. He audited the TEST PLAN, which was mine, not his code.
- Predictions: 6 stated, 5 matched. The miss was productive - `/health` reported `DefaultEmbeddingFunction`, a wrapper alias naming no model and no runtime, so `chromadb.__version__` went into the endpoint: versions pin the vectors, class names do not. Quiz 3/3, SEVENTH consecutive.
- SIDE TASK (not curriculum): drafted his ~340-word "why Anthropic" job-application essay. Told him to retarget the closing paragraph per team and surface Kafka/Kubernetes/Redis if the role is backend-heavy.
- Next: Day 43 - finish the deploy (push, Render service, `precision_eval.py` against the deployed URL reproducing 0.750/1.000), then STORY PACKAGING. The paid ragas run has now gone unbudgeted for three sessions - stop planning around it until he answers.

**Session addendum - 2026-09-17 (Day 43)**

- PLAN CHANGE, Tushar's call: REVISION WEEK now ("clearing all backlogs and concepts for AI"). Interview detour paused - he did not say where the interview stands; re-slot prep only if he names a date. 7-day gap after Day 42; the push was already done.
- Phase 1 recap cold exposed decay: all five sentences (training, overfitting, tokens, attention, generation) came back as inference-time RAG vocabulary. Organizing sentence given: training changes weights, inference only changes input. Re-test max 3 per session across the week.
- Built `ml-foundations/gradient_descent_one_weight.py` himself, jumping ahead to the full loop: math right, two scope bugs (accumulators outside the epoch loop; update inside the point loop). Half-fixed version still converged (SGD vs batch). Final matched prediction exactly; sign-flip break matched too. Answered "w is the model, loss is the report card" cold.
- Quiz 2/3, streak ends at seven: missed that `refused` failed at the HTTP response model boundary. Backlog: day36 `time.sleep(2)` deleted.
- Next: Day 44 - Phase 1 Weeks 2-4 + the Quiet Twin experiment. Paid ragas run needs his yes/no + cap by Day 47.

**Session addendum - 2026-09-23 (Day 47)**

- STATUS.md had not been updated since Day 43; Tushar confirmed Days 44-46 done (day45 StateGraph, day46 LLM router + graph). Backfilled from files on disk only.
- Opened concept-first and he pushed back: "Give me goal first approach with file names. Please don't go random. I am new to AI." Restarted goal-first (printout + file + 6 numbered steps) and every step ran clean. Goal-first applies even to one-concept days.
- Built `exercises/day47_loop.py`: the backward edge. Two mis-edits from "change line 15" instructions (KeyError: True; `is True` stopping at 1) -> rule: give whole-function replacement blocks.
- Claude predicted recursion_limit 25; his langgraph 1.2.9 default is 10007 and his run showed ~10k attempts. Then recursion_limit=10 matched prediction exactly. Quiz 3/3. His catch: dead `return END`.
- Next: Day 48 - Claude inside the loop, hand-built tool-calling agent (`exercises/day48_agent_loop.py`).

**Session addendum - 2026-09-24 (Day 48)**

- Built `exercises/day48_agent_loop.py` himself, goal-first, 6 steps: bind_tools -> `agent` node -> `tools` node (ToolMessage with same toolu_ id) -> `should_continue` -> backward edge tools->agent -> invoke(recursion_limit=10). Goal printout matched; 6/6 Claude predictions matched. Quiz 3/3.
- Bugs he hit: dropped `[ ]` around response (list + AIMessage TypeError); `return` indented inside `for` in `tools` (latent, fixed); twice deleted the new `__main__` line instead of the old ones.
- After all steps matched he said "I didn't understand today's logic" - steps without SHAPE. Slack-coworker analogy + 10-line plain `while` loop mapped to nodes landed. Protocol added: SHAPE BEFORE STEPS.
- He asked "why do we need LangGraph? just for routing?" - answered: a while loop suffices here; LangGraph = checkpoint/resume, human-in-the-loop, per-node streaming (C#: Azure Durable Functions).
- NVIDIA 90-sec intro not done (stopped after core). Next: Day 49 - same loop three ways (while / graph / prebuilt ToolNode) + NVIDIA intro tail. Call Mon 9/28.

**Session addendum - 2026-09-28 (Day 49)**

- STATUS.md stopped at Day 48 but `exercises/day49_three_ways.py` existed untracked from Fri 9/25 (Way 1 while loop + Way 3 ToolNode/tools_condition/add_messages). Ran and closed it Mon 9/28 (NVIDIA call day - he chose to continue; kept light).
- Quiz 3/3. Claude corrected its own Day 48 homework note ("parallel -> 4" was wrong; it is 5) BEFORE the run, then predicted parallel + 5/5 - matched.
- His add_messages sentence landed first try: "a node returns only the new message, and add_messages appends it."
- Next: Day 50 - rag_service.answer_question as a tool (Project 3 core). Record NVIDIA call outcome at start.

**Session addendum - 2026-10-01 (Day 50)**

- NVIDIA 9/28: behavioral round with a Data Scientist on the AI Platform team (he first called it a recruiter screen - corrected). Next: manager round or direct loop, then director; reply within 7 days.
- Quiz 3/3. Built `exercises/day50_rag_tool.py`; wrote steps 2-3 ahead of instructions and hardened get_price to UNKNOWN_TICKER unprompted.
- Confusion "model -> LangGraph -> condition RAG / prices" resolved with the 2-node diagram: Claude picks the tool name, ToolNode dispatches; graph never grows.
- Edits A+B not applied on first try (ran old __main__) - caught by reading the file on disk; verify edits landed before diagnosing.
- Headline finding: agent answered a wall question from training data after RAG said "I don't know"; agent SystemMessage fixed it. Next: Day 51 Celery C1 (needs Redis) or checkpointer memory fallback.

**Session addendum - 2026-10-02 (Day 51)**

- `brew install redis` failed -> Celery C1 deferred, fallback Project 3 memory taught. NVIDIA not reported.
- Quiz 3/3. He built the hand-rolled SESSIONS memory ahead of the steps but wired chat() in as a node; fixed with "chat() is the caller, not a node" (Claude's sketch hadn't said where it lived).
- Checkpointer swap matched: 4/6/2 both ways. Finding: memory served a cached tool result (no get_price on turn 2).
- Edit C not applied before first checkpointer run - caught by reading the file on disk.
- Next: Day 52 Celery C1 if Redis works, else SqliteSaver persistence.

**Session addendum - 2026-10-05 (Day 52)**

- Redis: brew lock error ("already locked /opt/homebrew/Cellar/redis") -> Celery C1 deferred again; fallback SqliteSaver taught. NVIDIA: no reply yet, he followed up Fri 10/2.
- Quiz 3/3. He did steps 1-2 (pip install, copy file) before being asked. All three predictions matched: 4, 8, then probe 9/11/12.
- He asked "why are we doing this?" and "it shouldn't call the LLM for the same thread" (3 phrasings): response-cache misconception. Ticket-history analogy + the with/without message listing resolved it. Lesson: put the production WHY in the shape step.
- He asked Redis vs SQLite trade-off: answered as checkpointer store (one box vs fleet) vs Celery broker (different job).
- Next: Day 53 Celery C1 if PONG, else message trimming.
- Homework done same session: InMemorySaver ablation -> receiving 1, "which ticker?", count 2 - matched. He also asked why send all 8 for a new question -> trim/summarize/retrieve; that is Day 53's fallback.

**Session addendum - 2026-10-06 (Day 53)**
- Celery C1 done on his own ingest (tasks.py, celery_demo.py, run_ingest()); all predictions matched.
- NVIDIA hiring manager interview booked Thu 2026-10-08; intro + Walmart Scan&Go story (5s -> 2.97s p99, 300K req/min) built - see STATUS.md INTERVIEW KIT.
- Next: Day 54 Wed = NVIDIA prep, no new code; Day 55 Fri = Celery C2.

**Session addendum - 2026-10-12 (Day 55)**
- Celery `group` on day55_group.py: cold 6.0s, warm 2.0s/2.0s; control (one-by-one .get()) also 2.0s. Friday's 4.1s did not reproduce; group = one handle + base of chord, not speed.
- Claude's prediction framing and Promise.all analogy were wrong (already-started promises awaited in a loop = Promise.all speed); owned and corrected.
- Weak spot 7 closed. Next: Day 56 Celery C3 (separate queues). He asked for a repo reorg (system-design/ consistent hashing added).

**Session addendum - 2026-10-14 (Day 56)**
- Celery separate queues (day56_queues.py, day56_send.py): 4/4 routed correctly; Mac prefork needed FORKED_BY_MULTIPROCESSING=1 (billiard spawn on darwin).
- He asked to slow down after a mapping table + 5-step list; one point + one fill-in-the-blank worked. Keep "didn't get it" replies to ONE point.
- Next: Day 57 chord. Homework = Step 5 (stop worker B, watch ingest tasks wait).

**Session addendum - 2026-10-19 (Day 57)**
- Celery chord (day57_chord.py + summarize_task in day53_tasks.py): 2.1s with .get(), 0.0s without and the callback still ran on the worker; results in send order.
- Days 57-58 slid 2 sessions (10/15-10/16 skipped); Phase 3 forecast ~Nov 5. Weekend: DSA recursion (subsets, combinations, permutations with dedupe) in DSA/recursion.
- Ambiguity: "remove .get()" made him ask about `return n` in day53_tasks.py - name file + line for every removal. Next: Day 58 acks_late.

**Session addendum - 2026-10-20 (Day 58)**
- Celery acks_late (new files day58_tasks.py + day58_acks.py at his request): kill -9 mid-task -> same id redelivered on a fresh worker; acks_late=False control lost the task.
- Manual 10s kill window missed twice - automated with a `& sleep 3; pkill -9` one-liner. Never make a proof depend on reaction time.
- Next: Day 59 retry_backoff + rate_limit + prefetch=1. Exercise owed: charge_task duplicate side effect -> idempotent fix.

**Session addendum - 2026-10-21 (Day 59)**
- Celery retry on 429: self.retry 1/2/4 = 7.1s; autoretry_for + retry_backoff (jitter default) = 6.1s / 5.0s; rate_limit 1/s = 3.0s vs predicted 4.0 (open).
- NO BLANKS (`____A____`) ever again - he pasted one as a string and asked for normal syntax. Give complete code; ask in words. Mark banner text as "look for, don't type".
- After any tasks-file edit, tell him to restart the worker in the same step. Next: Day 60 Celery close.

**Session addendum - 2026-10-26 (Day 60)**
- He asked "no code, concepts should be clear" -> Redis X-ray done as concepts + mock interview. BullMQ mapping and ioredis LPUSH/BRPOP landed; his own design Qs (worker vs thread, main process, why block) were the best part.
- Claude slip: mock Q1 (rate limit) given without saying it was general Redis, not Celery - he answered with Celery ideas. Label every mock question's scope.
- He asked "do I even look like a senior engineer?" -> answered with evidence: depth yes, delivery is the gap (weak spot 8). Next: Day 61 concepts 3-5 + mocks.

**Session addendum - 2026-10-27 (Day 61)**
- Concepts 3-4 only (acks_late/at-least-once/idempotency; PENDING = no record); he stopped after concept 4 - short session, concept 5 + mock slid to Day 62.
- Quiz 1.5/3: knows mechanisms, first sentence still not the answer (weak spot 8). Anchoring concepts to his OWN Day 58/59 results (kill -9, 54.3s hang) and a Stripe Idempotency-Key / `?? {status:'PENDING'}` analogy landed with no pushback.

- 2026-11-06 Day 66 (~40 min, morning of Intuit): RAG from scratch over the real Lewis 2020 PDF in rag_minimal.py; predicted every printout; he asked strong design Qs (char vs word chunks, buffer vs text). Quiz 2.5/3.
- 2026-11-03 Day 65 (~20 min): Guardrails II - 4 of 5 layers already in his code, HITL new (interrupt + checkpointer); closes Guardrails concepts. rag_minimal.py spec to confirm; Intuit Fri 11/6.
- 2026-11-02 Day 64 (30 min): PII redaction before the LLM call closes Guardrails I; Guardrails II -> Day 65; interviews Intuit/Byn ~Nov 5-6.
- 2026-11-12 Day 70 (~30 min): finished the notes MCP server end to end (day70_notes_client.py - list_tools -> Claude tools= -> Claude picked interview_line -> call_tool); GenAI vs Agentic landed (corrected thinking-mode vs agent-mode). Three predicted steps, one layer per answer - that shape worked. Quiz 2.5/3. Next: Project 3 assembly.
- 2026-11-16 Day 72 (~20 min in work breaks): proved the Project 3 write gate - turn 5 added, y -> PUBLISHED, n -> DENIED on turns 4 and 5. Findings: same prompt behaved differently across runs (non-determinism -> gate in code), and a DNS-crashed run left an orphan message (checkpoint before the call). Quiz 1/3. Next: AI SD mock #1.
- 2026-11-25 Day 78 (~60 min): Postgres checkpointer for Project 3 - new process resumed thread from Postgres ('Your ticker is YNXT'). Corrected 'SQLite via Sentinel' (Sentinel = Redis). Pasted over project3_agent.py again (2nd time) -> Claude restored via git show HEAD:. Quiz 2/3.
- 2026-11-30 Day 79 (~75 min): Project 3 tools via MCP - day79_campaign_server.py + day79_project3_mcp.py; list_tools -> bind_tools, call_tool in the tools node, HITL gate kept in the agent; all 3 steps matched; published.txt = 'Spring Sale'. Asked what HITL means (term not sticky). Quiz 2/3.
- 2026-12-01 Day 80 (~2.5h split): HITL over HTTP steps 1-2 - interrupt() parks the run in Postgres, Command(resume=True) continues from a new process; node restarts on resume. Said he felt like 'doing AI without knowing' after a dense flow dump - register price-override analogy + sequence diagram offered, comprehension unconfirmed. NumPy 10, STAR Q4 4/8, LC 22 solved fast. Quiz 1.5/3.
