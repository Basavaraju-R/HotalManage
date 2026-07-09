from django.test import TestCase
from .models import Supplier, StockItem
from .services import StockService

class InventoryTests(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(name='Global Food Corp')
        self.item = StockItem.objects.create(
            name='Rice Bag 25kg',
            quantity=5.00,
            unit='pcs',
            reorder_level=10.00,
            price_per_unit=30.00,
            supplier=self.supplier
        )

    def test_stock_replenish(self):
        StockService.adjust_stock(self.item.id, 10, 'IN', 'Monthly supply')
        self.item.refresh_from_db()
        self.assertEqual(self.item.quantity, 15.00)
        self.assertFalse(self.item.is_low_stock())

    def test_stock_consumption(self):
        StockService.adjust_stock(self.item.id, 2, 'OUT', 'Kitchen consumption')
        self.item.refresh_from_db()
        self.assertEqual(self.item.quantity, 3.00)
        self.assertTrue(self.item.is_low_stock())
