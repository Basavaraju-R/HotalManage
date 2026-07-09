from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import StockItem, Supplier, InventoryTransaction
from .forms import InventoryTransactionForm, SupplierForm, StockItemForm
from .services import StockService
from .utils import calculate_inventory_valuation

@login_required
def stock_list(request):
    items = StockItem.objects.all().select_related('supplier')
    valuation = calculate_inventory_valuation(items)
    
    if request.method == 'POST':
        # Quick check for restock/consumption adjustment
        item_id = request.POST.get('item_id')
        qty = request.POST.get('quantity')
        t_type = request.POST.get('transaction_type')
        reason = request.POST.get('reason', '')
        
        try:
            StockService.adjust_stock(item_id, qty, t_type, reason)
            messages.success(request, f"Stock updated successfully.")
        except Exception as e:
            messages.error(request, f"Error updating stock: {e}")
        return redirect('stock_list')

    return render(request, 'inventory/stock_list.html', {'items': items, 'valuation': valuation})


@login_required
def supplier_list(request):
    suppliers = Supplier.objects.all()
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Supplier added successfully.")
            return redirect('supplier_list')
    else:
        form = SupplierForm()
    return render(request, 'inventory/supplier_list.html', {'suppliers': suppliers, 'form': form})


@login_required
def transaction_history(request):
    transactions = InventoryTransaction.objects.all().select_related('stock_item').order_index_by('-created_at') if hasattr(InventoryTransaction.objects, 'order_index_by') else InventoryTransaction.objects.all().select_related('stock_item').order_by('-created_at')
    return render(request, 'inventory/transaction_history.html', {'transactions': transactions})
