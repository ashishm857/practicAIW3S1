from calculator import calculate_total

def test_calculate_total():
    assert calculate_total(5, 10.0) == 50.0
    assert calculate_total(3, 15.5) == 46.5
    assert calculate_total(1, 100.0) == 100.0
