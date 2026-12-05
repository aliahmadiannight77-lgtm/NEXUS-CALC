import pytest

from nexus_calc.engines.symbolic import SymbolicEngine


@pytest.fixture
def engine():
    return SymbolicEngine()


def test_evaluate(engine):
    result = engine.evaluate("2 + 3 * 4")
    assert result["symbolic"] == "14"
    assert result["numeric"] == "14.0000000000000"


def test_simplify(engine):
    assert engine.simplify("x + x") == "2*x"


def test_expand(engine):
    assert engine.expand("(x + 2)^2") == "x**2 + 4*x + 4"


def test_factor(engine):
    assert engine.factor("x^2 - 4") == "(x - 2)*(x + 2)"


def test_derivative(engine):
    assert engine.differentiate("x^3") == "3*x**2"


def test_higher_derivative(engine):
    assert engine.differentiate("x^4", order=2) == "12*x**2"


def test_indefinite_integral(engine):
    assert engine.integrate("2*x") == "x**2"


def test_definite_integral(engine):
    assert engine.integrate("x", lower="0", upper="2") == "2"


def test_limit(engine):
    assert engine.limit("sin(x)/x") == "1"


def test_equation_solver(engine):
    result = engine.solve("x^2 - 4 = 0")
    assert set(result["solutions"]) == {"-2", "2"}


def test_system_solver(engine):
    result = engine.solve_system(
        ["x + y = 5", "x - y = 1"],
        ["x", "y"],
    )
    assert result == [{"x": "3", "y": "2"}]


def test_reject_unsafe_expression(engine):
    with pytest.raises(ValueError):
        engine.parse("__import__('os').system('whoami')")


def test_reject_unsupported_syntax(engine):
    with pytest.raises(ValueError):
        engine.parse("[1, 2, 3]")


def test_reject_large_power(engine):
    with pytest.raises(ValueError):
        engine.parse("x^1000")


def test_reject_large_factorial(engine):
    with pytest.raises(ValueError):
        engine.parse("factorial(101)")


def test_reject_invalid_integral_bounds(engine):
    with pytest.raises(ValueError):
        engine.integrate("x", lower="0")
