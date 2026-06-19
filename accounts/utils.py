import random
from django.core.mail import send_mail


def generate_otp():
    return str(random.randint(100000, 999999))


def send_otp_email(email, otp):
    send_mail(
        subject='Email Verification',
        message=f'Your OTP is {otp}',
        from_email='admin@test.com',
        recipient_list=[email],
        fail_silently=False
    )