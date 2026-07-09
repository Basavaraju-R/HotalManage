from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import StockItem
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=StockItem)
def check_stock_reorder_trigger(sender, instance, **kwargs):
    if instance.is_low_stock():
        logger.warning(f"CRITICAL: Stock item '{instance.name}' is running low! Current qty: {instance.quantity} {instance.unit} (Reorder level: {instance.reorder_level})")
