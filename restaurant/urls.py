from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.menu_list, name='menu_list'),
    path('orders/', views.active_orders, name='active_orders'),
    path('orders/create/', views.create_order, name='create_order'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),
    path('orders/<int:order_id>/pay/', views.pay_bill, name='pay_bill'),
    path('kitchen/', views.kitchen_board, name='kitchen_board'),
]
