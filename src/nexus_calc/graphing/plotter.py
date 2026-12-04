"""Mathematical graphing utilities."""

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt


def plot_function(expression: str, start=-10, end=10, points=500):
    if not -10000 <= start < end <= 10000:
        raise ValueError("Invalid graph range.")

    if not 10 <= points <= 10000:
        raise ValueError("Points must be between 10 and 10000.")

    x = sp.Symbol("x")
    expr = sp.sympify(expression, locals={"x": x})
    fn = sp.lambdify(x, expr, modules=["numpy"])

    values = np.linspace(start, end, points)
    result = np.asarray(fn(values))

    if result.ndim == 0:
        result = np.full_like(values, result)

    if np.iscomplexobj(result):
        raise ValueError("Complex-valued graphs are not supported.")

    result = np.broadcast_to(result, values.shape).astype(float)
    result[~np.isfinite(result)] = np.nan

    fig, ax = plt.subplots()
    ax.plot(values, result)
    ax.axhline(0, linewidth=0.7)
    ax.axvline(0, linewidth=0.7)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"f(x) = {expression}")

    return fig
