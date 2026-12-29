from calculator import calculate_total
try:
    total = calculate_total(5, 10.0)
    print(f"Total: {total}")
except ValueError as e:
    print(f"Error: {e}")