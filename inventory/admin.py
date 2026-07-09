from django.contrib import admin
from .models import Supplier, StockItem, InventoryTransaction

admin.site.register(Supplier)
admin.site.register(StockItem)
admin.site.register(InventoryTransaction)
