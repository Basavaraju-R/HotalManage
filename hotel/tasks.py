from celery import shared_task
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_checkout_reminder(booking_id):
    logger.info(f"Sending check-out notification for booking ID {booking_id}")
    return f"Reminder sent for booking {booking_id}"
