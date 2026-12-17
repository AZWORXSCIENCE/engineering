"""Educational computational examples for AZWORXSCIENCE Engineering: Statics.

Concept ID: engineering.fundamentals.statics
Version: 0.1.0
License: NOASSERTION
Validation Level: L0

Scope Notice:
    All functions implement idealized classroom-level 2D particle and rigid-body
    statics equations in coherent SI units. They are intended strictly for
    foundational educational demonstrations and must NOT be used for real-world
    structural design, component sizing, load-bearing certification, or safety
    assessment.

Coordinate and Sign Conventions:
- Right-handed Cartesian plane (x, y) with +x right, +y upward, +z out of page.
- Angles are measured counterclockwise (CCW) from the +x axis in degrees.
- Moments M_z about a reference point O are positive CCW and negative clockwise (CW).
"""

from __future__ import annotations

import math
from typing import Sequence

MAX_COLLECTION_SIZE = 1000


def _validate_finite_number(value: float, name: str) -> float:
    """Validate that an input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def _validate_vec2(vec: Sequence[float], name: str) -> tuple[float, float]:
    """Validate a 2D numeric vector (x, y)."""
    if not isinstance(vec, (tuple, list)) or len(vec) != 2:
        raise ValueError(f"{name} must be a 2-element sequence (x, y).")
    return (
        _validate_finite_number(vec[0], f"{name}[0]"),
        _validate_finite_number(vec[1], f"{name}[1]"),
    )


def force_components_2d(magnitude_n: float, angle_deg: float) -> tuple[float, float]:
    """Decompose a 2D force vector into orthogonal Cartesian components.

    Args:
        magnitude_n: Force magnitude F >= 0 in newtons [N].
        angle_deg: Direction angle theta measured CCW from +x axis in degrees [deg].

    Returns:
        Tuple (Fx, Fy) in newtons [N].

    Assumptions:
        Idealized planar vector in a Euclidean Cartesian reference frame.

    Invalid Conditions:
        Raises ValueError if magnitude_n < 0 or any input is non-finite.
        Raises TypeError if inputs are non-numeric or booleans.

    Numerical Limitations:
        Uses IEEE 754 double-precision trigonometric functions; values such as
        cos(90 deg) may exhibit rounding residuals on the order of 1e-16.
    """
    mag = _validate_finite_number(magnitude_n, "magnitude_n")
    ang = _validate_finite_number(angle_deg, "angle_deg")
    if mag < 0.0:
        raise ValueError("magnitude_n must be non-negative.")
    rad = math.radians(ang)
    return (mag * math.cos(rad), mag * math.sin(rad))


def resultant_force_2d(forces_n: Sequence[Sequence[float]]) -> dict[str, float]:
    """Compute the vector resultant of a finite collection of coplanar 2D forces.

    Args:
        forces_n: Non-empty sequence (length 1..1000) of (Fx, Fy) pairs in newtons [N].

    Returns:
        Dictionary with keys:
