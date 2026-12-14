# Drill 2: Product Inventory API bug fix (Amazon OA Q2 style)

**Time limit: 45 minutes.** Start a timer.

## Run
```bash
cd django_bugfix_practice/drill2_inventory
python manage.py test
```
Expected right now: **10 tests, 7 FAIL + 1 ERROR**. Goal: **all 10 pass**. Do NOT edit `products/tests.py`.

## The API
- `GET  /api/products/` lists products. `?q=mug` = case-insensitive name search. `?max_price=10.00` = price **up to and including** 10.00.
- `POST /api/products/` creates a product. Returns **201** with `sku` in the body. Duplicate `sku` -> **400**.
- `GET    /api/products/<id>/` one product, missing -> **404**.
- `PATCH  /api/products/<id>/` updates only the fields sent -> **200**.
- `DELETE /api/products/<id>/` -> **204**.
- `POST   /api/products/<id>/restock/` body `{"amount": 10}` ADDS to stock -> **200**; amount <= 0 -> **400**.

## Rules
1. Run the tests first, write down every failing test name.
2. One bug at a time, re-run the FULL suite after each fix.
3. Minimal diffs. No refactors, no renames.
4. Track your fixes with `git diff` - the starting state is committed.

## Hints (open one at a time, only when stuck)
<details><summary>Hint 1: how many bugs</summary>7 bugs: 5 in views.py, 1 in serializers.py ... and one in views.py hides behind another bug until you fix it.</details>
<details><summary>Hint 2: create</summary>Two create tests fail with ONE cause. Which field is the test looking for that the response never includes?</details>
<details><summary>Hint 3: search</summary>The filter line is right. Read the NEXT line that uses the result.</details>
<details><summary>Hint 4: PATCH</summary>The test sends only `price`. What does a serializer do with the fields you didn't send, unless you tell it this is partial?</details>
<details><summary>Hint 5: restock</summary>Status 405 = the route exists but the method isn't allowed. Look at the decorator.</details>
