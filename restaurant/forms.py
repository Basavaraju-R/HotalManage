from django import forms
from .models import Table, MenuItem, Order, OrderItem

class TableForm(forms.ModelForm):
    class Meta:
        model = Table
        fields = '__all__'


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = '__all__'


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ('table', 'status')


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ('menu_item', 'quantity', 'notes')
