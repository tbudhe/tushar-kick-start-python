from django.urls import path

from . import views

urlpatterns = [
    path("tickets/", views.ticket_list),
    path("tickets/stats/", views.ticket_stats),
    path("tickets/<str:pk>/", views.ticket_detail),
    path("tickets/<int:pk>/close/", views.ticket_close),
]
