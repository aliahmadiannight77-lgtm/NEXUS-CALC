"""Symbolic equation solving using SymPy."""

import sympy as sp


def solve_equation(expression: str, variable: str = "x"):
    if not variable.isidentifier():
        raise ValueError("Invalid variable name.")

    if len(expression) > 500:
        raise ValueError("Expression is too long.")

    symbol = sp.Symbol(variable)
    expr = sp.sympify(expression, locals={variable: symbol})
    return sp.solve(expr, symbol)


def derivative(expression: str, variable: str = "x"):
    symbol = sp.Symbol(variable)
    expr = sp.sympify(expression, locals={variable: symbol})
    return sp.diff(expr, symbol)


def integrate(expression: str, variable: str = "x"):
    symbol = sp.Symbol(variable)
    expr = sp.sympify(expression, locals={variable: symbol})
    return sp.integrate(expr, symbol)


def limit(expression: str, variable: str = "x", point=0):
    symbol = sp.Symbol(variable)
    expr = sp.sympify(expression, locals={variable: symbol})
    return sp.limit(expr, symbol, point)


def simplify(expression: str):
    return sp.simplify(sp.sympify(expression))
