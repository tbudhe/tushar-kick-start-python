# Django Order API: Bug-Fix Drill (Amazon OA Q2 style)

**Time limit: 45 minutes.** Treat it like the real thing.

## Setup
```bash
pip install django djangorestframework
python manage.py test
```
Expected right now: **10 tests, 5 FAIL + 1 ERROR**.
Goal: **all 10 pass**. Do NOT edit `orders/tests.py`.

## Repo map (Django → Node/Express)
| File | What it is | Express equivalent |
|---|---|---|
| `config/urls.py` | root router | `app.use("/api", router)` |
| `orders/urls.py` | app routes | `router.get(...)` |
| `orders/views.py` | handlers | `(req, res) => {...}` |
| `orders/serializers.py` | validation + JSON shape | Zod/Joi schema |
| `orders/models.py` | DB model | Prisma/Sequelize model |
| `orders/tests.py` | tests | Jest + supertest |

## The API
- `GET  /api/orders/` lists orders (optional `?status=SHIPPED`)
- `POST /api/orders/` creates an order. Returns **201**. Quantity must be **> 0**.
- `GET  /api/orders/<id>/` gets one order. Missing → **404**.
- `POST /api/orders/<id>/cancel/` cancels an order. Shipped → **400**, missing → **404**, change must be **saved in the DB**.

## How to debug
- Run a single test:
  `python manage.py test orders.tests.OrderApiTests.test_create_order_returns_201`
- `print()` inside a view shows in the test output.
- For an ERROR, read the traceback **bottom-up** and find the last line from *your* code.

## Rules (practise these, they're what gets graded)
1. Run the tests first and write down each failing test name.
2. Fix **one bug at a time**, then re-run the **full** suite.
3. Minimal diffs only. No refactors, no renames.
4. If you use an AI assistant, give it: file + function + test name + expected vs actual.

## Hints (open only when stuck, one at a time)
<details><summary>Hint 1: there are 6 bugs</summary>3 in views.py, 1 in serializers.py, 1 in urls.py ... and 1 more in views.py you'll only find after fixing urls.py.</details>
<details><summary>Hint 2: a trap</summary>One cancel test PASSES right now, but for the wrong reason. Why would "missing order → 404" pass if the route itself is broken?</details>
<details><summary>Hint 3: create</summary>Two separate create tests fail. One is about the status code, one is about a boundary (`<` vs `<=`).</details>
<details><summary>Hint 4: filter</summary>Read the filter line out loud. Which column is it actually filtering on?</details>
<details><summary>Hint 5: cancel</summary>The response says CANCELLED, but `refresh_from_db()` says otherwise. What's the Django equivalent of forgetting `await repo.save(order)`?</details>
