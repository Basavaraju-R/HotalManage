from datetime import date

def calculate_stay_nights(check_in, check_out):
    """
    Utility function to calculate stay duration.
    """
    if isinstance(check_in, str):
        check_in = date.fromisoformat(check_in)
    if isinstance(check_out, str):
        check_out = date.fromisoformat(check_out)
    
    delta = check_out - check_in
    return max(delta.days, 1)
