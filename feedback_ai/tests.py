from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import GuestFeedback
from .services import AISentimentService

User = get_user_model()

class FeedbackAITests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='feedback_user',
            password='password123',
            role='GUEST'
        )

    def test_positive_feedback_analysis(self):
        feedback = GuestFeedback.objects.create(
            guest=self.user,
            feedback_text="The hotel rooms were extremely clean and the staff was friendly. Loved the breakfast!",
            rating=5
        )
        # Signal triggers analysis automatically
        report = feedback.sentiment_report
        
        self.assertEqual(report.sentiment, 'POSITIVE')
        self.assertGreater(report.confidence_score, 0.5000)

    def test_negative_feedback_analysis(self):
        feedback = GuestFeedback.objects.create(
            guest=self.user,
            feedback_text="Dirty room, rude service, and the soup was terrible.",
            rating=1
        )
        report = feedback.sentiment_report
        
        self.assertEqual(report.sentiment, 'NEGATIVE')
        self.assertGreater(report.confidence_score, 0.5000)
