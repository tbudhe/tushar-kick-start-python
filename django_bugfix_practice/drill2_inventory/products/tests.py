from decimal import Decimal

from rest_framework.test import APITestCase

from .models import Product


class ProductApiTests(APITestCase):
    def setUp(self):
        self.mug = Product.objects.create(sku="MUG-1", name="Coffee Mug", price=Decimal("10.00"), stock=5)
        self.pen = Product.objects.create(sku="PEN-1", name="Blue Pen", price=Decimal("2.50"), stock=100)

    # ---------- create ----------
    def test_create_product_returns_sku(self):
        res = self.client.post("/api/products/", {"sku": "CAP-1", "name": "Cap", "price": "15.00", "stock": 3}, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["sku"], "CAP-1")

    def test_create_product_rejects_duplicate_sku(self):
        res = self.client.post("/api/products/", {"sku": "MUG-1", "name": "Other Mug", "price": "9.00"}, format="json")
        self.assertEqual(res.status_code, 400)

    # ---------- list ----------
    def test_list_products(self):
        res = self.client.get("/api/products/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 2)

    def test_search_is_case_insensitive(self):
        res = self.client.get("/api/products/?q=mug")
        self.assertEqual([p["name"] for p in res.data], ["Coffee Mug"])

    def test_max_price_includes_exact_price(self):
        res = self.client.get("/api/products/?max_price=10.00")
        self.assertEqual(len(res.data), 2)

    # ---------- detail ----------
    def test_get_missing_product_returns_404(self):
        res = self.client.get("/api/products/999/")
        self.assertEqual(res.status_code, 404)

    def test_patch_only_price(self):
        res = self.client.patch(f"/api/products/{self.mug.id}/", {"price": "12.00"}, format="json")
        self.assertEqual(res.status_code, 200)
        self.mug.refresh_from_db()
        self.assertEqual(self.mug.price, Decimal("12.00"))
        self.assertEqual(self.mug.name, "Coffee Mug")

    def test_delete_returns_204(self):
        res = self.client.delete(f"/api/products/{self.pen.id}/")
        self.assertEqual(res.status_code, 204)
        self.assertFalse(Product.objects.filter(pk=self.pen.id).exists())

    # ---------- restock ----------
    def test_restock_adds_stock(self):
        res = self.client.post(f"/api/products/{self.mug.id}/restock/", {"amount": 10}, format="json")
        self.assertEqual(res.status_code, 200)
        self.mug.refresh_from_db()
        self.assertEqual(self.mug.stock, 15)

    def test_restock_rejects_zero_amount(self):
        res = self.client.post(f"/api/products/{self.mug.id}/restock/", {"amount": 0}, format="json")
        self.assertEqual(res.status_code, 400)
