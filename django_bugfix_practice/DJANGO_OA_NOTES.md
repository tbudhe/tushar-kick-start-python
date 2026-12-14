# Django API Bug-Fix Notes (Amazon OA Q2 Practice)

**Date:** Sat Dec 12, 2026
**Result:** 10/10 tests passing, 6 bugs fixed in about 35 minutes (time limit 45)

---

## 1. The API

| Method | URL | Expected |
|---|---|---|
| GET | `/api/orders/` | 200, list of orders |
| GET | `/api/orders/?status=SHIPPED` | 200, only orders with that status |
| POST | `/api/orders/` | **201**, created; quantity must be **> 0**, otherwise 400 |
| GET | `/api/orders/<id>/` | 200, or **404** if missing |
| POST | `/api/orders/<id>/cancel/` | 200 + **saved** in DB; shipped → 400; missing → 404 |

---

## 2. Django → Node/Express map

| Django file | What it does | Express / TS equivalent |
|---|---|---|
| `config/urls.py` | root router | `app.use("/api", router)` |
| `orders/urls.py` | app routes | `router.get("/orders", ...)` |
| `orders/views.py` | handlers | `(req, res) => {...}` |
| `orders/serializers.py` | validation + JSON shape | Zod / Joi schema |
| `orders/models.py` | DB model | Prisma / TypeORM model |
| `orders/tests.py` | tests | Jest + supertest |

| Django code | Express / TS equivalent |
|---|---|
| `request.query_params.get("status")` | `req.query.status` |
| `request.data` | `req.body` |
| `Response(data, status=201)` | `res.status(201).json(data)` |
| `Order.objects.all()` | `prisma.order.findMany()` |
| `Order.objects.filter(status=x)` | `findMany({ where: { status: x } })` |
| `Order.objects.get(pk=pk)` | `findUniqueOrThrow(...)` (**throws** if missing) |
| `order.save()` | `await repo.save(order)` |
| `serializer.is_valid()` | `schema.safeParse(body).success` |

---

## 3. The 6 bugs I fixed

| # | File | Bug | Fix | Pattern |
|---|---|---|---|---|
| 1 | `views.py` → `order_list` POST | Returned `HTTP_200_OK` | `HTTP_201_CREATED` | Wrong status code |
| 2 | `views.py` → `order_detail` | `.get()` crashed on missing id (500) | `try/except Order.DoesNotExist` → 404 | Unhandled not-found |
| 3 | `serializers.py` → `validate_quantity` | `if value < 0` allowed 0 | `if value <= 0` | Boundary / off-by-one |
| 4 | `views.py` → `order_list` GET | `.filter(customer=...)` | `.filter(status=...)` | Wrong field name |
| 5 | `urls.py` | `"orders/<int:pk>/cancel"` | `"orders/<int:pk>/cancel/"` | Route mismatch (trailing `/`) |
| 6 | `views.py` → `cancel_order` | Set status but never saved | add `order.save()` | Changed in memory, not in DB |

### Correct 404 pattern
```python
    try:
        order = Order.objects.get(pk=pk)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=status.HTTP_404_NOT_FOUND)
    return Response(OrderSerializer(order).data)
```

### Mistake I made (watch for this)
```python
    except: Order.DoesNotExist          # ❌ colon in wrong place = catches everything
    return Response(..., status=404)    # ❌ not indented = runs EVERY time
```

---

## 4. Commands

```bash
# setup (once)
python3 -m venv .venv
source .venv/bin/activate
python -m pip install django djangorestframework

# run all tests
python manage.py test

# run ONE test (like Jest .only)
python manage.py test orders.tests.OrderApiTests.test_create_order_returns_201

# run tests by name pattern (like jest -t)
python manage.py test -k cancel
python manage.py test -k create -k filter

# show each test name + ok/FAIL
python manage.py test -k cancel -v 2
```

---

## 5. Debugging tips

- **FAIL** = code ran, wrong result. **ERROR** = code crashed.
- Read tracebacks **bottom-up**. Find the last line from *my* code, not Django's.
- `print()` in a view shows in test output.
- Print a model nicely:
  ```python
  from django.forms.models import model_to_dict
  print(model_to_dict(order))
  ```
- **404 on an object that exists + my print didn't show** → the view never ran → **check `urls.py`**.
- `refresh_from_db()` in a test → it's checking the DB → **did I call `.save()`?**

---

## 6. Q2 rules

1. Run tests first. Write down every failing test name.
2. Fix **one bug at a time**, then re-run the **full** suite.
3. **Never edit the tests.** They are the spec, and hidden tests will be used anyway.
4. Minimal diffs only. No refactors, no renames.
5. If the code is inconsistent with the rest of the repo, the code is the bug.
6. AI assistant prompts: give **file + function + test name + expected vs actual**, and ask for a minimal fix.
7. Before submitting: remove `print()` lines and unused imports.

## 7. My personal checklist
- [ ] **Cmd+S** before every test run
- [ ] Check the indent of every `except` / `return`
- [ ] Colon goes **after** `except SomeError:`
- [ ] Changed a model? → `.save()`
