## Root Finding Numerical Toolbox

The Root Finding Numerical Toolbox is a Python project that implements several classical numerical algorithms used to find the roots of nonlinear equations of the form: f(x)=0
In many real-world problems, equations cannot be solved analytically, so numerical methods are required to approximate their solutions. This toolbox provides multiple algorithms that can compute these approximations efficiently.
The goal of this project is to create a reusable class called RootFindingProblem that allows users to define a function and solve it using different numerical root-finding techniques.

Methods implemented:
- Bisection Method
- Fixed Point Iteration
- Newton Method
- Secant Method
- False Position Method
- Horner Method
- Muller Method

Implemented Algorithms and How They Work
# Bisection Method
- The Bisection Method is a bracketing method that requires two initial values 𝑎 and 𝑏 such that:
f(a) and f(b) have opposite signs.
The algorithm repeatedly divides the interval in half and selects the subinterval where the root exists.
- Steps:
1. Choose interval [a, b].
2. Compute midpoint
m = (a + b) / 2
3. Evaluate f(m).
4. If f(a) × f(m) < 0 → root is in [a, m].
5. Otherwise → root is in [m, b].
6. Repeat until the desired tolerance is reached.
- Advantages:
> Guaranteed convergence if conditions are satisfied.
> Simple to implement.

# Fixed Point Iteration
This method transforms the equation: f(x) = 0
into the form: x = g(x)
The algorithm repeatedly computes: xₙ₊₁ = g(xₙ) until the values converge.
- Steps:
1. Choose initial guess x₀.
2. Compute x₁ = g(x₀).
3. Continue iterating.
4. Stop when the difference between iterations is small.
- Advantages:
> Simple implementation.
> Useful when equation can be rewritten easily.

# Newton Method
The Newton Method uses the derivative of the function to find roots.
The iterative formula is: xₙ₊₁ = xₙ - f(xₙ) / f'(xₙ)
Steps:
1. Choose initial guess x₀.
2. Compute next value using the formula.
3. Repeat until convergence.
- Advantages:
> Very fast convergence.
> High accuracy.
- Disadvantages:
> Requires derivative of the function.

# Secant Method
The Secant Method is similar to Newton's method but does not require the derivative.Instead, it approximates the derivative using two previous points.
Formula: xₙ₊₁ = xₙ - f(xₙ)(xₙ - xₙ₋₁) / (f(xₙ) - f(xₙ₋₁))
Steps:
1. Choose two initial guesses.
2. Compute next value using the formula.
3. Repeat until convergence.
- Advantages:
> Faster than bisection.
> Does not require derivative.

# False Position Method (Regula Falsi)
The False Position Method is another bracketing method similar to the bisection method.
Instead of using the midpoint, it uses the intersection of the secant line with the x-axis.
Formula: x = (a f(b) - b f(a)) / (f(b) - f(a))
Steps:

1. Choose interval [a, b].
2. Compute the root estimate using the formula.
3. Replace one endpoint based on the sign of the function.
4. Repeat until convergence.
- Advantages:
> Often converges faster than bisection.

# Horner Method
The Horner Method is used for efficient evaluation of polynomial functions and their derivatives. Instead of computing powers separately, it rewrites the polynomial in nested form.
Example:P(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + ... + a₀ is rewritten as:
P(x) = (...((aₙx + aₙ₋₁)x + aₙ₋₂)x + ... + a₀)
- Advantages:
> Reduces computational cost.
> Useful in polynomial root finding.

# Muller Method
The Muller Method uses a quadratic interpolation through three points to estimate the root.
Steps:
1. Choose three initial guesses.
2. Fit a quadratic polynomial through the points.
3. Compute the root of the quadratic approximation.
4. Update the points and repeat.
- Advantages:
> Can find complex roots.
> Faster convergence than secant in some cases.

## File Structure
The project contains the following files:
RootFindingToolbox/
│
├── root_find.py
│   Contains the RootFindingProblem class
│   and implementations of all numerical methods.
│
├── examples.py
│   Demonstrates how to use the toolbox.
│   Includes examples for all implemented methods.
│
└── README.md
    Project documentation and explanation.

## How to Run the Examples
To run the project examples:
1. Make sure Python is installed on your computer.
2. Open a terminal or command prompt.
3. Navigate to the project directory.
4. Run the example file
  - python example.py

