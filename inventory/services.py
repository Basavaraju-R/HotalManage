from .models import StockItem, InventoryTransaction
from decimal import Decimal

class StockService:
    @staticmethod
    def adjust_stock(item_id, qty, transaction_type, reason=None):
        """
        Adjust stock quantity and log transaction ledger.
        """
        item = StockItem.objects.get(pk=item_id)
        qty = Decimal(str(qty))
        
        if transaction_type == 'IN':
            item.quantity += qty
        elif transaction_type == 'OUT':
            item.quantity = max(Decimal('0.00'), item.quantity - qty)
            
        item.save()
        
        transaction = InventoryTransaction.objects.create(
            stock_item=item,
            quantity=qty,
            transaction_type=transaction_type,
            reason=reason
        )
        return transaction
