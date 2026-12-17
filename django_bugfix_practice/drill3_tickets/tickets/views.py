from django.db.models import Count
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Ticket
from .serializers import TicketSerializer


@api_view(["GET", "POST"])
def ticket_list(request):
    if request.method == "GET":
        qs = Ticket.objects.all().order_by("-created_at")
        assignee = request.query_params.get("assignee")
        if assignee:
            qs = qs.filter(assignee__username=assignee)
        return Response(TicketSerializer(qs, many=True).data)

    serializer = TicketSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET"])
def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return Response(TicketSerializer(ticket).data)


@api_view(["POST"])
def ticket_close(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    if ticket:
        if ticket.status == "CLOSED":
            return Response({"detail": "already closed"},status=status.HTTP_400_BAD_REQUEST)
        ticket.status = "CLOSED"
        ticket.save()
        return Response(TicketSerializer(ticket).data,status=status.HTTP_200_OK)



@api_view(["GET"])
def ticket_stats(request):
    """Count of OPEN tickets per priority, e.g. {"HIGH": 2, "LOW": 1}."""
    rows = Ticket.objects.filter(status="OPEN").values("priority").annotate(total=Count("id"))
    return Response({row["priority"]: row["total"] for row in rows})
