import ast
import math
import operator

from PySide6.QtCore import QObject, Signal, Slot, Property

from nexus_calc.engines.symbolic import SymbolicEngine


class SafeCalculator:
    FUNCTIONS = {
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "asin": math.asin, "acos": math.acos, "atan": math.atan,
        "sqrt": math.sqrt, "log": math.log10, "ln": math.log,
        "exp": math.exp, "abs": abs, "floor": math.floor,
        "ceil": math.ceil, "factorial": math.factorial,
        "degrees": math.degrees, "radians": math.radians,
    }

    CONSTANTS = {"pi": math.pi, "e": math.e, "tau": math.tau}

    BINARY = {
        ast.Add: operator.add, ast.Sub: operator.sub,
        ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Pow: operator.pow, ast.Mod: operator.mod,
    }

    UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}

    def evaluate(self, expression):
        expression = expression.strip().replace("×", "*").replace("÷", "/").replace("^", "**")

        if not expression:
            raise ValueError("عبارتی وارد نشده است.")
        if len(expression) > 500:
            raise ValueError("طول عبارت بیش از حد مجاز است.")

        try:
            tree = ast.parse(expression, mode="eval")
        except SyntaxError as exc:
            raise ValueError("ساختار عبارت معتبر نیست.") from exc

        if len(list(ast.walk(tree))) > 150:
            raise ValueError("عبارت بیش از حد پیچیده است.")

        return self._evaluate_node(tree.body)

    def _evaluate_node(self, node):
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("فقط اعداد مجاز هستند.")
            return node.value

        if isinstance(node, ast.Name):
            if node.id in self.CONSTANTS:
                return self.CONSTANTS[node.id]
            raise ValueError(f"ثابت ناشناخته: {node.id}")

        if isinstance(node, ast.BinOp):
            operation = self.BINARY.get(type(node.op))
            if operation is None:
                raise ValueError("عملگر پشتیبانی نمی‌شود.")

            left = self._evaluate_node(node.left)
            right = self._evaluate_node(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("توان بیش از حد مجاز است.")

            result = operation(left, right)

            if isinstance(result, complex) or not math.isfinite(float(result)):
                raise ValueError("نتیجه خارج از محدودهٔ پشتیبانی است.")

            return result

        if isinstance(node, ast.UnaryOp):
            operation = self.UNARY.get(type(node.op))
            if operation is None:
                raise ValueError("عملگر یکانی پشتیبانی نمی‌شود.")
            return operation(self._evaluate_node(node.operand))

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.keywords:
                raise ValueError("فراخوانی تابع معتبر نیست.")

            function = self.FUNCTIONS.get(node.func.id)
            if function is None:
                raise ValueError(f"تابع ناشناخته: {node.func.id}")

            args = [self._evaluate_node(arg) for arg in node.args]

            if node.func.id == "factorial":
                if len(args) != 1 or not float(args[0]).is_integer():
                    raise ValueError("ورودی فاکتوریل باید عدد صحیح باشد.")
                if args[0] < 0 or args[0] > 100:
                    raise ValueError("ورودی فاکتوریل باید بین ۰ تا ۱۰۰ باشد.")

            result = function(*args)
            if isinstance(result, complex) or not math.isfinite(float(result)):
                raise ValueError("نتیجه خارج از محدودهٔ پشتیبانی است.")
            return result

        raise ValueError("این نوع عبارت پشتیبانی نمی‌شود.")


class CalculatorBridge(QObject):
    historyChanged = Signal()
    resultChanged = Signal()
    errorChanged = Signal()

    def __init__(self):
        super().__init__()
        self.calculator = SafeCalculator()
        self.symbolic = SymbolicEngine()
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

    def _add_history(self, expression, result, mode):
        self._history.insert(0, {
            "expression": expression,
            "result": result,
            "mode": mode,
        })
        self._history = self._history[:50]
        self.historyChanged.emit()

    def _success(self, result, expression="", mode="Symbolic"):
        self._result = str(result)
        self._error = ""
        self.resultChanged.emit()
        self.errorChanged.emit()

        if expression:
            self._add_history(expression, self._result, mode)

        return {"success": True, "result": self._result, "error": ""}

    def _failure(self, exc):
        self._error = str(exc)
        self.errorChanged.emit()
        return {"success": False, "result": "", "error": self._error}

    @Slot(str, result="QVariantMap")
    def calculate(self, expression):
        try:
            value = self.calculator.evaluate(expression)
            formatted = format(value, ".12g")
            return self._success(formatted, expression, "Calculator")
        except Exception as exc:
            return self._failure(exc)

    @Slot(str, str, str, str, result="QVariantMap")
    def runSymbolic(self, operation, expression, variable="x", parameter=""):
        try:
            if operation == "simplify":
                result = self.symbolic.simplify(expression)
            elif operation == "expand":
                result = self.symbolic.expand(expression)
            elif operation == "factor":
                result = self.symbolic.factor(expression)
            elif operation == "solve":
                data = self.symbolic.solve(expression, variable)
                result = (
                    ", ".join(data["solutions"])
                    if data["solutions"] else "جوابی پیدا نشد."
                )
            elif operation == "differentiate":
                order = int(parameter or "1")
                result = self.symbolic.differentiate(expression, variable, order)
            elif operation == "integrate":
                result = self.symbolic.integrate(expression, variable)
            elif operation == "limit":
                result = self.symbolic.limit(expression, variable, parameter or "0")
            elif operation == "evaluate":
                data = self.symbolic.evaluate(expression)
                result = data["symbolic"]
                if data["numeric"] is not None and data["numeric"] != result:
                    result += "    ≈ " + data["numeric"]
            else:
                raise ValueError("عملیات انتخاب‌شده پشتیبانی نمی‌شود.")

            return self._success(result, expression, operation)

        except Exception as exc:
            return self._failure(exc)

    @Slot()
    def clearHistory(self):
        self._history = []
        self.historyChanged.emit()
