"""Educational computational examples for AZWORXSCIENCE Engineering: Engineering Optimization.

Concept ID: engineering.fundamentals.optimization
Version: 0.1.0
License: NOASSERTION
Validation Level: L0

Scope Notice:
    All functions solve abstract, low-dimensional classroom mathematical
    optimization problems (quadratic bounds, polynomial grid search, 1D gradient
    descent, bi-objective scalarization, and Pareto non-dominance). A mathematically
    optimal solution of an idealized model is NOT automatically feasible, safe, or
    suitable for real-world engineering deployment.
"""

from __future__ import annotations

import math
from typing import Sequence

MAX_GRID_POINTS = 10001
MAX_ITERATIONS = 10000
MAX_POLY_DEGREE = 10
MAX_PARETO_POINTS = 1000


def _validate_finite_number(value: float, name: str) -> float:
    """Validate that an input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def _validate_poly_coeffs(coeffs_desc: Sequence[float]) -> list[float]:
    """Validate polynomial coefficients in descending powers [c_n, ..., c_1, c_0]."""
    if not isinstance(coeffs_desc, (list, tuple)) or len(coeffs_desc) == 0:
        raise ValueError("coeffs_desc must be a non-empty sequence of coefficients.")
    if len(coeffs_desc) > MAX_POLY_DEGREE + 1:
        raise ValueError(f"Polynomial degree cannot exceed {MAX_POLY_DEGREE}.")
    return [_validate_finite_number(c, f"coeffs_desc[{i}]") for i, c in enumerate(coeffs_desc)]


def _eval_poly_horner(coeffs_desc: Sequence[float], x: float) -> float:
    """Evaluate a polynomial using Horner's method."""
    acc = 0.0
    for c in coeffs_desc:
        acc = acc * x + c
    return acc


def _poly_derivative_coeffs(coeffs_desc: Sequence[float]) -> list[float]:
    """Return descending coefficients of the first derivative of a polynomial."""
    degree = len(coeffs_desc) - 1
    if degree == 0:
        return [0.0]
    return [coeffs_desc[i] * (degree - i) for i in range(degree)]


def quadratic_1d_value_and_derivatives(
    x: float, a: float, b: float, c: float
) -> dict[str, float]:
    """Evaluate f(x) = a*x^2 + b*x + c and its exact first and second derivatives.

    Args:
        x: Decision variable value [dimensionless or abstract unit].
        a: Quadratic coefficient (convex if a >= 0, strictly convex if a > 0).
        b: Linear coefficient.
        c: Constant term.

    Returns:
        Dictionary with f_x, df_dx, and d2f_dx2.

    Assumptions:
        Twice continuously differentiable scalar quadratic function on R.

    Invalid Conditions:
        Raises ValueError/TypeError for non-finite or non-numeric inputs.

    Numerical Limitations:
        Standard double-precision arithmetic.
    """
    xv = _validate_finite_number(x, "x")
    av = _validate_finite_number(a, "a")
    bv = _validate_finite_number(b, "b")
    cv = _validate_finite_number(c, "c")
    return {
        "f_x": (av * xv + bv) * xv + cv,
        "df_dx": 2.0 * av * xv + bv,
        "d2f_dx2": 2.0 * av,
    }


