from .models import Order, RestaurantBill
from decimal import Decimal

class RestaurantBillingService:
    @staticmethod
    def calculate_bill(order_id, tax_rate=0.08, service_charge_rate=0.10):
        """
        Calculates or updates the bill for an order.
        """
        order = Order.objects.get(pk=order_id)
        subtotal = Decimal('0.00')
        
        for item in order.items.all():
            subtotal += item.menu_item.price * item.quantity

        tax = subtotal * Decimal(str(tax_rate))
        service_charge = subtotal * Decimal(str(service_charge_rate))
        total_amount = subtotal + tax + service_charge

        bill, created = RestaurantBill.objects.update_or_create(
            order=order,
            defaults={
                'subtotal': subtotal,
                'tax': tax,
                'service_charge': service_charge,
                'total_amount': total_amount
            }
        )
        return bill
