from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Event
from .serializers import EventSerializer
from .permissions import IsFacilitator


class EventViewSet(
    viewsets.ModelViewSet
):

    serializer_class = EventSerializer

    queryset = Event.objects.all()

    permission_classes = [
        IsAuthenticated,
        IsFacilitator
    ]

    def get_queryset(self):

        queryset = Event.objects.all()

        search = self.request.GET.get(
            'search'
        )

        if search:

            queryset = queryset.filter(
                title__icontains=search
            )

        return queryset

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            facilitator=self.request.user
        )
def get_queryset(self):

    queryset = Event.objects.all()

    if self.request.user.userprofile.role == "FACILITATOR":

        queryset = queryset.filter(
            facilitator=self.request.user
        )

    search = self.request.GET.get(
        "search"
    )

    if search:

        queryset = queryset.filter(
            title__icontains=search
        )

    return queryset