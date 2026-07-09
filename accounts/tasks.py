# accounts/tasks.py
from celery import shared_task
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_welcome_email(user_id):
    logger.info(f"Sending welcome email notification to user ID {user_id}")
    return f"Welcome email sent to user {user_id}"
