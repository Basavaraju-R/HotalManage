from django.db import models
from hotel.models import Booking, Room
from restaurant.models import Order, Table
from inventory.models import StockItem
from feedback_ai.models import AISentimentReport

class ExecutiveDashboardService:
    @staticmethod
    def get_summary_metrics():
        """
        Gathers platform metrics across hotel, restaurant, stock, and feedback.
        """
        metrics = {
            'hotel': {
                'active_bookings': Booking.objects.filter(status='CHECKED_IN').count(),
                'available_rooms': Room.objects.filter(status='AVAILABLE').count(),
                'occupancy_rate': 0.00
            },
            'restaurant': {
                'pending_orders': Order.objects.filter(status__in=['PENDING', 'PREPARING', 'READY']).count(),
                'occupied_tables': Table.objects.filter(status='OCCUPIED').count(),
            },
            'inventory': {
                'low_stock_count': 0
            },
            'feedback': {
                'positive_percentage': 0.00
            }
        }
        
        # Calculate hotel occupancy rate
        total_rooms = Room.objects.count()
        if total_rooms > 0:
            occupied = Room.objects.filter(status='OCCUPIED').count()
            metrics['hotel']['occupancy_rate'] = (occupied / total_rooms) * 100
            
        # Calculate low stock count
        low_count = 0
        for item in StockItem.objects.all():
            if item.is_low_stock():
                low_count += 1
        metrics['inventory']['low_stock_count'] = low_count

        # Calculate positive review ratio
        total_reports = AISentimentReport.objects.count()
        if total_reports > 0:
            positive_reports = AISentimentReport.objects.filter(sentiment='POSITIVE').count()
            metrics['feedback']['positive_percentage'] = (positive_reports / total_reports) * 100

        return metrics
