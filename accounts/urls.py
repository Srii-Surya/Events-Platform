from django.urls import path
from .views import SignupView
from .views import VerifyEmailView,ResendOTPView

urlpatterns = [
    path(
        'signup/',
        SignupView.as_view()
    ),
    path(
        'verify-email/',
        VerifyEmailView.as_view()
    ),
    path(
    'resend-otp/',
    ResendOTPView.as_view()
),
]