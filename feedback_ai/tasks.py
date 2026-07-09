from celery import shared_task
from .models import GuestFeedback
from .services import AISentimentService
import logging

logger = logging.getLogger(__name__)

@shared_task
def queue_feedback_analysis(feedback_id):
    logger.info(f"Queuing background analysis for Feedback ID {feedback_id}")
    try:
        feedback = GuestFeedback.objects.get(pk=feedback_id)
        AISentimentService.analyze_text_sentiment(feedback)
        return f"Successfully analyzed feedback {feedback_id}"
    except Exception as e:
        logger.error(f"Failed to analyze feedback {feedback_id}: {e}")
        return str(e)
