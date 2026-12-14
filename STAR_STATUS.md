# STAR_STATUS.md — Behavioral (STAR) daily practice (SINGLE SOURCE OF TRUTH for STAR)

Last Updated: 2026-12-14 (Q7 attempt 1 = 4/8 - Confluent -> Apache Kafka migration banked with brackets)
Linked from: STATUS.md -> "STAR DAILY" line (this file lives at repo root)

## WHY
I struggle with STAR every day in behavioral rounds. Habits to fix: speaking fast,
answering before thinking, too much "we", no number in the Result.

## FORMAT (every day, 10 min, ONE question)
- Claude asks one question. I type my answer the way I would SAY it (no polishing).
- Before answering: 3-second pause, say my headline in my head
  ("This is the story where I cut checkout p99 from 5s to 2.97s").
- Claude scores S / T / A / R (0-2 each, max 8), then shows a tighter ~90-second version.
- The final version goes in the STORY BANK below, so I can re-say it cold later.

## TARGET SHAPE (~90 seconds spoken)
- S + T (~20s): one sentence each — company, scale, what was at stake, what I owned.
- A (~50s): 3 concrete moves, each starting with "I".
- R (~20s): a number + one line of what I learned.

## CURRENT POSITION
Next: **Q8 — learned a new technology quickly (attempt 1)**. Q7 banked at 4/8 - brackets FILLED 12-14; retry cold in the 2nd pass. Q6 banked at 3/8 - fill its <brackets> (hours per change, N examples, the hidden requirement, days to start, outcome number) before the 2nd pass. Q5 banked at 4/8 - fill its <brackets> before the 2nd pass. Q4 banked at 4/8 - fill its <brackets> (CPC/CPF objection, real rollout steps + days, outcome number) before the 2nd pass.

## LADDER (10 questions)
| # | Question | Likely story | Score | Status |
|---|---|---|---|---|
| 1 | Hard production performance problem | Oracle -> MongoDB cart, primary CPU 85% (checkout p99 = backup) | 3/8 -> 5/8 | banked; retry cold in 2nd pass |
| 2 | Disagreed with a senior engineer/manager | Scan & Go fuel: % traffic split via Lua on Torbit gateway | 3/8 | banked; fill 2 numbers, retry cold in 2nd pass |
| 3 | A failure or mistake | Scan & Go FUEL module: cache logic moved to DB -> DB outage | 3/8 -> 4/8 | banked; fill 2 numbers, retry cold in 2nd pass |
| 4 | Led without formal authority | Scan & Go: getting downstream teams CPC + CPF to support old+new contract during % rollout | 3/8 -> 3/8 -> 4/8 | banked; fill brackets, retry cold in 2nd pass |
| 5 | Delivered under a tight deadline | Scan & Go launch blocked by PCI 1 week out -> 1-club launch | 4/8 | banked; fill brackets, retry cold in 2nd pass |
| 6 | Ambiguous requirements | Autodesk MSSP marketing copilot (Contentful agent) | 3/8 | banked; fill brackets, retry cold in 2nd pass |
| 7 | Influenced a technical decision across teams | Walmart: Confluent Kafka -> secured Apache Kafka (LZ4), 2-topic pilot of 18 | 4/8 | banked, brackets filled; retry cold in 2nd pass |
| 8 | Learned a new technology quickly | GenAI/agents at Autodesk; ALT: YUNextGenAI cold-email agent (LinkedIn leads -> lead-gen 250/day -> validate vs golden dataset -> graph dataset -> 3 domains + custom templates -> 3 clients onboarded) | | |
| 9 | Difficult stakeholder | | | |
| 10 | Mentored someone / raised the team's bar | | | |

After all 10: second pass, cold, timed — each story under 2 minutes.

