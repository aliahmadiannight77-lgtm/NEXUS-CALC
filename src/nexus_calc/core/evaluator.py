"""Safe arithmetic expression evaluator."""

import ast
import math
import operator


class CalculationError(ValueError):
    """Raised when an expression is invalid or unsupported."""


_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
}

_UNARY = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

_FUNCTIONS = {
    name: getattr(math, name)
    for name in (
        "sqrt", "sin", "cos", "tan", "asin", "acos", "atan",
        "log", "log10", "log2", "exp", "factorial",
        "sinh", "cosh", "tanh", "degrees", "radians",
        "ceil", "floor", "fabs"
    )
}

_CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
    "tau": math.tau,
}


def _evaluate(node):
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)

    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise CalculationError("Only numeric constants are supported.")
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
        left = _evaluate(node.left)
        right = _evaluate(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 10000:
            raise CalculationError("Exponent is too large.")

        result = _BINARY[type(node.op)](left, right)

        if isinstance(result, complex):
            return result

        if isinstance(result, float) and not math.isfinite(result):
            raise CalculationError("Result is outside the supported range.")

        return result

    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
        return _UNARY[type(node.op)](_evaluate(node.operand))

    if isinstance(node, ast.Name):
        if node.id in _CONSTANTS:
            return _CONSTANTS[node.id]
        raise CalculationError(f"Unknown constant: {node.id}")

    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        name = node.func.id

        if name not in _FUNCTIONS or node.keywords:
            raise CalculationError("Unsupported function.")

        args = [_evaluate(arg) for arg in node.args]
        return _FUNCTIONS[name](*args)

    raise CalculationError("Unsupported expression.")


def calculate(expression: str):
    """Evaluate a restricted mathematical expression."""
    if not isinstance(expression, str) or not expression.strip():
        raise CalculationError("Expression cannot be empty.")

    if len(expression) > 500:
        raise CalculationError("Expression is too long.")

    try:
        tree = ast.parse(expression.replace("^", "**"), mode="eval")
        return _evaluate(tree)
    except CalculationError:
        raise
    except (SyntaxError, ValueError, TypeError, ArithmeticError, OverflowError) as exc:
        raise CalculationError(str(exc)) from exc
