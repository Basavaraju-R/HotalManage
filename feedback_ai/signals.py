from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import GuestFeedback
from .services import AISentimentService

@receiver(post_save, sender=GuestFeedback)
def auto_analyze_feedback_sentiment(sender, instance, created, **kwargs):
    if created:
        AISentimentService.analyze_text_sentiment(instance)
