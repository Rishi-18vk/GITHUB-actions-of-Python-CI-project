"""Tests for calculator operations."""

import pytest

from calculator import add, divide, multiply, subtract


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract() -> None:
    assert subtract(7, 4) == 3


def test_multiply() -> None:
    assert multiply(3, 4) == 12


def test_divide() -> None:
    assert divide(8, 2) == 4


def test_divide_by_zero_raises_error() -> None:
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide(5, 0)
