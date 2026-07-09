from celery import shared_task
from .models import StockItem
import logging

logger = logging.getLogger(__name__)

@shared_task
def scan_low_stock_items():
    low_stock_list = []
    for item in StockItem.objects.all():
        if item.is_low_stock():
            low_stock_list.append(item.name)
            
    if low_stock_list:
        logger.warning(f"Daily low stock report: {', '.join(low_stock_list)} are below safety threshold.")
        return f"Identified {len(low_stock_list)} low stock items"
    return "All stock levels healthy"
