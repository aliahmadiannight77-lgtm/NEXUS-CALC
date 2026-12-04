import ast
import math
import operator

from PySide6.QtCore import QObject, Signal, Slot, Property


class SafeCalculator:
    FUNCTIONS = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "asin": math.asin,
        "acos": math.acos,
        "atan": math.atan,
        "sqrt": math.sqrt,
        "log": math.log10,
        "ln": math.log,
        "exp": math.exp,
        "abs": abs,
        "floor": math.floor,
        "ceil": math.ceil,
        "factorial": math.factorial,
        "degrees": math.degrees,
        "radians": math.radians,
    }

    CONSTANTS = {
        "pi": math.pi,
        "e": math.e,
        "tau": math.tau,
    }

    BINARY = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
    }

    UNARY = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def evaluate(self, expression):
        if not expression.strip():
            raise ValueError("Enter an expression.")

        if len(expression) > 500:
            raise ValueError("Expression is too long.")

        tree = ast.parse(expression, mode="eval")
        return self._evaluate_node(tree.body)

    def _evaluate_node(self, node):
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Only numeric values are allowed.")
            return node.value

        if isinstance(node, ast.BinOp):
            operation = self.BINARY.get(type(node.op))
            if operation is None:
                raise ValueError("Unsupported operator.")

            left = self._evaluate_node(node.left)
            right = self._evaluate_node(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 1000:
                raise ValueError("Exponent is too large.")

            result = operation(left, right)

            if isinstance(result, complex):
                raise ValueError("Complex results are not supported yet.")

            if not math.isfinite(float(result)):
                raise ValueError("Result is outside the supported range.")

            return result

        if isinstance(node, ast.UnaryOp):
            operation = self.UNARY.get(type(node.op))
            if operation is None:
                raise ValueError("Unsupported unary operator.")
            return operation(self._evaluate_node(node.operand))

        if isinstance(node, ast.Name):
            if node.id in self.CONSTANTS:
                return self.CONSTANTS[node.id]
            raise ValueError(f"Unknown constant: {node.id}")

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("Invalid function.")

            function = self.FUNCTIONS.get(node.func.id)
            if function is None:
                raise ValueError(f"Unknown function: {node.func.id}")

            if node.keywords:
                raise ValueError("Named arguments are not supported.")

            arguments = [
                self._evaluate_node(arg)
                for arg in node.args
            ]

            return function(*arguments)

        raise ValueError("Unsupported expression.")


class CalculatorBridge(QObject):
    historyChanged = Signal()
    resultChanged = Signal()
    errorChanged = Signal()

    def __init__(self):
        super().__init__()
        self.calculator = SafeCalculator()
        self._history = []
        self._result = "0"
        self._error = ""

    @Property("QVariantList", notify=historyChanged)
    def history(self):
        return self._history

    @Property(str, notify=resultChanged)
    def result(self):
        return self._result

    @Property(str, notify=errorChanged)
    def error(self):
        return self._error

    @Slot(str, result="QVariantMap")
    def calculate(self, expression):
        try:
            value = self.calculator.evaluate(expression)
            formatted = format(value, ".12g")

            self._result = formatted
            self._error = ""

            self._history.insert(0, {
                "expression": expression,
                "result": formatted,
            })
            self._history = self._history[:50]

            self.resultChanged.emit()
            self.errorChanged.emit()
            self.historyChanged.emit()

            return {
                "success": True,
                "result": formatted,
                "error": "",
            }

        except Exception as exc:
            self._error = str(exc)
            self.errorChanged.emit()

            return {
                "success": False,
                "result": "",
                "error": self._error,
            }

    @Slot()
    def clearHistory(self):
        self._history = []
        self.historyChanged.emit()
