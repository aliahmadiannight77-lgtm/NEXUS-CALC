import pytest

from nexus_calc.engines.scientific import factorial, percentage, nth_root


def test_factorial():
    assert factorial(5) == 120


def test_percentage():
    assert percentage(200, 15) == 30


def test_nth_root():
    assert nth_root(27, 3) == pytest.approx(3)


def test_invalid_factorial():
    with pytest.raises(ValueError):
        factorial(-1)
