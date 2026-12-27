from django.urls import path

from caminhu.views import CalendarListCreateView

urlpatterns = [
    path("calendars/", CalendarListCreateView.as_view(), name="calendar-list"),
]
