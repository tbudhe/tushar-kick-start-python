from datetime import timedelta

from django.utils import timezone
from rest_framework.test import APITestCase

from .models import Agent, Ticket


class TicketApiTests(APITestCase):
    def setUp(self):
        self.alice = Agent.objects.create(username="alice")
        self.bob = Agent.objects.create(username="bob")
        now = timezone.now()
        self.old = Ticket.objects.create(title="Old bug", priority="HIGH", assignee=self.alice)
        self.mid = Ticket.objects.create(title="Mid bug", priority="LOW", assignee=self.bob)
        self.new = Ticket.objects.create(title="New bug", priority="HIGH", assignee=self.alice)
        # force distinct timestamps
        Ticket.objects.filter(pk=self.old.pk).update(created_at=now - timedelta(days=2))
        Ticket.objects.filter(pk=self.mid.pk).update(created_at=now - timedelta(days=1))
        Ticket.objects.filter(pk=self.new.pk).update(created_at=now)

    # ---------- list ----------
    def test_list_newest_first(self):
        res = self.client.get("/api/tickets/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual([t["title"] for t in res.data], ["New bug", "Mid bug", "Old bug"])

    def test_list_filter_by_assignee_username(self):
        res = self.client.get("/api/tickets/?assignee=alice")
        self.assertEqual(res.status_code, 200)
        self.assertEqual({t["title"] for t in res.data}, {"Old bug", "New bug"})

    # ---------- create ----------
    def test_create_returns_201_and_assignee_username(self):
        res = self.client.post(
            "/api/tickets/", {"title": "Login fails", "priority": "MEDIUM", "assignee": "bob"}, format="json"
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["assignee"], "bob")
        self.assertEqual(Ticket.objects.get(title="Login fails").assignee, self.bob)

    def test_create_ignores_client_status(self):
        res = self.client.post(
            "/api/tickets/", {"title": "Sneaky", "priority": "LOW", "status": "CLOSED"}, format="json"
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["status"], "OPEN")

    def test_create_invalid_priority_returns_400(self):
        res = self.client.post("/api/tickets/", {"title": "Bad", "priority": "URGENT"}, format="json")
        self.assertEqual(res.status_code, 400)

    # ---------- detail ----------
    def test_detail_returns_ticket(self):
        res = self.client.get(f"/api/tickets/{self.mid.pk}/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data["title"], "Mid bug")

    def test_detail_missing_returns_404(self):
        res = self.client.get("/api/tickets/9999/")
        self.assertEqual(res.status_code, 404)

    # ---------- close ----------
    def test_close_sets_closed_in_db(self):
        res = self.client.post(f"/api/tickets/{self.old.pk}/close/")
        self.assertEqual(res.status_code, 200)
        self.old.refresh_from_db()
        self.assertEqual(self.old.status, "CLOSED")

    def test_close_already_closed_returns_400(self):
        Ticket.objects.filter(pk=self.mid.pk).update(status="CLOSED")
        res = self.client.post(f"/api/tickets/{self.mid.pk}/close/")
        self.assertEqual(res.status_code, 400)

    def test_close_missing_returns_404(self):
        res = self.client.post("/api/tickets/9999/close/")
        self.assertEqual(res.status_code, 404)

    # ---------- stats ----------
    def test_stats_counts_open_by_priority(self):
        Ticket.objects.filter(pk=self.old.pk).update(status="CLOSED")
        res = self.client.get("/api/tickets/stats/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data, {"HIGH": 1, "LOW": 1})
