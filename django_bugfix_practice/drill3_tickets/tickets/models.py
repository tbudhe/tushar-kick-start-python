from django.db import models


class Agent(models.Model):
    username = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.username


class Ticket(models.Model):
    PRIORITIES = [("LOW", "Low"), ("MEDIUM", "Medium"), ("HIGH", "High")]
    STATUSES = [("OPEN", "Open"), ("CLOSED", "Closed")]

    title = models.CharField(max_length=200)
    priority = models.CharField(max_length=10, choices=PRIORITIES, default="LOW")
    status = models.CharField(max_length=10, choices=STATUSES, default="OPEN")
    assignee = models.ForeignKey(Agent, null=True, blank=True, on_delete=models.SET_NULL, related_name="tickets")
    created_at = models.DateTimeField(auto_now_add=True)