## STORY BANK (final versions — add as each question is done)
### Q1 — Performance: MongoDB primary CPU 85% (~90s)
"At Walmart I owned the cart-checkout service for Scan & Go, which we had just migrated from Oracle to MongoDB. A few months later a Slack alert fired: primary CPU at 85%, and Splunk showed 500s climbing at checkout - customers couldn't pay. I joined the on-call bridge and owned the fix.
First, I traced it in Grafana and the code: every read and every write was hitting the primary; the secondaries were idle.
Second, I shipped a same-day mitigation: for 5 seconds after a write I read that cart from the primary, tracked with a 5-second cache TTL, and everything else read from secondaries - read-your-own-writes, so nobody saw a stale cart. I also raised the connection pool to stop the 500s while I fixed it properly.
Third, I found the root cause was config: setting the driver's read preference to secondaryPreferred moved reads to the replicas. I deleted my workaround, stress-tested, and shipped the config fix two weeks later.
Result: CPU went from 85% back to <my real number>, and 500s back to baseline. What I learned: after a migration, check the new database's defaults - the code was fine, the config wasn't."

### Q2 — Disagreement: percentage rollouts on the Torbit gateway (~90s)
"At Walmart I was redesigning releases for Scan & Go fuel. Every release was all-or-nothing, so one bad deploy hit every customer at the pump. I proposed percentage-based traffic shifting - send a small slice to the new version first. My manager and the principal engineer pushed back: they thought the gateway layer made it too complex and risky.
I tested the concern instead of arguing it. First, I traced the whole path - front end, API gateway, microservices - and found the gateway already ran Lua on Torbit and supported blue/green. Second, I learned enough Lua in about 8 hours to build a prototype: a cookie pins each user to blue or green for 24 hours, so a session never flips mid-transaction. Third, I demoed it with that evidence and the design was approved.
Result: percentage rollouts became the release pattern across the org - <how many teams use it>, <one outcome, e.g. rollback in minutes>. What I learned: I showed the prototype to the architect and director before my manager and the principal had seen it. I won the decision but cost trust. Now I bring the evidence to the people who raised the concern first, and we escalate together."

### Q3 — Mistake: I didn't escalate a risky change to my module (~90s, <...> = his real numbers)
"At Walmart I was module lead for Scan & Go fuel - customers paying at the pump. A developer, working with a principal engineer, moved my module's lookup logic from the cache layer to the database. I had doubts, but I accepted their analysis without testing it. That was my mistake: I owned the module, and I didn't escalate or ask for a load test.
At peak load the database couldn't take the extra reads, and we had an outage: <minutes down / failed fuel payments>.
First, I stopped the outage: I temporarily raised the DB connection pool and CPU, and the system recovered.
Second, I brought the numbers - DB load and latency before and after the change - to the principal engineers, so the decision was about data, not opinions.
Third, I restored the cache layer - writes to the DB and the cache, 24-hour TTL - and it was approved.
Result: latency back to <number>, no repeat outage. What I learned: as the owner, silence is approval. I put in a rule that any change to fuel's data path needs a load test and the module lead's review before it ships - and now I escalate with data the moment I have doubts."

### Q4 — Led without authority: CPC + CPF on old+new contracts (~90s, <...> = his real facts)
"At Walmart I owned the presentation layer for Scan & Go fuel - customers paying at the pump. A new feature changed the business logic, and two downstream services, CPC and CPF, were shipping new versions at the same time. Neither team reported to me, but my rollout only worked if both of them supported the old and the new contract in parallel. I owned getting them there - zero downtime, and able to roll back instantly.
Their concern was <their real objection - e.g. running two versions doubles their support load>.
First, I built a working demo in one day and walked both teams through it, so they saw the real behaviour instead of a slide - each user pinned to one version for 24 hours, so their services never saw a session switch mid-payment.
Second, I gave them control: a shared Splunk dashboard with their own error rates per version, and an agreed SLA - if errors crossed <threshold>, we stopped the rollout.
Third, I brought in the support team before go-live so the escalation path was clear to everyone.
Result: we went 1, 2, 4, 8, 16 percent up to 100 in <N days> with <zero incidents / zero rollbacks>. What I learned: people who don't report to you agree when the change lowers their risk and they can see the data themselves."

