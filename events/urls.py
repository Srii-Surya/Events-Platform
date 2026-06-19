from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import EventViewSet

router = DefaultRouter()
router.register(r'', EventViewSet, basename='events')

urlpatterns = [
    path('', include(router.urls)),
]

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Event
from .serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):

    serializer_class = EventSerializer
    queryset = Event.objects.all()
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        queryset = Event.objects.all()

        search = self.request.GET.get('search')

        if search:
            queryset = queryset.filter(
                title__icontains=search
            )

        return queryset

    def perform_create(self, serializer):

        serializer.save(
            facilitator=self.request.user
        )