def analytical_quadratic_1d_min_bounded(
    a: float, b: float, c: float, lower: float, upper: float
) -> dict[str, float | str]:
    """Analytically minimize f(x) = a*x^2 + b*x + c over closed interval [lower, upper].

    Args:
        a: Quadratic coefficient.
        b: Linear coefficient.
        c: Constant term.
        lower: Lower bound L of feasible interval [L, U].
        upper: Upper bound U of feasible interval [L, U] (must satisfy L <= U).

    Returns:
        Dictionary with:
- x_opt: Global minimizer in [lower, upper]
- f_opt: Minimum objective value f(x_opt)
- solution_location: One of "interior", "lower_boundary",
              "upper_boundary", or "tie_or_constant"

    Assumptions:
        Continuous objective on compact interval [L, U] guarantees existence of a
        global minimum (Weierstrass extreme value theorem). Evaluates interior
        stationary point x* = -b/(2a) when a > 0 and L < x* < U, plus endpoints L, U.

    Invalid Conditions:
        Raises ValueError if lower > upper or any input is non-finite.

    Numerical Limitations:
        Exact closed-form evaluation up to IEEE 754 rounding.
    """
    av = _validate_finite_number(a, "a")
    bv = _validate_finite_number(b, "b")
    cv = _validate_finite_number(c, "c")
    lo = _validate_finite_number(lower, "lower")
    hi = _validate_finite_number(upper, "upper")
    if lo > hi:
        raise ValueError("lower bound must be less than or equal to upper bound.")

    def f_eval(x: float) -> float:
        return (av * x + bv) * x + cv

    if lo == hi:
        return {"x_opt": lo, "f_opt": f_eval(lo), "solution_location": "lower_boundary"}

    f_lo = f_eval(lo)
    f_hi = f_eval(hi)

    if av > 0.0:
        x_stat = -bv / (2.0 * av)
        if lo < x_stat < hi:
            return {
                "x_opt": x_stat,
                "f_opt": f_eval(x_stat),
                "solution_location": "interior",
            }

    if f_lo < f_hi:
        return {"x_opt": lo, "f_opt": f_lo, "solution_location": "lower_boundary"}
    if f_hi < f_lo:
        return {"x_opt": hi, "f_opt": f_hi, "solution_location": "upper_boundary"}
    return {"x_opt": lo, "f_opt": f_lo, "solution_location": "tie_or_constant"}


def grid_search_1d_polynomial(
    coeffs_desc: Sequence[float], lower: float, upper: float, num_points: int
) -> dict[str, float]:
    """Minimize a 1D polynomial over [lower, upper] using deterministic uniform grid search.

    Args:
        coeffs_desc: Polynomial coefficients [c_n, ..., c_0] (degree <= 10).
        lower: Interval lower bound L.
        upper: Interval upper bound U (must satisfy L < U).
        num_points: Number of uniformly spaced grid points (2 <= num_points <= 10001).

    Returns:
        Dictionary with x_best, f_best, and grid_spacing.

    Assumptions:
        Deterministic exhaustive sampling over a bounded 1D interval; approximates
        the global minimum to within O(grid_spacing) in x even for nonconvex functions,
        assuming optimum does not fall inside a narrow sub-grid spike.

    Invalid Conditions:
        Raises ValueError if lower >= upper, num_points out of [2, 10001], or invalid coeffs.
        Raises TypeError if num_points is not an int (or is a bool).

    Numerical Limitations:
        Resolution is strictly limited by grid_spacing = (upper - lower) / (num_points - 1).
    """
    coeffs = _validate_poly_coeffs(coeffs_desc)
    lo = _validate_finite_number(lower, "lower")
    hi = _validate_finite_number(upper, "upper")
    if isinstance(num_points, bool) or not isinstance(num_points, int):
        raise TypeError("num_points must be an integer.")
    if lo >= hi:
        raise ValueError("lower must be strictly less than upper.")
    if num_points < 2 or num_points > MAX_GRID_POINTS:
        raise ValueError(f"num_points must be between 2 and {MAX_GRID_POINTS}.")

    spacing = (hi - lo) / (num_points - 1)
    best_x = lo
    best_f = _eval_poly_horner(coeffs, lo)
    for idx in range(1, num_points):
        x = hi if idx == num_points - 1 else lo + idx * spacing
        fx = _eval_poly_horner(coeffs, x)
        if not math.isfinite(fx):
            raise ValueError("Polynomial evaluation overflowed to non-finite value.")
        if fx < best_f:
            best_f = fx
            best_x = x
    return {"x_best": best_x, "f_best": best_f, "grid_spacing": spacing}


