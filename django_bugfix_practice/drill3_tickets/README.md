# Drill 3: Support Tickets API bug fix (Amazon OA Q2 style)

**Time limit: 40 minutes.** Start a timer.

## Run
```bash
cd django_bugfix_practice/drill3_tickets
python manage.py test
```
Expected right now: **11 tests, 4 FAIL + 3 ERROR**. Goal: **all 11 pass**. Do NOT edit `tickets/tests.py`.
Before you start, commit the starting state so `git diff` shows only your fixes:
`git add drill3_tickets && git commit -m "drill3 start"`

## The API
- `GET  /api/tickets/` lists tickets, **newest first**. `?assignee=alice` filters by the agent's **username**.
- `POST /api/tickets/` creates a ticket -> **201**. Body: `title`, `priority` (LOW/MEDIUM/HIGH), optional `assignee` (a username).
  `status` is **server-controlled**: a new ticket is always `OPEN`, even if the client sends `"status": "CLOSED"`.
- `GET  /api/tickets/<id>/` one ticket, missing -> **404**.
- `POST /api/tickets/<id>/close/` closes it -> **200** and saved in the DB. Already closed -> **400**. Missing -> **404**.
- `GET  /api/tickets/stats/` count of **OPEN** tickets per priority, e.g. `{"HIGH": 1, "LOW": 1}`.

## What's new vs drills 1 and 2
- URL **order** matters (Django matches top to bottom, like Express).
- Filtering across a ForeignKey with `__` (`field__subfield`).
- Read-only vs writable fields on a serializer.
- `values().annotate(Count(...))` = SQL `GROUP BY`.

## Rules
1. Run the tests first, write down every failing test name.
2. One bug at a time, re-run the FULL suite after each fix.
3. Minimal diffs. No refactors, no renames.
4. For an ERROR, read the traceback bottom-up: find the last line from *your* code.

## Hints (open one at a time, only when stuck)
<details><summary>Hint 1: how many bugs</summary>8 bugs: 1 in urls.py, 5 in views.py, 2 in serializers.py. One in views.py hides behind the urls.py bug.</details>
<details><summary>Hint 2: stats ERROR</summary>Read the traceback: which view actually ran for <code>/api/tickets/stats/</code>? Express analogy: <code>router.get("/:id")</code> registered before <code>router.get("/stats")</code>.</details>
<details><summary>Hint 3: assignee filter ERROR</summary><code>assignee</code> is a ForeignKey, so it expects an Agent or an id. You have a username string. How do you reach a field on the related model?</details>
<details><summary>Hint 4: create</summary>Two separate serializer problems. One field can't be written at all; another can be written but shouldn't be. Check <code>read_only</code> and <code>read_only_fields</code>.</details>
<details><summary>Hint 5: close</summary>Two problems in one function: what does <code>.get()</code> do when the row is missing, and what check is missing before changing the status?</details>
<details><summary>Hint 6: stats after the URL fix</summary>Count includes CLOSED tickets. Where do you filter before grouping?</details>

test_close_missing_returns_404 - Resolved
test_list_filter_by_assignee_username - Resolved
tickets.tests.TicketApiTests.test_stats_counts_open_by_priority - Resolved
tickets.tests.TicketApiTests.test_close_already_closed_returns_400 - Resolved
test_create_ignores_client_status - Resolve
test_create_returns_201_and_assignee_username - Resolve
test_list_newest_first - Resolved