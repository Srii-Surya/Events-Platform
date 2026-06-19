# apps/accounts/services/email_service.py
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

def send_otp_email(email, otp):
    try:
        subject = "Verify your email address"
        message = f"Your OTP for email verification is: {otp}\nThis OTP is valid for 5 minutes."
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )
        logger.info(f"OTP email sent to {email}")
    except Exception as e:
        logger.error(f"Failed to send OTP email to {email}: {str(e)}")
        raise

def send_enrollment_confirmation(email, event_title, event_starts_at):
    try:
        subject = f"Enrollment Confirmation: {event_title}"
        message = f"You have successfully enrolled in {event_title}.\n"
        message += f"Event starts at: {event_starts_at}"
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )
    except Exception as e:
        logger.error(f"Failed to send enrollment confirmation to {email}: {str(e)}")

def send_reminder_email(email, event_title, event_starts_at):
    try:
        subject = f"Reminder: {event_title} starts in 1 hour"
        message = f"This is a reminder that {event_title} starts at {event_starts_at}."
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )
    except Exception as e:
        logger.error(f"Failed to send reminder email to {email}: {str(e)}")