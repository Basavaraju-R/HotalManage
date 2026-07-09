from rest_framework import serializers
from .models import Table, MenuCategory, MenuItem, Order, OrderItem, RestaurantBill

class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = '__all__'


class MenuItemSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = MenuItem
        fields = ('id', 'category', 'category_name', 'name', 'description', 'price', 'is_available')


class OrderItemSerializer(serializers.ModelSerializer):
    menu_item_name = serializers.CharField(source='menu_item.name', read_only=True)
    menu_item_price = serializers.DecimalField(source='menu_item.price', max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ('id', 'menu_item', 'menu_item_name', 'menu_item_price', 'quantity', 'notes')


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    table_number = serializers.CharField(source='table.table_number', read_only=True)
    waiter_username = serializers.CharField(source='waiter.username', read_only=True)

    class Meta:
        model = Order
        fields = ('id', 'table', 'table_number', 'waiter', 'waiter_username', 'status', 'items', 'created_at')


class RestaurantBillSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantBill
        fields = '__all__'
