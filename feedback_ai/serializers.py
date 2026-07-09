from rest_framework import serializers
from .models import GuestFeedback, AISentimentReport

class AISentimentReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = AISentimentReport
        fields = '__all__'


class GuestFeedbackSerializer(serializers.ModelSerializer):
    sentiment_report = AISentimentReportSerializer(read_only=True)
    guest_username = serializers.CharField(source='guest.username', read_only=True)

    class Meta:
        model = GuestFeedback
        fields = ('id', 'guest', 'guest_username', 'feedback_text', 'rating', 'sentiment_report', 'created_at')
