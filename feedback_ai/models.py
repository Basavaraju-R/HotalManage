from django.db import models
from django.conf import settings

class GuestFeedback(models.Model):
    guest = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='feedbacks')
    feedback_text = models.TextField()
    rating = models.PositiveIntegerField(default=5)  # 1 to 5 stars
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback by {self.guest.username} - Rating: {self.rating}"


class AISentimentReport(models.Model):
    SENTIMENT_CHOICES = (
        ('POSITIVE', 'Positive'),
        ('NEUTRAL', 'Neutral'),
        ('NEGATIVE', 'Negative'),
    )

    feedback = models.OneToOneField(GuestFeedback, on_delete=models.CASCADE, related_name='sentiment_report')
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES, default='NEUTRAL')
    confidence_score = models.DecimalField(max_digits=5, decimal_places=4, default=0.5000)
    key_phrases = models.TextField(blank=True, null=True)  # Comma separated
    processed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AI Sentiment: {self.sentiment} ({self.confidence_score*100:.1f}%)"
