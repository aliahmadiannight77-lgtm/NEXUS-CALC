import ast
import operator

import sympy as sp


class SymbolicEngine:
    """Safe AST-based symbolic mathematics engine."""

    FUNCTIONS = {
        "sin": sp.sin,
        "cos": sp.cos,
        "tan": sp.tan,
        "asin": sp.asin,
        "acos": sp.acos,
        "atan": sp.atan,
        "sqrt": sp.sqrt,
        "log": sp.log,
        "ln": sp.log,
        "exp": sp.exp,
        "abs": sp.Abs,
        "factorial": sp.factorial,
        "sinh": sp.sinh,
        "cosh": sp.cosh,
        "tanh": sp.tanh,
    }

    CONSTANTS = {
        "pi": sp.pi,
        "e": sp.E,
        "I": sp.I,
        "oo": sp.oo,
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

    MAX_LENGTH = 300
    MAX_NODES = 150
    MAX_DEPTH = 30
    MAX_POWER = 100
    MAX_FACTORIAL = 100

    def parse(self, expression: str):
        if not isinstance(expression, str) or not expression.strip():
            raise ValueError("عبارت ریاضی خالی است.")

        if len(expression) > self.MAX_LENGTH:
            raise ValueError("طول عبارت بیش از حد مجاز است.")

        expression = expression.strip().replace("^", "**")

        try:
            tree = ast.parse(expression, mode="eval")
        except (SyntaxError, ValueError) as exc:
            raise ValueError("ساختار عبارت ریاضی معتبر نیست.") from exc

        nodes = list(ast.walk(tree))

        if len(nodes) > self.MAX_NODES:
            raise ValueError("تعداد اجزای عبارت بیش از حد مجاز است.")

        return self._convert(tree.body, depth=0)

    def _convert(self, node, depth):
        if depth > self.MAX_DEPTH:
            raise ValueError("عمق عبارت بیش از حد مجاز است.")

        next_depth = depth + 1

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("فقط مقادیر عددی مجاز هستند.")
            return sp.sympify(node.value)

        if isinstance(node, ast.Name):
            if node.id in self.CONSTANTS:
                return self.CONSTANTS[node.id]

            if node.id.isidentifier() and len(node.id) <= 30:
                return sp.Symbol(node.id)

            raise ValueError("نام متغیر معتبر نیست.")

        if isinstance(node, ast.BinOp):
            operation = self.BINARY.get(type(node.op))
            if operation is None:
                raise ValueError("این عملگر پشتیبانی نمی‌شود.")

            left = self._convert(node.left, next_depth)
            right = self._convert(node.right, next_depth)

            if isinstance(node.op, ast.Pow) and right.is_number:
                if right.is_real is not True:
                    raise ValueError("توان مختلط پشتیبانی نمی‌شود.")

                if abs(float(right)) > self.MAX_POWER:
                    raise ValueError("توان بیش از حد مجاز است.")

            return operation(left, right)

        if isinstance(node, ast.UnaryOp):
            operation = self.UNARY.get(type(node.op))
            if operation is None:
                raise ValueError("عملگر یکانی پشتیبانی نمی‌شود.")

            return operation(self._convert(node.operand, next_depth))

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("فراخوانی تابع معتبر نیست.")

            function_name = node.func.id
            function = self.FUNCTIONS.get(function_name)

            if function is None:
                raise ValueError(f"تابع {function_name} پشتیبانی نمی‌شود.")

            if node.keywords:
                raise ValueError("آرگومان نام‌دار مجاز نیست.")

            args = [
                self._convert(arg, next_depth)
                for arg in node.args
            ]

            if function_name == "factorial" and len(args) == 1:
                value = args[0]
                if value.is_integer is True and value.is_number:
                    if int(value) > self.MAX_FACTORIAL:
                        raise ValueError("ورودی فاکتوریل بیش از حد مجاز است.")

            return function(*args)

        raise ValueError("این نوع عبارت پشتیبانی نمی‌شود.")

    @staticmethod
    def _symbol(name):
        if not isinstance(name, str) or not name.isidentifier():
            raise ValueError("نام متغیر معتبر نیست.")

        if len(name) > 30:
            raise ValueError("نام متغیر بیش از حد طولانی است.")

        if name in SymbolicEngine.CONSTANTS:
            raise ValueError("نام متغیر با یک ثابت رزرو شده تداخل دارد.")

        return sp.Symbol(name)

    @staticmethod
    def _format(value):
        return str(value)

    def evaluate(self, expression):
        result = self.parse(expression)

        return {
            "symbolic": self._format(result),
            "numeric": (
                str(sp.N(result, 15))
                if result.is_number
                else None
            ),
        }

    def simplify(self, expression):
        return self._format(sp.simplify(self.parse(expression)))

    def expand(self, expression):
        return self._format(sp.expand(self.parse(expression)))

    def factor(self, expression):
        return self._format(sp.factor(self.parse(expression)))

    def differentiate(self, expression, variable="x", order=1):
        try:
            order = int(order)
        except (TypeError, ValueError) as exc:
            raise ValueError("مرتبه مشتق باید عدد صحیح باشد.") from exc

        if not 1 <= order <= 20:
            raise ValueError("مرتبه مشتق باید بین ۱ تا ۲۰ باشد.")

        symbol = self._symbol(variable)
        result = sp.diff(self.parse(expression), symbol, order)

        return self._format(result)

    def integrate(
        self,
        expression,
        variable="x",
        lower=None,
        upper=None,
    ):
        symbol = self._symbol(variable)
        parsed = self.parse(expression)

        if lower is None and upper is None:
            result = sp.integrate(parsed, symbol)

        elif lower is not None and upper is not None:
            result = sp.integrate(
                parsed,
                (
                    symbol,
                    self.parse(str(lower)),
                    self.parse(str(upper)),
                ),
            )

        else:
            raise ValueError(
                "برای انتگرال معین باید هر دو کران وارد شوند."
            )

        return self._format(result)

    def limit(self, expression, variable="x", point="0", direction="+-"):
        if direction not in ("+", "-", "+-"):
            raise ValueError("جهت حد نامعتبر است.")

        symbol = self._symbol(variable)

        result = sp.limit(
            self.parse(expression),
            symbol,
            self.parse(str(point)),
            dir=direction,
        )

        return self._format(result)

    def solve(self, equation, variable="x"):
        if not isinstance(equation, str):
            raise ValueError("معادله باید متن باشد.")

        if equation.count("=") > 1:
            raise ValueError("معادله باید حداکثر یک علامت مساوی داشته باشد.")

        if "=" in equation:
            left, right = equation.split("=", 1)
            expression = self.parse(left) - self.parse(right)
        else:
            expression = self.parse(equation)

        symbol = self._symbol(variable)
        solutions = sp.solve(expression, symbol)

        return {
            "variable": variable,
            "solutions": [self._format(item) for item in solutions],
            "count": len(solutions),
        }

    def solve_system(self, equations, variables):
        if not equations or not variables:
            raise ValueError("معادلات و متغیرها نباید خالی باشند.")

        if len(equations) > 20 or len(variables) > 20:
            raise ValueError("اندازه دستگاه بیش از حد مجاز است.")

        if len(set(variables)) != len(variables):
            raise ValueError("متغیر تکراری مجاز نیست.")

        symbols = [self._symbol(name) for name in variables]
        parsed_equations = []

        for equation in equations:
            if not isinstance(equation, str) or equation.count("=") > 1:
                raise ValueError("ساختار یکی از معادلات معتبر نیست.")

            if "=" in equation:
                left, right = equation.split("=", 1)
                parsed_equations.append(
                    self.parse(left) - self.parse(right)
                )
            else:
                parsed_equations.append(self.parse(equation))

        solutions = sp.solve(
            parsed_equations,
            symbols,
            dict=True,
        )

        return [
            {
                str(key): self._format(value)
                for key, value in solution.items()
            }
            for solution in solutions
        ]
