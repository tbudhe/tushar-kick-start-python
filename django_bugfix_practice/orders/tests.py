from decimal import Decimal
from rest_framework.test import APITestCase
from .models import Order


class OrderApiTests(APITestCase):
    def setUp(self):
        self.pending = Order.objects.create(customer="alice", quantity=2, unit_price=Decimal("10.00"))
        self.shipped = Order.objects.create(
            customer="bob", quantity=1, unit_price=Decimal("5.00"), status="SHIPPED"
        )

    # ---------- create ----------
    def test_create_order_returns_201(self):
        res = self.client.post("/api/orders/", {"customer": "carol", "quantity": 3, "unit_price": "4.00"}, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["total_price"], "12.00")

    def test_create_order_rejects_zero_quantity(self):
        res = self.client.post("/api/orders/", {"customer": "carol", "quantity": 0, "unit_price": "4.00"}, format="json")
        self.assertEqual(res.status_code, 400)

    def test_create_order_rejects_negative_quantity(self):
        res = self.client.post("/api/orders/", {"customer": "carol", "quantity": -1, "unit_price": "4.00"}, format="json")
        self.assertEqual(res.status_code, 400)

    # ---------- list ----------
    def test_list_orders(self):
        res = self.client.get("/api/orders/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 2)

    def test_list_filter_by_status(self):
        res = self.client.get("/api/orders/?status=SHIPPED")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 1)
        self.assertEqual(res.data[0]["customer"], "bob")

    # ---------- detail ----------
    def test_get_order(self):
        res = self.client.get(f"/api/orders/{self.pending.id}/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data["customer"], "alice")

    def test_get_missing_order_returns_404(self):
        res = self.client.get("/api/orders/9999/")
        self.assertEqual(res.status_code, 404)

    # ---------- cancel ----------
    def test_cancel_pending_order_is_saved(self):
        res = self.client.post(f"/api/orders/{self.pending.id}/cancel/")
        self.assertEqual(res.status_code, 200)
        self.pending.refresh_from_db()
        self.assertEqual(self.pending.status, "CANCELLED")

    def test_cannot_cancel_shipped_order(self):
        res = self.client.post(f"/api/orders/{self.shipped.id}/cancel/")
        self.assertEqual(res.status_code, 400)

    def test_cancel_missing_order_returns_404(self):
        res = self.client.post("/api/orders/9999/cancel/")
        self.assertEqual(res.status_code, 404)
