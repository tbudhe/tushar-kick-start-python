# FIS interview prep - Thu 2026-12-10 (30 min, engineer)

**What they care about:** AI-enabled BANKING platform -> correctness, reliability, observability, ownership.
**Your bridge line (use once, early):** "Payments taught me the same rules banking runs on - a request can't be lost or run twice, every change needs a rollback, and you find out from a dashboard before a customer tells you. I bring those rules to AI: a human approves every write, and an eval gate blocks bad releases."

**Rules for tomorrow (your known habits):**
1. Answer first. First sentence repeats the question: "The outage I'll use is..."
2. Each story = 30-second opening, then STOP and ask: "Want me to go deeper on detection or the fix?"
3. Say "I", not "we". Be clear what you built vs what the team did.
4. Don't drift into SSO / other systems. One story per question.
5. If you don't remember a number: "I don't remember the exact figure - it was roughly X." Never invent.

`[CONFIRM]` = only you know this. Fill it tonight or say it honestly.

---
## 0. Opening (30s) - "Tell me about yourself"
"I'm a backend engineer with 16 years in high-scale systems. At Walmart I was a Staff Engineer on Scan & Go checkout - 300K requests a minute - and I owned the fuel payment module end to end: design, deploy, on-call. Today I'm an AI Engineer at Autodesk, where I built and shipped an agentic copilot that edits Autodesk.com content, with human approval and audit trails on every publish. What connects them is production ownership - I build it, I ship it, and I'm on the hook when it breaks."

---
## 1. Service ownership & reliability

### "Which service was 99.99%?"  `[CONFIRM]`
NOTE: your current resume (Claude outputs/) does NOT say 99.99% - FIS has an older version. Know which service before you walk in.
- Name the service: [CONFIRM - Scan & Go checkout? fuel?]
- Built vs operated: "I designed and built [X]; I operated it on the on-call rotation; I owned deploys through Jenkins/[CI]."
- **How availability is measured (say this shape):** "SLI = % of checkout requests that return non-5xx, measured at the gateway, plus p99 latency under [N]s. SLO = 99.99% over 30 days -> error budget is 0.01%, about 4.3 minutes of failure per month."
- **When the budget is at risk:** "We stopped feature releases and only shipped reliability fixes until we were back under budget." `[CONFIRM - did this happen? if not: "we tracked it on a Grafana dashboard; when it dropped we prioritized fixes over features"]`
- If you never had formal SLOs: say so. "We didn't call it an error budget, but we had a 5xx-rate alert and a p99 target, and leadership reviewed them weekly." Honest beats textbook.

### Outage story (MAIN) - MongoDB primary CPU 85%
**30-second opening:** "After we migrated the cart from Oracle to MongoDB, a Slack alert fired: primary CPU 85%, and Splunk showed checkout 500s climbing - customers couldn't pay. I found every read and write was hitting the primary while the secondaries sat idle. I shipped a same-day mitigation, then fixed the root cause - a read-preference config - two weeks later."
Depth for follow-ups:
- **Detect:** Slack alert on CPU + Splunk 5xx rate.
- **Diagnose:** Grafana + code -> all traffic on primary.
- **Mitigate (same day):** read-your-own-writes - for 5s after a write read that cart from primary, everything else from secondaries; raised connection pool to stop the 500s.
- **Root cause:** driver readPreference -> set `secondaryPreferred`. Removed the workaround, stress-tested, shipped.
- **Communicate:** on-call bridge, [CONFIRM: status updates to whom?]
- **Prevent:** "After a DB migration, review the new database's defaults - code was fine, config wasn't." Load test before cut-over.
- Result: CPU 85% -> `[CONFIRM %]`, 500s back to baseline.
- **Banking tie-in:** "read-your-own-writes matters in banking - a customer who just paid must never see the old balance."

### Backup story - Azure region outage
"During a live Azure outage I did a rolling restart and moved all Scan & Go traffic to another region; afterward I built automated cross-region failover so the next one needed no human. That pattern was adopted across the org."

### If asked "a mistake" - fuel cache moved to DB (use STAR_STATUS Q3): you didn't escalate a risky change you owned -> DB outage at peak -> restored cache -> rule: data-path changes need a load test + owner review.

---
## 2. Monitoring, alerting, production ops

