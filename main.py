import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, Eq, solve, sympify, simplify, expand, lambdify, factor

def analyze_equation(equation_str, variable="x"):
    x = symbols(variable)
    expr = sympify(equation_str.replace("=", "-(") + ")")
    expanded = expand(expr)
    simplified = simplify(expanded)
    factored = factor(simplified)
    solutions = solve(Eq(simplified, 0), x)
    return {"x": x, "expanded": expanded, "simplified": simplified, "factored": factored, "solutions": solutions}

def plot_equation(analysis, equation_str, x_range=(-10, 10), points=500, color="royalblue"):
    x = analysis["x"]
    f = lambdify(x, analysis["simplified"], "numpy")
    X = np.linspace(*x_range, points)
    Y = f(X)
    plt.figure(figsize=(8, 6))
    plt.plot(X, Y, color=color, linewidth=2, label=str(analysis["factored"]))
    plt.axhline(0, color="black", linewidth=1)
    for sol in analysis["solutions"]:
        try:
            sol_val = float(sol)
            plt.scatter(sol_val, 0, color="red", s=60, zorder=5)
            plt.text(sol_val, 0.3, f"{sol_val:.2f}", ha="center", color="red")
        except:
            pass
    plt.title(f"Анализ и решение: {equation_str}")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    equation = "x**2 - 5*x + 6 = 0"
    analysis = analyze_equation(equation)
    print("Раскрытые скобки:", analysis["expanded"])
    print("Упрощённое выражение:", analysis["simplified"])
    print("Факторизация:", analysis["factored"])
    print("Решения:", analysis["solutions"])
    plot_equation(analysis, equation)