- fx_n: Net x-component [N]
- fy_n: Net y-component [N]
- magnitude_n: Resultant magnitude ||R|| [N]
- angle_deg: Direction angle in (-180, 180] degrees [deg]; 0.0 if ||R|| == 0.

    Assumptions:
        Concurrent or free force vectors summed in a fixed inertial Cartesian frame.

    Invalid Conditions:
        Raises ValueError if forces_n is empty, exceeds MAX_COLLECTION_SIZE, or
        contains malformed/non-finite entries.

    Numerical Limitations:
        Sequential floating-point summation may accumulate minor rounding error
        when summing forces of widely differing magnitudes.
    """
    if not isinstance(forces_n, (list, tuple)) or len(forces_n) == 0:
        raise ValueError("forces_n must be a non-empty sequence of (Fx, Fy) vectors.")
    if len(forces_n) > MAX_COLLECTION_SIZE:
        raise ValueError(f"forces_n exceeds maximum allowed length {MAX_COLLECTION_SIZE}.")
    sum_x = 0.0
    sum_y = 0.0
    for idx, vec in enumerate(forces_n):
        fx, fy = _validate_vec2(vec, f"forces_n[{idx}]")
        sum_x += fx
        sum_y += fy
    mag = math.hypot(sum_x, sum_y)
    angle = 0.0 if mag == 0.0 else math.degrees(math.atan2(sum_y, sum_x))
    return {
        "fx_n": sum_x,
        "fy_n": sum_y,
        "magnitude_n": mag,
        "angle_deg": angle,
    }


def moment_2d_about_point(
    force_xy_n: Sequence[float],
    application_xy_m: Sequence[float],
    reference_xy_m: Sequence[float] = (0.0, 0.0),
) -> float:
    """Compute the scalar out-of-plane moment M_z of a 2D force about a reference point.

    Formula:
        M_z = (x - x_O) * F_y - (y - y_O) * F_x

    Args:
        force_xy_n: Force vector (Fx, Fy) in newtons [N].
        application_xy_m: Point of application (x, y) in meters [m].
        reference_xy_m: Reference point (x_O, y_O) in meters [m]. Defaults to (0.0, 0.0).

    Returns:
        Scalar z-component of moment M_z in newton-meters [N*m] (CCW positive).

    Assumptions:
        Idealized rigid body where the principle of transmissibility holds for
        external moment calculations along the force line of action.

    Invalid Conditions:
        Raises ValueError/TypeError for invalid vector dimensions or non-finite inputs.

    Numerical Limitations:
        Catastrophic cancellation can occur if reference and application coordinates
        are very large compared to their difference.
    """
    fx, fy = _validate_vec2(force_xy_n, "force_xy_n")
    px, py = _validate_vec2(application_xy_m, "application_xy_m")
    ox, oy = _validate_vec2(reference_xy_m, "reference_xy_m")
    rx = px - ox
    ry = py - oy
    return rx * fy - ry * fx


def check_rigid_body_equilibrium_2d(
    force_applications: Sequence[Sequence[Sequence[float]]],
    reference_xy_m: Sequence[float] = (0.0, 0.0),
    force_tol_n: float = 1e-9,
    moment_tol_nm: float = 1e-9,
) -> dict[str, float | bool]:
    """Evaluate 2D planar static equilibrium conditions for an idealized rigid body.

    Args:
        force_applications: Non-empty sequence (1..1000) of ((Fx, Fy), (x, y)) pairs
            in ([N], [m]).
        reference_xy_m: Reference point (x_O, y_O) in meters [m].
        force_tol_n: Absolute tolerance for |sum Fx| and |sum Fy| [N] (>= 0).
        moment_tol_nm: Absolute tolerance for |sum M_z| [N*m] (>= 0).

    Returns:
        Dictionary with sum_fx_n [N], sum_fy_n [N], sum_mz_nm [N*m],
        translational_equilibrium [bool], rotational_equilibrium [bool],
        and in_static_equilibrium [bool].

    Assumptions:
        Coplanar forces acting on a perfectly rigid body in an inertial frame.
        Mathematical equilibrium does NOT imply structural safety or strength adequacy.

    Invalid Conditions:
        Raises ValueError if inputs are empty, oversized, negative tolerances, or non-finite.

    Numerical Limitations:
        Boolean equilibrium classification depends on user-specified absolute tolerances.
    """
    if not isinstance(force_applications, (list, tuple)) or len(force_applications) == 0:
        raise ValueError("force_applications must be a non-empty sequence.")
    if len(force_applications) > MAX_COLLECTION_SIZE:
        raise ValueError(f"force_applications exceeds max length {MAX_COLLECTION_SIZE}.")
    f_tol = _validate_finite_number(force_tol_n, "force_tol_n")
    m_tol = _validate_finite_number(moment_tol_nm, "moment_tol_nm")
    if f_tol < 0.0 or m_tol < 0.0:
        raise ValueError("Tolerances must be non-negative.")
    ref = _validate_vec2(reference_xy_m, "reference_xy_m")

    sum_fx = 0.0
    sum_fy = 0.0
    sum_mz = 0.0
    for idx, item in enumerate(force_applications):
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            raise ValueError(f"force_applications[{idx}] must be ((Fx, Fy), (x, y)).")
        f_vec = _validate_vec2(item[0], f"force_applications[{idx}][0]")
        p_vec = _validate_vec2(item[1], f"force_applications[{idx}][1]")
        sum_fx += f_vec[0]
        sum_fy += f_vec[1]
        sum_mz += moment_2d_about_point(f_vec, p_vec, ref)

    trans_eq = abs(sum_fx) <= f_tol and abs(sum_fy) <= f_tol
    rot_eq = abs(sum_mz) <= m_tol
    return {
        "sum_fx_n": sum_fx,
        "sum_fy_n": sum_fy,
        "sum_mz_nm": sum_mz,
        "translational_equilibrium": trans_eq,
        "rotational_equilibrium": rot_eq,
        "in_static_equilibrium": trans_eq and rot_eq,
    }


def center_of_mass_discrete_2d(
    point_masses: Sequence[Sequence[float]],
) -> tuple[float, float]:
    """Compute the 2D center of mass of a finite set of discrete point masses.

    Args:
        point_masses: Non-empty sequence (1..1000) of (mass_kg, x_m, y_m) tuples
            with mass_kg > 0 [kg] and coordinates in [m].

    Returns:
        Tuple (x_cm, y_cm) in meters [m].

    Assumptions:
        Discrete idealized point masses in uniform Euclidean space.

    Invalid Conditions:
        Raises ValueError if empty, oversized, any mass_kg <= 0, or non-finite values.

    Numerical Limitations:
        Standard double-precision weighted average.
    """
    if not isinstance(point_masses, (list, tuple)) or len(point_masses) == 0:
        raise ValueError("point_masses must be a non-empty sequence.")
    if len(point_masses) > MAX_COLLECTION_SIZE:
        raise ValueError(f"point_masses exceeds max length {MAX_COLLECTION_SIZE}.")
    total_mass = 0.0
    mx_sum = 0.0
    my_sum = 0.0
    for idx, entry in enumerate(point_masses):
        if not isinstance(entry, (list, tuple)) or len(entry) != 3:
            raise ValueError(f"point_masses[{idx}] must be (mass_kg, x_m, y_m).")
        m = _validate_finite_number(entry[0], f"point_masses[{idx}][0]")
        x = _validate_finite_number(entry[1], f"point_masses[{idx}][1]")
        y = _validate_finite_number(entry[2], f"point_masses[{idx}][2]")
        if m <= 0.0:
            raise ValueError("Each mass_kg must be strictly positive.")
        total_mass += m
        mx_sum += m * x
        my_sum += m * y
    return (mx_sum / total_mass, my_sum / total_mass)


def static_friction_check(
    normal_force_n: float,
    applied_tangential_n: float,
    mu_static: float,
) -> dict[str, float | bool]:
    """Evaluate conceptual Coulomb dry static friction equilibrium threshold.

    Args:
        normal_force_n: Normal contact force magnitude N >= 0 [N].
        applied_tangential_n: Applied tangential force F_t [N] (signed).
        mu_static: Coefficient of static friction mu_s >= 0 [dimensionless].

    Returns:
        Dictionary containing:
