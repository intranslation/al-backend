"""HTTP layer. Views handle requests and responses, and leave business rules to services."""

from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.models import QuerySet
from rest_framework.exceptions import NotAuthenticated, ValidationError
from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.serializers import BaseSerializer, as_serializer_error

from caminhu.models import Calendar, User
from caminhu.serializers import CalendarSerializer
from caminhu.services import create_calendar, list_calendars


class CalendarListCreateView(ListCreateAPIView[Calendar]):
    """List the current user's calendars, or create one."""

    serializer_class = CalendarSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self) -> QuerySet[Calendar]:
        if getattr(self, "swagger_fake_view", False):
            return Calendar.objects.none()
        return list_calendars(owner=self._current_user())

    def perform_create(self, serializer: BaseSerializer[Calendar]) -> None:
        try:
            serializer.instance = create_calendar(
                owner=self._current_user(), **serializer.validated_data
            )
        except DjangoValidationError as error:
            raise ValidationError(as_serializer_error(error)) from error

    def _current_user(self) -> User:
        user = self.request.user
        if not isinstance(user, User):
            raise NotAuthenticated
        return user