### Q5 — Tight deadline: PCI blocker one week before launch (~90s, <...> = his real facts)
"At Walmart I was on Scan & Go, one week from a launch tied to <the Walmart+ announcement / launch date>, when our security team blocked us on PCI compliance: card data needed stronger encryption between the app and our services. I owned closing that gap without missing the launch.
First, I designed the fix and showed security exactly what was done: the app encrypts card data with our server's public key, and only our service holds the private key to decrypt it. The remaining piece was <service-registry auth>.
Second, instead of asking for an exception for everyone, I proposed a limited launch: one club, our in-house club in Bentonville, with <compensating controls>. I demoed it to the VP, SVP, senior director and the store manager, and security signed off on that scope with a fix date.
Third, I delivered the full fix in <N days>, and security approved it.
Result: we launched on time in one club and expanded to three more within a week, with <zero security incidents>. What I learned: when a deadline and a hard rule collide, don't fight the rule. Shrink the scope until it's safe, and agree the fix date with the people who own the rule."

### Q6 — Ambiguous requirements: Autodesk MSSP copilot (~90s, facts filled 2026-12-09)
"When I joined Autodesk, I was given the MSSP project: an AI copilot for the marketing team. Marketing sends about 5 content change requests a day, and each one took a developer about 2 hours of hand-editing in Contentful, our content management system - roughly 10 developer-hours a day. The ask was just 'an agent that applies templates', with no definition of what a correct result looked like. I owned turning that into something we could build.
First, I met the product owner, the PM and the engineers and pinned 'correct' to real requests marketing had already sent, instead of an abstract spec.
Second, I split the work: clear stories got points and went into the sprint; every unclear one got an owner and a question in a Slack channel, so nothing waited for the next meeting.
Third, I didn't wait for a full spec - in about a week I built a prototype by connecting Claude to the Contentful MCP server, and demoed it to the Director on a real request, so leadership reacted to working output, not a document.
Result: the copilot is live, and marketing approved the project and its budget. A change that took a developer 2 hours now takes a marketer a few prompts - about 5 minutes. What I learned: with vague requirements I don't wait for a perfect spec - I anchor on real examples, ship the clear part, and let a working demo answer the rest."

### Q7 — Influenced across teams: Confluent -> secured Apache Kafka (~90s, facts filled 2026-12-14)
"At Walmart, my product ran 18 Kafka topics on Confluent Kafka, including checkout and email receipts. The Kafka platform team launched a secured Apache Kafka offering with LZ4 compression, but no one had shown it was safe for our workloads. I owned the evaluation and getting our principal engineer and architect to agree to the move.
First, I picked 2 of the 18 topics as a pilot - checkout and email receipts - instead of debating all of them.
Second, I benchmarked LZ4 on both clusters and tested failover: messages shrank from 1.4 KB to 0.9 KB, throughput went from 300 to 450 messages per second, and rebalancing after a broker failure dropped from about 3 seconds to under 1 - all validated in Grafana.
Third, I wrote a one-page cost and performance comparison, reviewed it with the principal and architect, and they approved Apache Kafka as the standard. I migrated the 2 pilot services myself and turned the other 16 into stories in our 20% improvement budget, helping each developer with config and stress tests.
Result: all 18 topics moved within two more sprints with 4 developers, cost dropped 50%, and throughput rose from 300 to 450 messages per second. What I learned: a small pilot with real numbers moves a cross-team decision faster than any argument."

