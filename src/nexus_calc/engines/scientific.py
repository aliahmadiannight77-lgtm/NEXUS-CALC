"""Scientific calculation utilities."""

import math


def factorial(n: int) -> int:
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("Factorial requires a non-negative integer.")
    return math.factorial(n)


def percentage(value: float, percent: float) -> float:
    return value * percent / 100


def nth_root(value: float, n: int) -> float:
    if n == 0:
        raise ValueError("Root degree cannot be zero.")
    if value < 0 and n % 2 == 0:
        raise ValueError("Even root of a negative number is not real.")
    return math.copysign(abs(value) ** (1 / n), value)
