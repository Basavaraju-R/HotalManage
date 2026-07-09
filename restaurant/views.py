from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Table, MenuItem, Order, OrderItem, RestaurantBill
from .forms import OrderForm, OrderItemForm
from .services import RestaurantBillingService

@login_required
def menu_list(request):
    items = MenuItem.objects.filter(is_available=True).select_related('category')
    return render(request, 'restaurant/menu_list.html', {'items': items})


@login_required
def active_orders(request):
    orders = Order.objects.exclude(status='PAID').order_index_by('-created_at') if hasattr(Order.objects, 'order_index_by') else Order.objects.exclude(status='PAID').order_by('-created_at')
    return render(request, 'restaurant/active_orders.html', {'orders': orders})


@login_required
def create_order(request):
    if request.method == 'POST':
        table_id = request.POST.get('table_id')
        table = get_object_or_404(Table, pk=table_id) if table_id else None
        
        order = Order.objects.create(table=table, waiter=request.user, status='PENDING')
        
        # Parse items added
        item_ids = request.POST.getlist('menu_items')
        quantities = request.POST.getlist('quantities')
        notes = request.POST.getlist('notes')
        
        for idx, item_id in enumerate(item_ids):
            qty = int(quantities[idx]) if quantities[idx] else 1
            if qty > 0:
                menu_item = get_object_or_404(MenuItem, pk=item_id)
                OrderItem.objects.create(
                    order=order,
                    menu_item=menu_item,
                    quantity=qty,
                    notes=notes[idx] if idx < len(notes) else ""
                )
        
        RestaurantBillingService.calculate_bill(order.id)
        messages.success(request, f"Order #{order.id} placed successfully.")
        return redirect('order_detail', order_id=order.id)
        
    tables = Table.objects.filter(status='AVAILABLE')
    menu_items = MenuItem.objects.filter(is_available=True)
    return render(request, 'restaurant/create_order.html', {'tables': tables, 'menu_items': menu_items})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    bill, created = RestaurantBill.objects.get_or_create(
        order=order,
        defaults={'subtotal': 0.00, 'tax': 0.00, 'service_charge': 0.00, 'total_amount': 0.00}
    )
    return render(request, 'restaurant/order_detail.html', {'order': order, 'bill': bill})


@login_required
def kitchen_board(request):
    orders = Order.objects.filter(status__in=['PENDING', 'PREPARING', 'READY'])
    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        status = request.POST.get('status')
        order = get_object_or_404(Order, pk=order_id)
        order.status = status
        order.save()
        messages.success(request, f"Order #{order.id} status updated to {status}.")
        return redirect('kitchen_board')
        
    return render(request, 'restaurant/kitchen_board.html', {'orders': orders})


@login_required
def pay_bill(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    bill = get_object_or_404(RestaurantBill, order=order)
    bill.is_paid = True
    bill.save()
    
    order.status = 'PAID'
    order.save()
    
    messages.success(request, f"Bill for Order #{order.id} paid. Table is now available.")
    return redirect('order_detail', order_id=order.id)