**Metrics you configured (shape - fill real ones):** per endpoint request rate, 5xx rate, p99 latency (RED metrics); DB pool in-use, DB CPU; Kafka consumer lag `[CONFIRM which]`.
**Alerts:** `[CONFIRM thresholds]` e.g. 5xx rate > [x]% for 5 min, p99 > [N]s for 5 min, DB CPU > 80%.
**Actionable vs noise (say this - it's judgment, not a number):** "I alert on what the customer feels - errors and latency - and keep causes like CPU on dashboards. Every alert needs a 'for 5 minutes' window and a runbook. If an alert fires and nobody needs to act, I tune it or delete it."
**Alert -> on-call:** Prometheus/Alertmanager -> Slack/[PagerDuty?] -> on-call engineer -> bridge. `[CONFIRM tool]`

### Canary / blue-green (STRONG - this is yours)
**30-second opening:** "Releases on Scan & Go fuel were all-or-nothing. I built a percentage traffic split at the API-gateway layer in Lua on Torbit - each user pinned to blue or green for 24 hours by cookie, so a payment never switches version mid-transaction. We ramped 1, 2, 4, 8, 16 percent to 100, and it became the org's release pattern."
- **Rollback trigger:** shared Splunk dashboard with error rate PER VERSION; above the agreed SLA -> route back to 0% green. Rollback = config change, minutes, no redeploy.
- **Why session pinning matters for banking:** half a transaction on v1 and half on v2 is how you double-charge.
- Fidelity: canary releases with Helm on EKS.

---
## 3. Distributed systems & decisions

### Checkout p99 5s -> 2.97s (your clearest metric)
**30-second opening:** "Checkout p99 was 5 seconds. Tracing the path in Grafana showed the payment gateway was the bottleneck - we were creating a new purchase contract on every checkout. I reused the existing contract instead of creating duplicates, enlarged the DB connection pool, and buffered payment events into a stream with the card data encrypted. p99 dropped to 2.97s, verified on the Prometheus/Grafana p99 panel before and after."
- **Your direct part vs team:** `[CONFIRM - say exactly which of the 3 changes you wrote]`
- **Why it's also a correctness win:** reusing one contract per purchase = no duplicate contracts -> same idea as an idempotency key.
- **Verified how:** p99 panel over [N] days after rollout, not one load test.  `[CONFIRM]`

### Fuel: WebSockets -> GCP notifications, 500s 82% -> 1%
"When members backgrounded the app, the WebSocket dropped and the pump status call failed - 82% 500s in that case. I moved fuel messaging to async GCP Cloud Notifications, so the update waits for the app instead of needing an open socket. 500s fell to 1%."

### Fuel pump simulator on Kubernetes (THIS is your production simulator)
"We couldn't stress-test payment pre-authorization without physical pumps, so I built a pump simulator running on a Kubernetes pod. It let us load-test the pre-auth flow before every release instead of finding problems at a real pump."  Result: `[CONFIRM - bugs caught / load level reached]`

### "NVIDIA DGX simulator" - BE CANDID
Your repo has scratch/dgx_sim.py: a personal discrete-event simulator (stdlib Python) that compares GPU-cluster scheduling policies on DGX nodes - finding: policy changes queue wait a lot, because of fragmentation. It is NOT production work, and Walmart didn't own DGX.
Say: "That was a personal project - a simulator comparing scheduling policies on a DGX cluster. The production simulator I built was the fuel-pump one at Walmart." Then go to the pump story. Don't let it sound like Walmart work.

### Idempotency / rate limiting / consistent hashing  `[CONFIRM - only claim what you did at Walmart]`
If they ask the concept, answer it as design knowledge:
- **Idempotent payment:** client sends an idempotency key; server stores key -> result; a retry returns the stored result instead of charging twice. At-least-once delivery + idempotent handler = effectively once.
- **Rate limiting:** Redis `INCR rate:user:minute` + 60s expiry, check the returned value, over limit -> 429; sliding window (sorted set) avoids the boundary burst.
- **Consistent hashing:** keys and nodes on a ring; adding a node moves only ~1/N of keys -> cache doesn't cold-start on scale-out.

---
## 4. "How did you use AI in your work this week?"  `[CONFIRM - give a REAL one from this week]`
Shape (60s): tool -> task -> what it did -> how I validated -> what I don't trust it with.
Template from your real work: "This week I used Claude Code with the Contentful MCP server on our copilot: [task]. It drafted [the code/change]; I reviewed every diff, ran [tests], and checked the result in the preview before publish."
**Trust line (important for a bank):** "I let AI draft code, tests, and first-pass analysis. I never let it own auth, payment logic, security config or a production change without my review and tests. I'm accountable for what ships - the AI isn't. In my own systems I enforce that: the agent can't publish without a human approving, every approval is audited, and an eval gate in CI blocks a release if quality drops."
Proof points: Autodesk copilot (HITL approve/edit/reject + timestamped audit trail), eval gate in GitHub Actions (LLM-as-judge, 3 reps, 0.75 threshold), LangSmith tracing showed LLM = 91% of latency.

---
## 5. Your questions for them (pick 2)
1. "Where does AI sit in the platform today - customer-facing, or internal tooling - and what's the approval path before an AI action touches money?"
2. "What does on-call look like for this team, and what's the SLO you're held to?"
3. "What's the biggest reliability problem the team is working on right now?"
