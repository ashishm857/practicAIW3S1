def calculate_total(quantity : int,price: float)-> float:
    if price< 0:
        raise ValueError("Price cannot be negative")
    if quantity <= 0:
        raise ValueError("Quantity cannot be negative")
    return quantity * price
