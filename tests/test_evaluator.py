import math
import pytest

from nexus_calc.core.evaluator import calculate, CalculationError


def test_basic_arithmetic():
    assert calculate("2 + 3 * 4") == 14


def test_power():
    assert calculate("2^3") == 8


def test_sqrt():
    assert calculate("sqrt(144)") == 12


def test_constants():
    assert math.isclose(calculate("sin(pi/2)"), 1)


def test_invalid_expression():
    with pytest.raises(CalculationError):
        calculate("__import__('os').system('whoami')")


def test_unknown_name():
    with pytest.raises(CalculationError):
        calculate("unknown + 2")
