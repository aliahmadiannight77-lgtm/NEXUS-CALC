"""Statistical analysis utilities."""

import numpy as np


def describe(data):
    values = np.asarray(data, dtype=float)

    if values.ndim != 1 or values.size == 0:
        raise ValueError("Provide a non-empty one-dimensional dataset.")

    if not np.isfinite(values).all():
        raise ValueError("Dataset must contain finite values.")

    return {
        "count": int(values.size),
        "mean": float(np.mean(values)),
        "median": float(np.median(values)),
        "variance": float(np.var(values)),
        "std_deviation": float(np.std(values)),
        "minimum": float(np.min(values)),
        "maximum": float(np.max(values)),
    }