def gradient_descent_1d_polynomial(
    coeffs_desc: Sequence[float],
    x0: float,
    step_size: float,
    max_iter: int = 1000,
    grad_tol: float = 1e-10,
) -> dict[str, float | bool]:
    """Run fixed-step-size 1D gradient descent on an unconstrained polynomial objective.

    Update rule:
        x_{k+1} = x_k - step_size * p'(x_k)

    Args:
        coeffs_desc: Polynomial coefficients [c_n, ..., c_0] (degree <= 10).
        x0: Starting decision variable x_0.
        step_size: Positive fixed step size alpha > 0.
        max_iter: Maximum iteration cap (1 <= max_iter <= 10000).
        grad_tol: Stopping tolerance on |p'(x_k)| (> 0).

    Returns:
        Dictionary with x_final, f_final, grad_final, and converged [bool].

    Assumptions:
        Unconstrained smooth objective. On nonconvex objectives, convergence depends
        on starting point x0 and may terminate at a local minimum rather than the
        global minimum. Oversized step_size causes divergence.

    Invalid Conditions:
        Raises ValueError if step_size <= 0, grad_tol <= 0, max_iter out of [1, 10000],
        invalid coefficients, or numerical divergence/overflow.

    Numerical Limitations:
        Fixed step size without line search can diverge if step_size > 2 / L_lip.
    """
    coeffs = _validate_poly_coeffs(coeffs_desc)
    d_coeffs = _poly_derivative_coeffs(coeffs)
    x = _validate_finite_number(x0, "x0")
    alpha = _validate_finite_number(step_size, "step_size")
    gtol = _validate_finite_number(grad_tol, "grad_tol")
    if isinstance(max_iter, bool) or not isinstance(max_iter, int):
        raise TypeError("max_iter must be an integer.")
    if alpha <= 0.0:
        raise ValueError("step_size must be strictly positive.")
    if gtol <= 0.0:
        raise ValueError("grad_tol must be strictly positive.")
    if max_iter < 1 or max_iter > MAX_ITERATIONS:
        raise ValueError(f"max_iter must be between 1 and {MAX_ITERATIONS}.")

    grad = _eval_poly_horner(d_coeffs, x)
    converged = abs(grad) <= gtol
    iters = 0
    while not converged and iters < max_iter:
        x_next = x - alpha * grad
        if not math.isfinite(x_next) or abs(x_next) > 1e100:
            raise ValueError("Gradient descent diverged (step_size too large or unbounded objective).")
        x = x_next
        iters += 1
        grad = _eval_poly_horner(d_coeffs, x)
        if not math.isfinite(grad):
            raise ValueError("Gradient overflowed during descent.")
        if abs(grad) <= gtol:
            converged = True

    f_val = _eval_poly_horner(coeffs, x)
    if not math.isfinite(f_val):
        raise ValueError("Objective evaluation overflowed.")
    return {
        "x_final": x,
        "f_final": f_val,
        "grad_final": grad,
        "converged": converged,
    }


