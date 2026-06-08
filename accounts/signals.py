from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User, Profile


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    """
    Automatically create a profile
    whenever a new user is created.
    """
    if created:
        Profile.objects.create(user=instance)