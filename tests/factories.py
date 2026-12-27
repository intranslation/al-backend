from datetime import date

from factory.declarations import Sequence, SubFactory
from factory.django import DjangoModelFactory, Password

from caminhu.models import Calendar, User


class UserFactory(DjangoModelFactory[User]):
    class Meta:
        model = User

    username = Sequence(lambda n: f"user{n}")
    password = Password("test-password")


class CalendarFactory(DjangoModelFactory[Calendar]):
    class Meta:
        model = Calendar

    owner = SubFactory(UserFactory)
    name = Sequence(lambda n: f"Calendar {n}")
    start_date = date(2027, 1, 1)
    end_date = date(2027, 1, 31)
