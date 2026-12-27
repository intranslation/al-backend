import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from caminhu.models import Calendar, User
from tests.factories import CalendarFactory, UserFactory

pytestmark = pytest.mark.django_db

URL = reverse("calendar-list")
PAYLOAD = {"name": "January", "start_date": "2027-01-01", "end_date": "2027-01-31"}


@pytest.fixture
def user() -> User:
    return UserFactory.create()


@pytest.fixture
def client(user: User) -> APIClient:
    client = APIClient()
    client.force_authenticate(user)
    return client


def test_anonymous_users_are_rejected() -> None:
    client = APIClient()

    assert client.get(URL).status_code == status.HTTP_403_FORBIDDEN
    assert client.post(URL, PAYLOAD).status_code == status.HTTP_403_FORBIDDEN
    assert not Calendar.objects.exists()


def test_create_returns_the_new_calendar(client: APIClient, user: User) -> None:
    response = client.post(URL, PAYLOAD)

    assert response.status_code == status.HTTP_201_CREATED
    calendar = Calendar.objects.get()
    assert calendar.owner == user
    assert response.json() == {"id": calendar.pk, **PAYLOAD}


def test_create_ignores_an_owner_sent_by_the_client(client: APIClient, user: User) -> None:
    other = UserFactory.create()

    response = client.post(URL, {**PAYLOAD, "owner": other.pk})

    assert response.status_code == status.HTTP_201_CREATED
    assert Calendar.objects.get().owner == user


@pytest.mark.parametrize(
    ("change", "field"),
    [
        ({"name": ""}, "name"),
        ({"start_date": "not-a-date"}, "start_date"),
        ({"end_date": "2026-12-31"}, "end_date"),
    ],
)
def test_create_reports_invalid_fields(
    client: APIClient, change: dict[str, str], field: str
) -> None:
    response = client.post(URL, {**PAYLOAD, **change})

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert list(response.json()) == [field]
    assert not Calendar.objects.exists()


def test_list_returns_only_the_users_calendars(client: APIClient, user: User) -> None:
    mine = CalendarFactory.create(owner=user)
    CalendarFactory.create()

    response = client.get(URL)

    assert response.status_code == status.HTTP_200_OK
    assert [item["id"] for item in response.json()] == [mine.pk]
