"""Educational computational examples for AZWORXSCIENCE Engineering: Dynamics.

Concept ID: engineering.fundamentals.dynamics
Version: 0.1.0
License: NOASSERTION
Validation Level: L0

Scope Notice:
    All functions model idealized classroom-level classical particle kinematics,
    kinetics, impulse-momentum, work-energy, fixed-axis angular kinematics, and
    explicit Euler discretization in coherent SI units. They must NOT be used
    for operational vehicle, machinery, projectile, or safety-critical motion design.
"""

from __future__ import annotations

import math
from typing import Sequence

STANDARD_GRAVITY_M_S2 = 9.80665  # Exact conventional standard gravity (CODATA 2022)
MAX_EULER_STEPS = 10000


def _validate_finite_number(value: float, name: str) -> float:
    """Validate that an input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def _validate_vec2(vec: Sequence[float], name: str) -> tuple[float, float]:
    """Validate a 2D numeric vector."""
    if not isinstance(vec, (list, tuple)) or len(vec) != 2:
        raise ValueError(f"{name} must be a 2-element sequence.")
    return (
        _validate_finite_number(vec[0], f"{name}[0]"),
        _validate_finite_number(vec[1], f"{name}[1]"),
    )


def constant_acceleration_1d(
    x0_m: float, v0_m_s: float, a_m_s2: float, t_s: float
) -> dict[str, float]:
    """Compute 1D particle position and velocity under constant acceleration.

    Args:
        x0_m: Initial position x_0 [m].
        v0_m_s: Initial velocity v_0 [m/s].
        a_m_s2: Constant acceleration a [m/s^2].
        t_s: Elapsed time t >= 0 [s].

    Returns:
        Dictionary with x_m [m], v_m_s [m/s], and displacement_m [m].

    Assumptions:
        Classical point particle in an inertial frame with strictly constant acceleration.

    Invalid Conditions:
        Raises ValueError if t_s < 0 or any input is non-finite.

    Numerical Limitations:
        Double-precision arithmetic; large t_s may amplify floating-point rounding.
    """
    x0 = _validate_finite_number(x0_m, "x0_m")
    v0 = _validate_finite_number(v0_m_s, "v0_m_s")
    a = _validate_finite_number(a_m_s2, "a_m_s2")
    t = _validate_finite_number(t_s, "t_s")
    if t < 0.0:
        raise ValueError("t_s must be non-negative.")
    disp = v0 * t + 0.5 * a * t * t
    return {
        "x_m": x0 + disp,
        "v_m_s": v0 + a * t,
        "displacement_m": disp,
    }


def constant_acceleration_2d(
    r0_m: Sequence[float],
    v0_m_s: Sequence[float],
    a_m_s2: Sequence[float],
    t_s: float,
) -> dict[str, float]:
    """Compute idealized 2D particle motion under a constant acceleration vector.

    Args:
        r0_m: Initial position (x0, y0) [m].
        v0_m_s: Initial velocity (vx0, vy0) [m/s].
        a_m_s2: Constant acceleration (ax, ay) [m/s^2].
        t_s: Elapsed time t >= 0 [s].

    Returns:
        Dictionary with x_m [m], y_m [m], vx_m_s [m/s], vy_m_s [m/s], speed_m_s [m/s].

    Assumptions:
        Independent orthogonal Cartesian axes in an inertial frame; drag and
        spatial field variation neglected.

    Invalid Conditions:
        Raises ValueError if t_s < 0 or vector shapes/values are invalid.

    Numerical Limitations:
        IEEE 754 floating-point precision.
    """
    x0, y0 = _validate_vec2(r0_m, "r0_m")
    vx0, vy0 = _validate_vec2(v0_m_s, "v0_m_s")
    ax, ay = _validate_vec2(a_m_s2, "a_m_s2")
    t = _validate_finite_number(t_s, "t_s")
    if t < 0.0:
        raise ValueError("t_s must be non-negative.")
    x = x0 + vx0 * t + 0.5 * ax * t * t
    y = y0 + vy0 * t + 0.5 * ay * t * t
    vx = vx0 + ax * t
    vy = vy0 + ay * t
    return {
        "x_m": x,
        "y_m": y,
        "vx_m_s": vx,
        "vy_m_s": vy,
        "speed_m_s": math.hypot(vx, vy),
    }


def newton_second_law_acceleration(net_force_n: float, mass_kg: float) -> float:
    """Compute scalar acceleration a = F_net / m from Newton's second law.

    Args:
        net_force_n: Net force F_net along the axis [N].
        mass_kg: Constant particle mass m > 0 [kg].

    Returns:
        Acceleration a [m/s^2].

    Assumptions:
        Constant mass, non-relativistic speed (v << c), inertial reference frame.

    Invalid Conditions:
        Raises ValueError if mass_kg <= 0 or inputs are non-finite.

    Numerical Limitations:
        Overflow risk only for extreme ratios near float limits.
    """
    f_net = _validate_finite_number(net_force_n, "net_force_n")
    m = _validate_finite_number(mass_kg, "mass_kg")
    if m <= 0.0:
        raise ValueError("mass_kg must be strictly positive.")
    return f_net / m


def linear_impulse_momentum(
    mass_kg: float,
    v_initial_m_s: float,
    constant_force_n: float,
    dt_s: float,
) -> dict[str, float]:
    """Apply the 1D linear impulse-momentum theorem for a constant force.

    Args:
        mass_kg: Particle mass m > 0 [kg].
        v_initial_m_s: Initial velocity v_1 [m/s].
        constant_force_n: Constant net force F [N].
        dt_s: Time interval Delta t >= 0 [s].

    Returns:
        Dictionary with impulse_n_s [N*s], p_initial_kg_m_s [kg*m/s],
        p_final_kg_m_s [kg*m/s], and v_final_m_s [m/s].

    Assumptions:
        Constant mass and constant net force over dt_s in an inertial frame.

    Invalid Conditions:
        Raises ValueError if mass_kg <= 0, dt_s < 0, or inputs are non-finite.

    Numerical Limitations:
        IEEE 754 double-precision arithmetic.
    """
    m = _validate_finite_number(mass_kg, "mass_kg")
    v1 = _validate_finite_number(v_initial_m_s, "v_initial_m_s")
    f = _validate_finite_number(constant_force_n, "constant_force_n")
    dt = _validate_finite_number(dt_s, "dt_s")
    if m <= 0.0:
        raise ValueError("mass_kg must be strictly positive.")
    if dt < 0.0:
        raise ValueError("dt_s must be non-negative.")
    impulse = f * dt
    p1 = m * v1
    p2 = p1 + impulse
    return {
        "impulse_n_s": impulse,
        "p_initial_kg_m_s": p1,
        "p_final_kg_m_s": p2,
        "v_final_m_s": p2 / m,
    }


def mechanical_energy_state(
    mass_kg: float,
    speed_m_s: float,
    height_m: float,
    gravity_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> dict[str, float]:
    """Evaluate translational kinetic, gravitational potential, and total mechanical energy.

    Args:
        mass_kg: Particle mass m > 0 [kg].
        speed_m_s: Particle speed v >= 0 [m/s].
        height_m: Elevation h relative to chosen datum [m].
        gravity_m_s2: Uniform gravitational field magnitude g > 0 [m/s^2].

    Returns:
        Dictionary with kinetic_energy_j [J], potential_energy_j [J],
        and total_mechanical_energy_j [J].

    Assumptions:
        Classical point particle in a uniform vertical gravitational field near a
        datum; rotational energy and relativistic effects omitted.

    Invalid Conditions:
        Raises ValueError if mass_kg <= 0, speed_m_s < 0, gravity_m_s2 <= 0, or non-finite.

    Numerical Limitations:
        Double-precision floating-point arithmetic.
    """
    m = _validate_finite_number(mass_kg, "mass_kg")
    v = _validate_finite_number(speed_m_s, "speed_m_s")
    h = _validate_finite_number(height_m, "height_m")
    g = _validate_finite_number(gravity_m_s2, "gravity_m_s2")
    if m <= 0.0:
        raise ValueError("mass_kg must be strictly positive.")
    if v < 0.0:
        raise ValueError("speed_m_s must be non-negative.")
    if g <= 0.0:
        raise ValueError("gravity_m_s2 must be strictly positive.")
    k_j = 0.5 * m * v * v
    u_j = m * g * h
    return {
        "kinetic_energy_j": k_j,
        "potential_energy_j": u_j,
        "total_mechanical_energy_j": k_j + u_j,
    }


def work_constant_force_2d(
    force_xy_n: Sequence[float], displacement_xy_m: Sequence[float]
) -> float:
    """Compute scalar mechanical work W = F . Delta r for a constant 2D force.

    Args:
        force_xy_n: Constant force vector (Fx, Fy) [N].
        displacement_xy_m: Displacement vector (dx, dy) [m].

    Returns:
        Mechanical work W [J].

    Assumptions:
        Constant force vector acting on a point particle along straight or
        path-independent displacement in a Euclidean plane.

    Invalid Conditions:
        Raises ValueError/TypeError for invalid vector dimensions or non-finite values.

    Numerical Limitations:
        IEEE 754 double-precision dot product.
    """
    fx, fy = _validate_vec2(force_xy_n, "force_xy_n")
    dx, dy = _validate_vec2(displacement_xy_m, "displacement_xy_m")
    return fx * dx + fy * dy


def constant_angular_acceleration(
    theta0_rad: float, omega0_rad_s: float, alpha_rad_s2: float, t_s: float
) -> dict[str, float]:
    """Compute fixed-axis angular position and velocity under constant angular acceleration.

    Args:
        theta0_rad: Initial angular coordinate theta_0 [rad].
        omega0_rad_s: Initial angular velocity omega_0 [rad/s] (CCW positive).
        alpha_rad_s2: Constant angular acceleration alpha [rad/s^2] (CCW positive).
        t_s: Elapsed time t >= 0 [s].

    Returns:
        Dictionary with theta_rad [rad] and omega_rad_s [rad/s].

    Assumptions:
        Idealized rigid body rotating about a single fixed axis with constant alpha.

    Invalid Conditions:
        Raises ValueError if t_s < 0 or inputs are non-finite.

    Numerical Limitations:
        Double-precision floating-point arithmetic.
    """
    th0 = _validate_finite_number(theta0_rad, "theta0_rad")
    w0 = _validate_finite_number(omega0_rad_s, "omega0_rad_s")
    al = _validate_finite_number(alpha_rad_s2, "alpha_rad_s2")
    t = _validate_finite_number(t_s, "t_s")
    if t < 0.0:
        raise ValueError("t_s must be non-negative.")
    return {
        "theta_rad": th0 + w0 * t + 0.5 * al * t * t,
        "omega_rad_s": w0 + al * t,
    }


def euler_step_1d_motion(
    x0_m: float, v0_m_s: float, accel_m_s2: float, dt_s: float, steps: int
) -> dict[str, float]:
    """Integrate 1D constant-acceleration motion via explicit Euler and compare to exact.

    Explicit Euler update:
        x_{k+1} = x_k + v_k * dt
        v_{k+1} = v_k + a * dt

    Args:
        x0_m: Initial position [m].
        v0_m_s: Initial velocity [m/s].
        accel_m_s2: Constant acceleration [m/s^2].
        dt_s: Time step size dt > 0 [s].
        steps: Number of discrete steps (1 <= steps <= 10000).

    Returns:
        Dictionary with t_final_s [s], x_euler_m [m], v_euler_m_s [m/s],
        x_exact_m [m], and abs_position_error_m [m].

    Assumptions:
        Constant acceleration; illustrates first-order O(dt) global position
        discretization error of explicit Euler integration:
        x_exact - x_euler = 0.5 * a * N * dt^2 = 0.5 * a * T * dt.

    Invalid Conditions:
        Raises ValueError if dt_s <= 0, steps < 1, steps > MAX_EULER_STEPS, or non-finite.
        Raises TypeError if steps is not an integer (or is a bool).

    Numerical Limitations:
        Both truncation error O(dt) and cumulative floating-point rounding occur.
    """
    x = _validate_finite_number(x0_m, "x0_m")
    v = _validate_finite_number(v0_m_s, "v0_m_s")
    a = _validate_finite_number(accel_m_s2, "accel_m_s2")
    dt = _validate_finite_number(dt_s, "dt_s")
    if isinstance(steps, bool) or not isinstance(steps, int):
        raise TypeError("steps must be an integer.")
    if dt <= 0.0:
        raise ValueError("dt_s must be strictly positive.")
    if steps < 1 or steps > MAX_EULER_STEPS:
        raise ValueError(f"steps must be between 1 and {MAX_EULER_STEPS}.")

    x0 = x
    v0 = v
    for _ in range(steps):
        x = x + v * dt
        v = v + a * dt
    t_final = steps * dt
    x_exact = x0 + v0 * t_final + 0.5 * a * t_final * t_final
    return {
        "t_final_s": t_final,
        "x_euler_m": x,
        "v_euler_m_s": v,
        "x_exact_m": x_exact,
        "abs_position_error_m": abs(x_exact - x),
    }


if __name__ == "__main__":
    res = constant_acceleration_1d(0.0, 2.0, 3.0, 4.0)
    print(f"1D motion at t=4 s: x={res['x_m']} m, v={res['v_m_s']} m/s")
