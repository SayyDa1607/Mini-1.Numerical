from root_find import RootFindingProblem

def f(x):
    return x**3 - x - 2

def df(x):
    return 3*x**2 - 1

def g(x):
    return (x + 2)**(1/3)

p = RootFindingProblem(f, df, g)

print("Bisection:", p.solve("bisection", a=1, b=2))
print("Newton:", p.solve("newton", x0=1.5))
print("Secant:", p.solve("secant", x0=1, x1=2))
print("False Position:", p.solve("false_position", a=1, b=2))
print("Fixed Point:", p.solve("fixed_point", x0=1))
print("Muller:", p.solve("muller", x0=0, x1=1, x2=2))
print("\n")
