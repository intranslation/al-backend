"""Checks that the project itself is wired up correctly."""

import pytest
from django.test import Client
from django.urls import reverse

from tests.factories import UserFactory


@pytest.mark.django_db
def test_user_password_is_stored_hashed() -> None:
    user = UserFactory.create()

    assert user.password != "test-password"
    assert user.check_password("test-password")


@pytest.mark.django_db
def test_api_documentation_loads(client: Client) -> None:
    assert client.get(reverse("schema-swagger-ui")).status_code == 200

    schema = client.get(reverse("schema-json", kwargs={"format": ".json"}))
    assert schema.status_code == 200
    assert "calendars" in schema.content.decode()
