import pytest


def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, 1) == 0


def test_add_floats():
    # Handles tiny floating-point rounding differences cleanly
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_divide_normal():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    # Passes ONLY when ValueError is raised
    with pytest.raises(ValueError):
        divide(10, 0)