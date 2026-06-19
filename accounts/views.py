from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import SignupSerializer
from .models import UserProfile, EmailOTP
from .utils import generate_otp, send_otp_email


class SignupView(APIView):

    def post(self, request):

        serializer = SignupSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        user = serializer.save()

        otp = generate_otp()

        EmailOTP.objects.create(
            user=user,
            otp=otp
        )

        send_otp_email(
            user.email,
            otp
        )

        return Response({
            "message": "OTP sent"
        })


class VerifyEmailView(APIView):

    def post(self, request):

        email = request.data.get("email")
        otp = request.data.get("otp")

        try:

            user = User.objects.get(
                email=email
            )

            otp_obj = EmailOTP.objects.filter(
                user=user
            ).latest('created_at')

        except:
            return Response(
                {"error": "invalid"},
                status=400
            )

        if otp_obj.is_expired():

            return Response(
                {"error": "expired"},
                status=400
            )

        if otp_obj.attempts >= 5:

            return Response(
                {"error": "max attempts"},
                status=400
            )

        otp_obj.attempts += 1
        otp_obj.save()

        if otp_obj.otp != otp:

            return Response(
                {"error": "wrong otp"},
                status=400
            )

        profile = user.userprofile

        profile.is_verified = True
        profile.save()

        return Response({
            "message": "verified"
        })
class ResendOTPView(APIView):

    def post(self, request):

        email = request.data.get(
            "email"
        )

        user = User.objects.get(
            email=email
        )

        otp = generate_otp()

        EmailOTP.objects.create(
            user=user,
            otp=otp
        )

        send_otp_email(
            email,
            otp
        )

        return Response({
            "message": "OTP sent again"
        })