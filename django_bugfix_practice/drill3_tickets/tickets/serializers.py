from rest_framework import serializers

from .models import Agent, Ticket


class TicketSerializer(serializers.ModelSerializer):
    assignee = serializers.SlugRelatedField(
        slug_field="username", queryset=Agent.objects.all(), required=False
    )

    class Meta:
        model = Ticket
        fields = ["id", "title", "priority", "status", "assignee", "created_at"]
        read_only_fields = ["id","status", "created_at"]