## LOG
- 2026-11-18: track created; Q1 asked.
- 2026-11-18: Q1 attempt 1 = 3/8 (S1 T0 A1 R1). Told the Azure outage/failover story; it fits an INCIDENT question better than a PERFORMANCE one. Banked as the story for 'production incident'. Fixes: T must say what I owned; use 'automated region failover', not 'canary'; R needs a number; drop 'trademark'.
- 2026-11-20: Q1 attempt 2 = 5/8 (S1 T1 A2 R1). New story: Oracle -> MongoDB cart migration, primary CPU 85%. Fixes: S needs scale + stakes; T = what I owned (not triage steps); readConcern 'majority' does NOT route reads - readPreference=secondaryPreferred does; R needs the CPU number + a lesson.
- 2026-11-23: Q2 attempt 1 = 3/8 (S1 T0 A1 R1). Strong technical core (Lua in 8h, cookie-pinned 24h blue/green split, org-wide adoption). Fixes: S needs the stake (all-or-nothing releases); T was actions - say what I owned; NEVER say 'skipped my manager / pressured them' as a win - turn it into the lesson; NEVER mention the layoff or the manager's motives in an interview; R needs a number.
- 2026-11-24: Q3 attempt 1 = 3/8 (S1 T0 A1 R1). Story told was someone ELSE's decision failing (principal moved cache logic to DB) - for a mistake question that sounds like blame. Fixes: name MY mistake in S/T; T = what I owned; R needs latency/outage numbers + a lesson; overlaps Q1 (pool, secondaries) - keep the two stories distinct.
- 2026-11-24: Q3 attempt 2 = 4/8 (S1 T1 A1 R1). Real mistake named (didn't escalate / accepted analysis untested) = right shape. Fixes: drop 'false logic' (blame); A needs 3 moves; NEVER say 'warned juniors not to skip me' - lesson = process (load test + owner review before data-path changes), not a warning to people.
- 2026-11-25: Q4 attempt 1 = 3/8 (S1 T0 A1 R1). Told the YUNextGenAI cold-email agent story - as founder/CEO he HAS authority, so it doesn't answer 'without authority'. Moves were tooling steps, no persuasion. R had a number (3 clients), no lesson. Story banked as Q8 alternative.
- 2026-11-30: Q4 attempt 2 = 3/8 (S1 T0 A1 R1). Right hook: downstream teams CPC + CPF (service contract, backward compatibility) did NOT report to him. But A was the Q2 Lua/cookie/24h tooling again - no persuasion moves. T was a decision ('I chose'), not what he owned. R strong number (10/20/40/80/100% in 1 week), said 'we', no lesson. Homework: fill 3 A brackets - how he got CPC/CPF to agree; if they agreed with no convincing, pick another story.
- 2026-12-01: Q4 attempt 3 = 4/8 (S1 T1 A1 R1). First real PEOPLE moves: demo to CPC + CPF, shared Splunk dashboard + SLA, briefed support team. Fixes: S needs stakes (fuel payments); T = the outcome he owned across teams (zero downtime + rollback), not 'I came up with a design'; A move 1 was tooling (Lua 8h) - lead with persuasion; name their objection; R steps changed from 10/20/40/80 (11-30) to 1/2/4/8/16 - pick the REAL one, add time + outcome + lesson. '0.01% failure' unclear - say what it means.
- 2026-12-02: Q5 attempt 1 = 4/8 (S1 T1 A1 R1). Strong shape (deadline + blocker + limited launch). Fixes: stake (Walmart+) belongs in S; T = one line of what I owned; KEY DIRECTION WAS BACKWARDS (encrypt with server PUBLIC key, decrypt with PRIVATE); don't say 'exposing the key' or 'leadership voted then I convinced security' - say security signed off on a limited scope with a fix date; R needs a lesson, fewer 'we'.
- 2026-12-07: Q6 attempt 1 = 3/8 (S1 T1 A1 R0). Real moves (PO/PM meeting, clear vs unclear stories, Slack channel) but process, not ambiguity-reduction. Fixes: first sentence must make sense without knowing Contentful + stakes (hours of manual dev edits); T = what I owned; add a move that reduces ambiguity (real examples / definition of correct / working demo); R needs an outcome + number, 'started work' is not a result.
- 2026-12-09: Q6 brackets filled (5 req/day x 2h = ~10 dev-h/day; prototype via Contentful MCP in ~1 week, demoed to Director; live + project & budget approved). Change time now ~5 min (a few prompts).
- 2026-12-14: Q7 attempt 1 = 4/8 (S1 T0 A2 R1). Best A yet (2-of-18 pilot, LZ4 + failover benchmark, cost/perf doc to principal + architect, 16 topics as stories in 20% budget). Fixes: say CONFLUENT not 'Confluence' (the wiki); S needs stakes; T was a question - say what I owned; 'compression very accurate' -> name the real win (LZ4 is lossless on both); 'they got impressed' -> 'approved as the standard'; R: 50% of what / 30% of what, N of 18 migrated, add a lesson.
- 2026-12-14: Q7 brackets filled - 1.4 KB -> 0.9 KB, 300 -> 450 msg/s (Grafana), rebalance ~3s -> <1s, all 18 topics moved in 2 more sprints with 4 devs. Note: 300 -> 450 is +50%, not the 30% said earlier - story uses the raw numbers.
