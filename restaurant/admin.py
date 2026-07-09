from django.contrib import admin
from .models import Table, MenuCategory, MenuItem, Order, OrderItem, RestaurantBill

admin.site.register(Table)
admin.site.register(MenuCategory)
admin.site.register(MenuItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(RestaurantBill)
