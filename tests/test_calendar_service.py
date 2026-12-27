from datetime import date

import pytest
from django.core.exceptions import ValidationError

from caminhu.models import Calendar
from caminhu.services import create_calendar, list_calendars
from tests.factories import CalendarFactory, UserFactory

pytestmark = pytest.mark.django_db


def test_create_calendar_saves_it_for_the_owner() -> None:
    owner = UserFactory.create()

    calendar = create_calendar(
        owner=owner, name="January", start_date=date(2027, 1, 1), end_date=date(2027, 1, 31)
    )

    saved = Calendar.objects.get()
    assert saved == calendar
    assert saved.owner == owner
    assert saved.name == "January"
    assert saved.start_date == date(2027, 1, 1)
    assert saved.end_date == date(2027, 1, 31)


def test_create_calendar_accepts_a_single_day() -> None:
    day = date(2027, 1, 1)

    create_calendar(owner=UserFactory.create(), name="One day", start_date=day, end_date=day)

    assert Calendar.objects.count() == 1


def test_create_calendar_rejects_end_before_start() -> None:
    with pytest.raises(ValidationError) as error:
        create_calendar(
            owner=UserFactory.create(),
            name="Backwards",
            start_date=date(2027, 1, 2),
            end_date=date(2027, 1, 1),
        )

    assert "end_date" in error.value.message_dict
    assert not Calendar.objects.exists()


def test_list_calendars_returns_only_the_owners_in_date_order() -> None:
    owner = UserFactory.create()
    later = CalendarFactory.create(owner=owner, start_date=date(2027, 1, 10))
    earlier = CalendarFactory.create(owner=owner, start_date=date(2027, 1, 5))
    CalendarFactory.create()

    assert list(list_calendars(owner=owner)) == [earlier, later]
