from django.urls import path
from . import views

urlpatterns = [
    path('stock/', views.stock_list, name='stock_list'),
    path('suppliers/', views.supplier_list, name='supplier_list'),
    path('transactions/', views.transaction_history, name='transaction_history'),
]
