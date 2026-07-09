def format_currency(value):
    """
    Format a decimal/float to standard currency format.
    """
    if value is None:
        return "$0.00"
    return f"${value:.2f}"