- max_static_friction_n: f_{s,max} = mu_s * N [N]
- required_friction_n: -F_t if within threshold, else -sign(F_t)*f_{s,max} [N]
- impending_slip: True if |F_t| > f_{s,max} (slip initiated in idealized model)
- static_equilibrium_possible: True if |F_t| <= f_{s,max}

    Assumptions:
        Idealized dry Coulomb friction independent of apparent contact area and
        surface micro-topography. Conceptual classroom model only.

    Invalid Conditions:
        Raises ValueError if normal_force_n < 0, mu_static < 0, or inputs are non-finite.

    Numerical Limitations:
        Exact boundary comparison |F_t| <= mu_s * N is sensitive to floating-point rounding.
    """
    n_force = _validate_finite_number(normal_force_n, "normal_force_n")
    f_tan = _validate_finite_number(applied_tangential_n, "applied_tangential_n")
    mu_s = _validate_finite_number(mu_static, "mu_static")
    if n_force < 0.0:
        raise ValueError("normal_force_n must be non-negative.")
    if mu_s < 0.0:
        raise ValueError("mu_static must be non-negative.")
    f_max = mu_s * n_force
    possible = abs(f_tan) <= f_max
    if possible:
        req = -f_tan
    else:
        req = -math.copysign(f_max, f_tan)
    return {
        "max_static_friction_n": f_max,
        "required_friction_n": req,
        "impending_slip": not possible,
        "static_equilibrium_possible": possible,
    }


def solve_two_point_vertical_reactions_1d(
    span_m: float,
    point_loads_n_m: Sequence[Sequence[float]],
) -> tuple[float, float]:
    """Solve idealized vertical equilibrium reactions at x=0 and x=L on a rigid line.

    Args:
        span_m: Distance L > 0 between abstract supports A (x=0) and B (x=L) [m].
        point_loads_n_m: Non-empty sequence (1..1000) of (downward_force_n, x_m)
            pairs where 0 <= x_m <= span_m. Positive downward_force_n acts in -y.

    Returns:
        Tuple (R_A, R_B) of upward vertical reaction forces [N] satisfying
        R_A + R_B = sum(P_i) and L * R_B = sum(P_i * x_i).

    Assumptions:
        Weightless, perfectly rigid 1D line segment with idealized frictionless
        pin/roller mathematical boundary constraints. Not a structural beam design tool.

    Invalid Conditions:
        Raises ValueError if span_m <= 0, point_loads_n_m is empty/oversized,
        or any load coordinate falls outside [0, span_m].

    Numerical Limitations:
        Standard IEEE 754 floating-point arithmetic.
    """
    span = _validate_finite_number(span_m, "span_m")
    if span <= 0.0:
        raise ValueError("span_m must be strictly positive.")
    if not isinstance(point_loads_n_m, (list, tuple)) or len(point_loads_n_m) == 0:
        raise ValueError("point_loads_n_m must be a non-empty sequence.")
    if len(point_loads_n_m) > MAX_COLLECTION_SIZE:
        raise ValueError(f"point_loads_n_m exceeds max length {MAX_COLLECTION_SIZE}.")
    total_load = 0.0
    moment_about_a = 0.0
    for idx, pair in enumerate(point_loads_n_m):
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError(f"point_loads_n_m[{idx}] must be (downward_force_n, x_m).")
        p_val = _validate_finite_number(pair[0], f"point_loads_n_m[{idx}][0]")
        x_val = _validate_finite_number(pair[1], f"point_loads_n_m[{idx}][1]")
        if x_val < 0.0 or x_val > span:
            raise ValueError("Load coordinate x_m must lie within [0, span_m].")
        total_load += p_val
        moment_about_a += p_val * x_val
    r_b = moment_about_a / span
    r_a = total_load - r_b
    return (r_a, r_b)


if __name__ == "__main__":
    fx, fy = force_components_2d(100.0, 60.0)
    print(f"Components of 100 N at 60 deg: Fx={fx:.3f} N, Fy={fy:.3f} N")
    ra, rb = solve_two_point_vertical_reactions_1d(4.0, [(120.0, 1.0)])
    print(f"Idealized reactions for 120 N at x=1 m on L=4 m: R_A={ra:.2f} N, R_B={rb:.2f} N")
