from rest_framework import serializers
from .models import Event
from django.utils import timezone

class EventSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Event

        fields = "__all__"

        read_only_fields = [
            "facilitator"
        ]
def validate_event_date(
    self,
    value
):

    if value <= timezone.now():

        raise serializers.ValidationError(
            "Event date must be future"
        )

    return value