"""Educational computational examples for AZWORXSCIENCE Engineering: System Modeling.

Concept ID: engineering.fundamentals.system-modeling
Version: 0.1.0
License: NOASSERTION
Validation Level: L0

Scope Notice:
    All functions represent abstract scalar static models, discrete-time linear
    state-space recursions, first-order continuous-time analytical and Euler
    discretized responses, local parameter sensitivity, and verification residual
    metrics. They are strictly educational and must NOT be deployed as digital
    twins, autonomous controllers, or safety-critical engineering software.
"""

from __future__ import annotations

import math
from typing import Sequence

MAX_SEQUENCE_LENGTH = 5000


def _validate_finite_number(value: float, name: str) -> float:
    """Validate that an input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def static_linear_model(input_u: float, gain_k: float, bias_b: float = 0.0) -> float:
    """Evaluate a memoryless (static) affine input-output relation y = k*u + b.

    Args:
        input_u: Input variable u [arbitrary consistent unit U].
        gain_k: Static proportionality gain k [unit Y / unit U].
        bias_b: Constant offset/bias b [unit Y]. Defaults to 0.0.

    Returns:
        Instantaneous output y [unit Y].

    Assumptions:
        Memoryless, time-invariant, algebraic linear/affine system with no dynamics
        or saturation bounds. Strictly linear only when bias_b == 0.

    Invalid Conditions:
        Raises ValueError/TypeError for non-finite or non-numeric inputs.

    Numerical Limitations:
        Double-precision arithmetic.
    """
    u = _validate_finite_number(input_u, "input_u")
    k = _validate_finite_number(gain_k, "gain_k")
    b = _validate_finite_number(bias_b, "bias_b")
    return k * u + b


def discrete_first_order_step(
    x_current: float, u_input: float, a_coeff: float, b_coeff: float
) -> float:
    """Compute a single scalar discrete-time state transition x_{k+1} = a*x_k + b*u_k.

    Args:
        x_current: Current state variable x_k [state unit X].
        u_input: Current input u_k [input unit U].
        a_coeff: State transition coefficient a [dimensionless].
        b_coeff: Input coupling coefficient b [unit X / unit U].

    Returns:
        Next state value x_{k+1} [state unit X].

    Assumptions:
        First-order, linear, time-invariant (LTI), deterministic discrete-time system.

    Invalid Conditions:
        Raises ValueError/TypeError for non-finite or non-numeric inputs.

    Numerical Limitations:
        Repeated application for |a| > 1 grows exponentially and can overflow float64.
    """
    x = _validate_finite_number(x_current, "x_current")
    u = _validate_finite_number(u_input, "u_input")
    a = _validate_finite_number(a_coeff, "a_coeff")
    b = _validate_finite_number(b_coeff, "b_coeff")
    return a * x + b * u


def simulate_discrete_first_order(
    x0: float,
    inputs: Sequence[float],
    a_coeff: float,
    b_coeff: float,
    c_coeff: float = 1.0,
    d_coeff: float = 0.0,
) -> dict[str, list[float]]:
    """Simulate a finite deterministic scalar discrete-time LTI state-space model.

    Equations:
        y_k = c * x_k + d * u_k        for k = 0, ..., N - 1
        x_{k+1} = a * x_k + b * u_k    for k = 0, ..., N - 1

    Args:
        x0: Initial state condition x_0 [unit X].
        inputs: Finite non-empty input sequence [u_0, ..., u_{N-1}] (1 <= N <= 5000).
        a_coeff: State multiplier a [dimensionless].
        b_coeff: Input-to-state multiplier b [unit X / unit U].
        c_coeff: State-to-output multiplier c [unit Y / unit X]. Defaults to 1.0.
        d_coeff: Direct feedthrough multiplier d [unit Y / unit U]. Defaults to 0.0.

    Returns:
        Dictionary with:
