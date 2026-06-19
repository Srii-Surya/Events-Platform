from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Event(models.Model):

    facilitator = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    location = models.CharField(
        max_length=255
    )

    event_date = models.DateTimeField()

    capacity = models.PositiveIntegerField(
        default=50
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title