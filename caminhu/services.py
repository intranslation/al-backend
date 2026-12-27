"""Business rules. Services know nothing about HTTP, so they can be used from anywhere."""

from datetime import date

from django.core.exceptions import ValidationError
from django.db.models import QuerySet

from caminhu.models import Calendar, User


def list_calendars(*, owner: User) -> QuerySet[Calendar]:
    return Calendar.objects.filter(owner=owner).order_by("start_date", "id")


def create_calendar(*, owner: User, name: str, start_date: date, end_date: date) -> Calendar:
    if end_date < start_date:
        raise ValidationError({"end_date": "End date can't be before the start date."})
    return Calendar.objects.create(owner=owner, name=name, start_date=start_date, end_date=end_date)
