from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Table, MenuCategory, MenuItem, Order, OrderItem
from .services import RestaurantBillingService

User = get_user_model()

class RestaurantBillingTests(TestCase):
    def setUp(self):
        self.table = Table.objects.create(table_number='T5', capacity=4)
        self.category = MenuCategory.objects.create(name='Main Course')
        self.item1 = MenuItem.objects.create(
            category=self.category,
            name='Grilled Salmon',
            price=25.00
        )
        self.item2 = MenuItem.objects.create(
            category=self.category,
            name='Truffle Fries',
            price=10.00
        )
        self.waiter = User.objects.create_user(
            username='waiter1',
            password='password123',
            role='WAITER'
        )

    def test_bill_calculation(self):
        order = Order.objects.create(table=self.table, waiter=self.waiter)
        OrderItem.objects.create(order=order, menu_item=self.item1, quantity=2)
        OrderItem.objects.create(order=order, menu_item=self.item2, quantity=1)
        
        # Subtotal: 25*2 + 10*1 = 60.00
        # Tax: 60 * 0.08 = 4.80
        # Service Charge: 60 * 0.10 = 6.00
        # Total: 70.80
        bill = RestaurantBillingService.calculate_bill(order.id, tax_rate=0.08, service_charge_rate=0.10)
        
        self.assertEqual(bill.subtotal, 60.00)
        self.assertEqual(bill.tax, 4.80)
        self.assertEqual(bill.service_charge, 6.00)
        self.assertEqual(bill.total_amount, 70.80)
