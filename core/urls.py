from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView
)
from accounts.jwt_view import EmailTokenView

urlpatterns = [

    # Django Admin
    path(
        'admin/',
        admin.site.urls
    ),

    # Auth APIs
    path(
        'auth/',
        include('accounts.urls')
    ),

    # JWT Login
    path(
        'api/token/',
        TokenObtainPairView.as_view(),
        name='token_obtain_pair'
    ),

    # JWT Refresh
    path(
        'api/token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    # Events APIs
    path(
        'events/',
        include('events.urls')
    ),

    # Enrollment APIs
    path(
        'enrollments/',
        include('enrollments.urls')
    ),
    path(
        'api/schema/',
        SpectacularAPIView.as_view()
    ),
    path(
        'api/docs/',
        SpectacularSwaggerView.as_view(
            url_name='schema')
    ),
    path(
        'api/token/',
        EmailTokenView.as_view(),
        name='token_obtain_pair'
    ),
]