from app import add, multiply

def test_addition():
    assert add(10, 20) == 30

def test_multiplication():
    assert multiply(10, 20) == 200