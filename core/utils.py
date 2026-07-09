def calculate_percentage(part, total):
    """
    Calculate the percentage value safely.
    """
    if not total or total == 0:
        return 0.00
    return round((part / total) * 100, 2)
