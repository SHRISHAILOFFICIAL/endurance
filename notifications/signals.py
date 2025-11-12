from django.db.models.signals import post_save
from django.dispatch import receiver
from shifts.models import Volunteer
from .models import Notification

@receiver(post_save, sender=Volunteer)
def volunteer_status_changed(sender, instance, created, **kwargs):
    if not created:
        if instance.status == 'approved':
            Notification.objects.create(
                user=instance.user,
                message=f"Your application for '{instance.shift.title}' was approved."
            )
