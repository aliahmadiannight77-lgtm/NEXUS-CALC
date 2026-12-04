from nexus_calc.core.evaluator import calculate
from nexus_calc.solvers.equations import derivative, integrate, solve_equation

print("Scientific:", calculate("sqrt(144) + 2^3"))
print("Equation:", solve_equation("x**2 - 9"))
print("Derivative:", derivative("x**3 + 2*x"))
print("Integral:", integrate("x**2"))
