"""Matrix operations using NumPy."""

import numpy as np


def _matrix(value):
    result = np.asarray(value, dtype=float)

    if result.ndim != 2 or not np.isfinite(result).all():
        raise ValueError("Expected a finite two-dimensional matrix.")

    return result


def add(a, b):
    return _matrix(a) + _matrix(b)


def multiply(a, b):
    return _matrix(a) @ _matrix(b)


def determinant(a):
    return float(np.linalg.det(_matrix(a)))


def inverse(a):
    return np.linalg.inv(_matrix(a))


def transpose(a):
    return _matrix(a).T


def eigenvalues(a):
    return np.linalg.eigvals(_matrix(a))
