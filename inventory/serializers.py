from rest_framework import serializers
from .models import Supplier, StockItem, InventoryTransaction

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'


class StockItemSerializer(serializers.ModelSerializer):
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    is_low = serializers.BooleanField(source='is_low_stock', read_only=True)

    class Meta:
        model = StockItem
        fields = ('id', 'name', 'quantity', 'unit', 'reorder_level', 'price_per_unit', 'supplier', 'supplier_name', 'is_low')


class InventoryTransactionSerializer(serializers.ModelSerializer):
    stock_item_name = serializers.CharField(source='stock_item.name', read_only=True)

    class Meta:
        model = InventoryTransaction
        fields = ('id', 'stock_item', 'stock_item_name', 'quantity', 'transaction_type', 'reason', 'created_at')
