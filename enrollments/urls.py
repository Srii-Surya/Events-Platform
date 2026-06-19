from django.urls import path

from .views import (
    EnrollEventView,
    MyEnrollmentsView,
    MyEventsView
)

urlpatterns = [
    path(
        '<int:event_id>/',
        EnrollEventView.as_view(),
        name='enroll-event'
    ),

    path(
        'my-enrollments/',
        MyEnrollmentsView.as_view(),
        name='my-enrollments'
    ),

    path(
        'my-events/',
        MyEventsView.as_view(),
        name='my-events'
    ),
]