from django import forms
from .models import Supplier, StockItem, InventoryTransaction

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = '__all__'


class StockItemForm(forms.ModelForm):
    class Meta:
        model = StockItem
        fields = ('name', 'quantity', 'unit', 'reorder_level', 'price_per_unit', 'supplier')


class InventoryTransactionForm(forms.ModelForm):
    class Meta:
        model = InventoryTransaction
        fields = ('stock_item', 'quantity', 'transaction_type', 'reason')
