import cmath

class RootFindingProblem:

    def __init__(self, f=None, df=None, g=None):
        self.f = f
        self.df = df
        self.g = g

    def solve(self, method, **kwargs):

        if method == "bisection":
            return self._bisection(**kwargs)

        elif method == "fixed_point":
            return self._fixed_point(**kwargs)

        elif method == "newton":
            return self._newton(**kwargs)

        elif method == "secant":
            return self._secant(**kwargs)

        elif method == "false_position":
            return self._false_position(**kwargs)

        elif method == "muller":
            return self._muller(**kwargs)

        else:
            raise ValueError("Unknown method")

    # ----- Bisection -----
    def _bisection(self, a, b, tol=1e-6, max_iter=100):

        if self.f(a) * self.f(b) > 0:
            raise ValueError("Invalid interval")

        for _ in range(max_iter):

            c = (a + b) / 2

            if abs(self.f(c)) < tol:
                return c

            if self.f(a) * self.f(c) < 0:
                b = c
            else:
                a = c

        raise RuntimeError("No convergence")

    # ----- Fixed Point -----
    def _fixed_point(self, x0, tol=1e-6, max_iter=100):

        if self.g is None:
            raise ValueError("Fixed point function g(x) required")

        x = x0

        for _ in range(max_iter):

            x_new = self.g(x)

            if abs(x_new - x) < tol:
                return x_new

            x = x_new

        raise RuntimeError("No convergence")

    # ----- Newton Method -----
    def _newton(self, x0, tol=1e-6, max_iter=100):

        if self.df is None:
            raise ValueError("Derivative required for Newton")

        x = x0

        for _ in range(max_iter):

            d = self.df(x)

            if d == 0:
                raise ZeroDivisionError("Division by zero")

            x_new = x - self.f(x) / d

            if abs(x_new - x) < tol:
                return x_new

            x = x_new

        raise RuntimeError("No convergence")

    # ----- Secant Method -----
    def _secant(self, x0, x1, tol=1e-6, max_iter=100):

        for _ in range(max_iter):

            f0 = self.f(x0)
            f1 = self.f(x1)

            if f1 - f0 == 0:
                raise ZeroDivisionError("Division by zero")

            x2 = x1 - f1 * (x1 - x0) / (f1 - f0)

            if abs(x2 - x1) < tol:
                return x2

            x0, x1 = x1, x2

        raise RuntimeError("No convergence")

    # ----- False Position -----
    def _false_position(self, a, b, tol=1e-6, max_iter=100):

        if self.f(a) * self.f(b) > 0:
            raise ValueError("Invalid interval")

        for _ in range(max_iter):

            fa = self.f(a)
            fb = self.f(b)

            c = (a * fb - b * fa) / (fb - fa)

            if abs(self.f(c)) < tol:
                return c

            if fa * self.f(c) < 0:
                b = c
            else:
                a = c

        raise RuntimeError("No convergence")

    # ----- Horner Method -----
    def _horner(self, coeffs, x):

        result = coeffs[0]

        for c in coeffs[1:]:
            result = result * x + c

        return result

    # ----- Muller Method -----
    def _muller(self, x0, x1, x2, tol=1e-6, max_iter=100):

        for _ in range(max_iter):

            h0 = x1 - x0
            h1 = x2 - x1

            d0 = (self.f(x1) - self.f(x0)) / h0
            d1 = (self.f(x2) - self.f(x1)) / h1

            a = (d1 - d0) / (h1 + h0)
            b = a * h1 + d1
            c = self.f(x2)

            disc = cmath.sqrt(b*b - 4*a*c)

            if abs(b + disc) > abs(b - disc):
                den = b + disc
            else:
                den = b - disc

            if den == 0:
                raise ZeroDivisionError("Division by zero")

            dx = -2 * c / den
            x3 = x2 + dx

            if abs(dx) < tol:
                return x3

            x0, x1, x2 = x1, x2, x3

        raise RuntimeError("No convergence")