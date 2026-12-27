from rest_framework import serializers

from caminhu.models import Calendar


class CalendarSerializer(serializers.ModelSerializer[Calendar]):
    class Meta:
        model = Calendar
        fields = ["id", "name", "start_date", "end_date"]
