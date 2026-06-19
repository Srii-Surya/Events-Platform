# apps/notifications/tasks.py
from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from apps.events.models import Enrollment
from apps.accounts.services.email_service import send_reminder_email

@shared_task
def send_event_reminder(enrollment_id):
    try:
        enrollment = Enrollment.objects.get(id=enrollment_id, status='ENROLLED')
        event = enrollment.event
        seeker = enrollment.seeker
        
        # Send reminder 1 hour before event starts
        if event.starts_at <= timezone.now() + timedelta(hours=1):
            send_reminder_email(
                seeker.email,
                event.title,
                event.starts_at
            )
            return f"Reminder sent to {seeker.email}"
        return "Too early for reminder"
    except Enrollment.DoesNotExist:
        return "Enrollment not found or canceled"

@shared_task
def schedule_follow_up_email(enrollment_id):
    # Schedule follow-up email 1 hour after enrollment
    from .models import FollowUpEmail
    FollowUpEmail.objects.create(
        enrollment_id=enrollment_id,
        scheduled_at=timezone.now() + timedelta(hours=1)
    )
    return f"Follow-up scheduled for enrollment {enrollment_id}"

@shared_task
def process_follow_up_emails():
    from .models import FollowUpEmail
    from apps.accounts.services.email_service import send_mail
    
    now = timezone.now()
    pending = FollowUpEmail.objects.filter(sent_at__isnull=True, scheduled_at__lte=now)
    
    for follow_up in pending:
        try:
            enrollment = follow_up.enrollment
            if enrollment.status == 'ENROLLED':
                subject = "Follow-up: How was your experience?"
                message = f"We hope you enjoyed {enrollment.event.title}!"
                
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [enrollment.seeker.email],
                    fail_silently=False,
                )
                follow_up.sent_at = timezone.now()
                follow_up.save()
        except Exception as e:
            logger.error(f"Failed to send follow-up: {str(e)}")