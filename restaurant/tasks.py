from celery import shared_task
import logging

logger = logging.getLogger(__name__)

@shared_task
def notify_kitchen_new_order(order_id):
    logger.info(f"Notifying kitchen staff of new Order ID {order_id}")
    return f"Kitchen notified for order {order_id}"