def weighted_sum_scalarization_2obj(
    f1_values: Sequence[float], f2_values: Sequence[float], weight_1: float
) -> dict[str, float | int]:
    """Select the minimizer of a convex weighted sum J_i = w1*f1_i + (1 - w1)*f2_i.

    Args:
        f1_values: Non-empty sequence (1..1000) of first objective values to minimize.
        f2_values: Equal-length sequence of second objective values to minimize.
        weight_1: Weight w1 in [0.0, 1.0] [dimensionless].

    Returns:
        Dictionary with best_index, best_scalar_value, f1_best, and f2_best.

    Assumptions:
        Weighted-sum scalarization illustrates bi-objective trade-offs. Note that
        weighted sums can only recover solutions on the convex hull of the Pareto
        front and require commensurate objective scaling.

    Invalid Conditions:
        Raises ValueError if sequences are empty/mismatched/oversized, weight_1
        not in [0, 1], or values are non-finite.

    Numerical Limitations:
        Ties resolve deterministically to the smallest index.
    """
    w1 = _validate_finite_number(weight_1, "weight_1")
    if w1 < 0.0 or w1 > 1.0:
        raise ValueError("weight_1 must lie within [0.0, 1.0].")
    if not isinstance(f1_values, (list, tuple)) or not isinstance(f2_values, (list, tuple)):
        raise ValueError("f1_values and f2_values must be sequences.")
    n = len(f1_values)
    if n == 0 or n != len(f2_values):
        raise ValueError("f1_values and f2_values must be non-empty sequences of equal length.")
    if n > MAX_PARETO_POINTS:
        raise ValueError(f"Number of candidate points exceeds maximum {MAX_PARETO_POINTS}.")

    w2 = 1.0 - w1
    best_idx = 0
    f1_0 = _validate_finite_number(f1_values[0], "f1_values[0]")
    f2_0 = _validate_finite_number(f2_values[0], "f2_values[0]")
    best_j = w1 * f1_0 + w2 * f2_0
    best_f1 = f1_0
    best_f2 = f2_0
    for idx in range(1, n):
        v1 = _validate_finite_number(f1_values[idx], f"f1_values[{idx}]")
        v2 = _validate_finite_number(f2_values[idx], f"f2_values[{idx}]")
        j_val = w1 * v1 + w2 * v2
        if j_val < best_j:
            best_j = j_val
            best_idx = idx
            best_f1 = v1
            best_f2 = v2
    return {
        "best_index": best_idx,
        "best_scalar_value": best_j,
        "f1_best": best_f1,
        "f2_best": best_f2,
    }


def pareto_nondominated_indices(
    objective_pairs: Sequence[Sequence[float]],
) -> list[int]:
    """Identify indices of Pareto non-dominated points for bi-objective minimization.

    Point j dominates point i iff f1_j <= f1_i and f2_j <= f2_i with at least one
    strict inequality.

    Args:
        objective_pairs: Non-empty sequence (1..1000) of (f1, f2) pairs to minimize.

    Returns:
        Sorted list of integer indices belonging to the discrete Pareto-optimal set.

    Assumptions:
        Both objectives are minimized simultaneously with no a priori preference.

    Invalid Conditions:
        Raises ValueError if empty, oversized, malformed pairs, or non-finite values.

    Numerical Limitations:
        O(N^2) pairwise dominance check bounded by MAX_PARETO_POINTS = 1000.
    """
    if not isinstance(objective_pairs, (list, tuple)) or len(objective_pairs) == 0:
        raise ValueError("objective_pairs must be a non-empty sequence of (f1, f2) pairs.")
    n = len(objective_pairs)
    if n > MAX_PARETO_POINTS:
        raise ValueError(f"objective_pairs exceeds maximum length {MAX_PARETO_POINTS}.")
    pts: list[tuple[float, float]] = []
    for idx, pair in enumerate(objective_pairs):
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError(f"objective_pairs[{idx}] must be a 2-element (f1, f2) pair.")
        pts.append((
            _validate_finite_number(pair[0], f"objective_pairs[{idx}][0]"),
            _validate_finite_number(pair[1], f"objective_pairs[{idx}][1]"),
        ))

    nondominated: list[int] = []
    for i in range(n):
        f1_i, f2_i = pts[i]
        dominated = False
        for j in range(n):
            if i == j:
                continue
            f1_j, f2_j = pts[j]
            if (f1_j <= f1_i and f2_j <= f2_i) and (f1_j < f1_i or f2_j < f2_i):
                dominated = True
                break
        if not dominated:
            nondominated.append(i)
    return nondominated


if __name__ == "__main__":
    opt = analytical_quadratic_1d_min_bounded(2.0, -8.0, 11.0, 0.0, 5.0)
    print("Quadratic min on [0, 5]:", opt)
