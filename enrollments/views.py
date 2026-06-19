from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Enrollment
from events.models import Event


class EnrollEventView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, event_id):

        try:
            event = Event.objects.get(id=event_id)
        except Event.DoesNotExist:
            return Response(
                {"error": "Event not found"},
                status=404
            )

        if Enrollment.objects.filter(
            user=request.user,
            event=event
        ).exists():

            return Response(
                {"error": "Already enrolled"},
                status=400
            )

        count = Enrollment.objects.filter(
            event=event
        ).count()

        if hasattr(event, "capacity") and count >= event.capacity:

            return Response(
                {"error": "Event full"},
                status=400
            )

        Enrollment.objects.create(
            user=request.user,
            event=event
        )

        return Response({
            "message": "Enrolled successfully"
        })


class MyEnrollmentsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        enrollments = Enrollment.objects.filter(
            user=request.user
        )

        data = []

        for e in enrollments:
            data.append({
                "event": e.event.title,
                "location": e.event.location,
                "date": e.event.event_date
            })

        return Response(data)


class MyEventsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        events = Event.objects.filter(
            facilitator=request.user
        )

        data = []

        for event in events:
            data.append({
                "title": event.title,
                "enrollments": Enrollment.objects.filter(
                    event=event
                ).count()
            })

        return Response(data)