- states: List [x_0, x_1, ..., x_N] of length N + 1.
- outputs: List [y_0, y_1, ..., y_{N-1}] of length N.

    Assumptions:
        Exact deterministic discrete-time LTI model with known initial condition x_0
        and zero process/measurement noise.

    Invalid Conditions:
        Raises ValueError if inputs is empty, exceeds MAX_SEQUENCE_LENGTH, contains
        non-finite values, or produces non-finite state overflow.

    Numerical Limitations:
        Unstable parameters (|a| > 1) can trigger floating-point overflow on long sequences.
    """
    x_val = _validate_finite_number(x0, "x0")
    a = _validate_finite_number(a_coeff, "a_coeff")
    b = _validate_finite_number(b_coeff, "b_coeff")
    c = _validate_finite_number(c_coeff, "c_coeff")
    d = _validate_finite_number(d_coeff, "d_coeff")
    if not isinstance(inputs, (list, tuple)) or len(inputs) == 0:
        raise ValueError("inputs must be a non-empty sequence.")
    if len(inputs) > MAX_SEQUENCE_LENGTH:
        raise ValueError(f"inputs exceeds maximum length {MAX_SEQUENCE_LENGTH}.")

    states: list[float] = [x_val]
    outputs: list[float] = []
    for idx, u_raw in enumerate(inputs):
        u = _validate_finite_number(u_raw, f"inputs[{idx}]")
        y_val = c * x_val + d * u
        x_next = a * x_val + b * u
        if not (math.isfinite(y_val) and math.isfinite(x_next)):
            raise ValueError("Numerical overflow encountered during discrete simulation.")
        outputs.append(y_val)
        states.append(x_next)
        x_val = x_next
    return {"states": states, "outputs": outputs}


def continuous_first_order_exact(
    x0: float, u_const: float, tau_s: float, gain_k: float, t_s: float
) -> float:
    """Evaluate exact analytical solution of tau*(dx/dt) + x = k*u for constant input.

    Formula:
        x(t) = k*u + (x_0 - k*u) * exp(-t / tau)

    Args:
        x0: Initial state x(0) [unit X].
        u_const: Constant step input u [unit U].
        tau_s: Positive time constant tau > 0 [s].
        gain_k: Steady-state gain k [unit X / unit U].
        t_s: Evaluation time t >= 0 [s].

    Returns:
        Exact analytical state x(t) [unit X].

    Assumptions:
        Continuous-time, linear, first-order, constant-parameter ODE with constant
        forcing u for all t >= 0.

    Invalid Conditions:
        Raises ValueError if tau_s <= 0, t_s < 0, or inputs are non-finite.

    Numerical Limitations:
        For very large t / tau, exp(-t / tau) underflows cleanly to 0.0 (steady state k*u).
    """
    x_init = _validate_finite_number(x0, "x0")
    u = _validate_finite_number(u_const, "u_const")
    tau = _validate_finite_number(tau_s, "tau_s")
    k = _validate_finite_number(gain_k, "gain_k")
    t = _validate_finite_number(t_s, "t_s")
    if tau <= 0.0:
        raise ValueError("tau_s must be strictly positive.")
    if t < 0.0:
        raise ValueError("t_s must be non-negative.")
    x_ss = k * u
    return x_ss + (x_init - x_ss) * math.exp(-t / tau)


def continuous_first_order_euler(
    x0: float,
    u_const: float,
    tau_s: float,
    gain_k: float,
    dt_s: float,
    steps: int,
) -> list[float]:
    """Discretize tau*(dx/dt) + x = k*u using explicit forward Euler integration.

    Update rule:
        x_{n+1} = (1 - dt/tau)*x_n + (dt/tau)*(k*u)

    Args:
        x0: Initial state x(0) [unit X].
        u_const: Constant input u [unit U].
        tau_s: Positive time constant tau > 0 [s].
        gain_k: Steady-state gain k [unit X / unit U].
        dt_s: Time step size dt > 0 [s].
        steps: Number of discrete steps (1 <= steps <= 5000).

    Returns:
        List [x_0, x_1, ..., x_steps] of length steps + 1 [unit X].

    Assumptions:
        First-order explicit Euler approximation; numerically stable only when
        0 < dt_s < 2 * tau_s (monotonic non-oscillatory decay requires dt_s <= tau_s).

    Invalid Conditions:
        Raises ValueError if tau_s <= 0, dt_s <= 0, steps out of [1, 5000], or overflow.
        Raises TypeError if steps is not an int (or is a bool).

    Numerical Limitations:
        Global truncation error is O(dt_s); choosing dt_s >= 2*tau_s produces
        numerical instability even though the underlying continuous ODE is stable.
    """
    x_val = _validate_finite_number(x0, "x0")
    u = _validate_finite_number(u_const, "u_const")
    tau = _validate_finite_number(tau_s, "tau_s")
    k = _validate_finite_number(gain_k, "gain_k")
    dt = _validate_finite_number(dt_s, "dt_s")
    if isinstance(steps, bool) or not isinstance(steps, int):
        raise TypeError("steps must be an integer.")
    if tau <= 0.0:
        raise ValueError("tau_s must be strictly positive.")
    if dt <= 0.0:
        raise ValueError("dt_s must be strictly positive.")
    if steps < 1 or steps > MAX_SEQUENCE_LENGTH:
        raise ValueError(f"steps must be between 1 and {MAX_SEQUENCE_LENGTH}.")

    alpha = dt / tau
    x_ss = k * u
    trajectory = [x_val]
    for _ in range(steps):
        x_val = x_val + alpha * (x_ss - x_val)
        if not math.isfinite(x_val):
            raise ValueError("Numerical overflow encountered in Euler integration.")
        trajectory.append(x_val)
    return trajectory


def local_parameter_sensitivity(
    y_base: float,
    y_perturbed: float,
    param_base: float,
    param_perturbed: float,
) -> dict[str, float]:
    """Compute finite-difference absolute and normalized local parameter sensitivity.

    Formulas:
        absolute_sensitivity   = (y_perturbed - y_base) / (p_perturbed - p_base)
        normalized_sensitivity = ((y_perturbed - y_base) / y_base) / ((p_perturbed - p_base) / p_base)

    Args:
        y_base: Baseline model output y(p_0) (must be nonzero for normalized metric).
        y_perturbed: Perturbed model output y(p_0 + dp).
        param_base: Baseline parameter p_0 (must be nonzero for normalized metric).
        param_perturbed: Perturbed parameter p_0 + dp (must differ from param_base).

    Returns:
        Dictionary with absolute_sensitivity [unit Y / unit P] and
        normalized_sensitivity [1 (dimensionless)].

    Assumptions:
        Local one-at-a-time finite-difference perturbation; captures local slope
        only and does not capture parameter interactions or large nonlinear shifts.

    Invalid Conditions:
        Raises ValueError if param_perturbed == param_base, param_base == 0,
        y_base == 0, or inputs are non-finite.

    Numerical Limitations:
        Very small perturbations dp risk subtractive cancellation in floating point.
    """
    yb = _validate_finite_number(y_base, "y_base")
    yp = _validate_finite_number(y_perturbed, "y_perturbed")
    pb = _validate_finite_number(param_base, "param_base")
    pp = _validate_finite_number(param_perturbed, "param_perturbed")
    dp = pp - pb
    if dp == 0.0:
        raise ValueError("param_perturbed must differ from param_base.")
    if pb == 0.0 or yb == 0.0:
        raise ValueError("param_base and y_base must be nonzero for normalized sensitivity.")
    abs_sens = (yp - yb) / dp
    norm_sens = abs_sens * (pb / yb)
    return {
        "absolute_sensitivity": abs_sens,
        "normalized_sensitivity": norm_sens,
    }


def model_residual_metrics(
    predicted: Sequence[float], reference: Sequence[float]
) -> dict[str, float]:
    """Compute standard deterministic discrepancy metrics between model and reference series.

    Args:
        predicted: Non-empty sequence (1..5000) of model outputs [unit Y].
        reference: Sequence of equal length containing analytical or benchmark values [unit Y].

    Returns:
        Dictionary with max_abs_error [unit Y], mae [unit Y], and rmse [unit Y].

    Assumptions:
        Pointwise paired comparison on identical evaluation points. Low residual
        against an analytical benchmark indicates verification ("solving equations right"),
        NOT empirical real-world validation.

    Invalid Conditions:
        Raises ValueError if sequences are empty, oversized, unequal length, or non-finite.

    Numerical Limitations:
        Sum of squared errors may overflow for extremely large residuals.
    """
    if not isinstance(predicted, (list, tuple)) or not isinstance(reference, (list, tuple)):
        raise ValueError("predicted and reference must be list or tuple sequences.")
    n = len(predicted)
    if n == 0 or n != len(reference):
        raise ValueError("predicted and reference must be non-empty sequences of equal length.")
    if n > MAX_SEQUENCE_LENGTH:
        raise ValueError(f"Sequence length exceeds maximum {MAX_SEQUENCE_LENGTH}.")

    max_err = 0.0
    sum_abs = 0.0
    sum_sq = 0.0
    for idx in range(n):
        p = _validate_finite_number(predicted[idx], f"predicted[{idx}]")
        r = _validate_finite_number(reference[idx], f"reference[{idx}]")
        err = abs(p - r)
        if err > max_err:
            max_err = err
        sum_abs += err
        sum_sq += err * err
    return {
        "max_abs_error": max_err,
        "mae": sum_abs / n,
        "rmse": math.sqrt(sum_sq / n),
    }


if __name__ == "__main__":
    sim = simulate_discrete_first_order(0.0, [1.0, 1.0, 1.0], 0.5, 0.5)
    print("Discrete first-order states:", sim["states"])
