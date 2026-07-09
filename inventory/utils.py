def calculate_inventory_valuation(stock_items):
    """
    Sum the values of all current stocks (quantity * price_per_unit).
    """
    total = 0.00
    for item in stock_items:
        total += float(item.quantity) * float(item.price_per_unit)
    return total
