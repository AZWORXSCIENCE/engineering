"""Educational computational examples for AZWORXSCIENCE Engineering: Stress and Strain.

Concept ID: engineering.fundamentals.stress-strain
Version: 0.1.0
License: NOASSERTION
Validation Level: L0

Scope Notice:
    All functions represent idealized continuum, small-strain, homogeneous,
    isotropic linear-elastic classroom constitutive models in coherent SI units.
    They do NOT calculate real structural component dimensions, allowable working
    loads, safety factors, or failure thresholds for actual structures.

Sign Conventions:
- Positive axial force F > 0 produces tensile normal stress sigma > 0 and
      elongation Delta L > 0 (positive normal strain epsilon > 0).
- Negative axial force F < 0 produces compressive normal stress sigma < 0
      and shortening Delta L < 0 (negative normal strain epsilon < 0).
"""

from __future__ import annotations

import math


def _validate_finite_number(value: float, name: str) -> float:
    """Validate that an input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def normal_stress_pa(axial_force_n: float, area_m2: float) -> float:
    """Compute average engineering normal stress sigma = F / A.

    Args:
        axial_force_n: Centroidal axial force F [N] (+ tension, - compression).
        area_m2: Cross-sectional area A > 0 [m^2].

    Returns:
        Average normal stress sigma [Pa] (= N/m^2).

    Assumptions:
        Uniform stress distribution across an idealized prismatic cross section
        away from load-application stress concentrations (Saint-Venant region).

    Invalid Conditions:
        Raises ValueError if area_m2 <= 0 or inputs are non-finite.

    Numerical Limitations:
        Standard double-precision division; very small areas yield large magnitudes.
    """
    f = _validate_finite_number(axial_force_n, "axial_force_n")
    a = _validate_finite_number(area_m2, "area_m2")
    if a <= 0.0:
        raise ValueError("area_m2 must be strictly positive.")
    return f / a


def normal_strain(delta_length_m: float, original_length_m: float) -> float:
    """Compute average engineering normal strain epsilon = Delta L / L_0.

    Args:
        delta_length_m: Change in length Delta L [m] (must satisfy Delta L > -L_0).
        original_length_m: Initial undeformed gauge length L_0 > 0 [m].

    Returns:
        Dimensionless engineering normal strain epsilon [1 (dimensionless)].

    Assumptions:
        Uniform axial deformation; linear elasticity typically requires |epsilon| << 1.

    Invalid Conditions:
        Raises ValueError if original_length_m <= 0, delta_length_m <= -original_length_m,
        or inputs are non-finite.

    Numerical Limitations:
        Double-precision division; engineering strain diverges from true (logarithmic)
        strain when |epsilon| is not small.
    """
    dl = _validate_finite_number(delta_length_m, "delta_length_m")
    l0 = _validate_finite_number(original_length_m, "original_length_m")
    if l0 <= 0.0:
        raise ValueError("original_length_m must be strictly positive.")
    if dl <= -l0:
        raise ValueError("delta_length_m must be greater than -original_length_m.")
    return dl / l0


def shear_stress_pa(shear_force_n: float, shear_area_m2: float) -> float:
    """Compute average direct shear stress tau = V / A_s.

    Args:
        shear_force_n: Tangential shear force V [N].
        shear_area_m2: Cross-sectional area resisting shear A_s > 0 [m^2].

    Returns:
        Average shear stress tau [Pa].

    Assumptions:
        Uniform average shear distribution over an idealized planar section.

    Invalid Conditions:
        Raises ValueError if shear_area_m2 <= 0 or inputs are non-finite.

    Numerical Limitations:
        Double-precision floating-point division.
    """
    v = _validate_finite_number(shear_force_n, "shear_force_n")
    a_s = _validate_finite_number(shear_area_m2, "shear_area_m2")
    if a_s <= 0.0:
        raise ValueError("shear_area_m2 must be strictly positive.")
    return v / a_s


def shear_strain_small_angle(lateral_displacement_m: float, height_m: float) -> float:
    """Compute idealized small-angle engineering shear strain gamma = delta_s / h.

    Args:
        lateral_displacement_m: Relative tangential displacement delta_s [m].
        height_m: Perpendicular layer height h > 0 [m].

    Returns:
        Engineering shear strain gamma [rad (dimensionless)].

    Assumptions:
        Small-angle continuum approximation tan(gamma) approx gamma valid only for
        |delta_s / h| << 1.

    Invalid Conditions:
        Raises ValueError if height_m <= 0 or inputs are non-finite.

    Numerical Limitations:
        Linear approximation tan(gamma) approx gamma loses accuracy at large angles.
    """
    ds = _validate_finite_number(lateral_displacement_m, "lateral_displacement_m")
    h = _validate_finite_number(height_m, "height_m")
    if h <= 0.0:
        raise ValueError("height_m must be strictly positive.")
    return ds / h


def hookes_law_stress_pa(youngs_modulus_pa: float, strain: float) -> float:
    """Evaluate uniaxial linear-elastic Hooke's law sigma = E * epsilon.

    Args:
        youngs_modulus_pa: Hypothetical Young's modulus E > 0 [Pa].
        strain: Uniaxial engineering normal strain epsilon [1 (dimensionless)].

    Returns:
        Idealized linear-elastic normal stress sigma [Pa].

    Assumptions:
        Empirical linear constitutive relation valid ONLY below the proportional
        limit for a homogeneous, isotropic, isothermal, rate-independent solid.
        Does NOT detect yielding, plasticity, buckling, or fracture.

    Invalid Conditions:
        Raises ValueError if youngs_modulus_pa <= 0 or inputs are non-finite.

    Numerical Limitations:
        Does not clip stress at any material yield limit; user must enforce
        validity range externally.
    """
    e_mod = _validate_finite_number(youngs_modulus_pa, "youngs_modulus_pa")
    eps = _validate_finite_number(strain, "strain")
    if e_mod <= 0.0:
        raise ValueError("youngs_modulus_pa must be strictly positive.")
    return e_mod * eps


def axial_elongation_m(
    axial_force_n: float,
    original_length_m: float,
    area_m2: float,
    youngs_modulus_pa: float,
) -> float:
    """Compute idealized axial elongation Delta L = (F * L_0) / (A * E).

    Args:
        axial_force_n: Axial force F [N] (+ tension, - compression).
        original_length_m: Initial length L_0 > 0 [m].
        area_m2: Constant cross-sectional area A > 0 [m^2].
        youngs_modulus_pa: Constant Young's modulus E > 0 [Pa].

    Returns:
        Idealized axial change in length Delta L [m].

    Assumptions:
        Prismatic bar, uniform uniaxial stress, small linear-elastic deformation,
        no buckling in compression, constant temperature, no self-weight.

    Invalid Conditions:
        Raises ValueError if original_length_m <= 0, area_m2 <= 0,
        youngs_modulus_pa <= 0, or inputs are non-finite.

    Numerical Limitations:
        Double-precision floating-point arithmetic; assumes infinitesimal strain.
    """
    f = _validate_finite_number(axial_force_n, "axial_force_n")
    l0 = _validate_finite_number(original_length_m, "original_length_m")
    a = _validate_finite_number(area_m2, "area_m2")
    e_mod = _validate_finite_number(youngs_modulus_pa, "youngs_modulus_pa")
    if l0 <= 0.0:
        raise ValueError("original_length_m must be strictly positive.")
    if a <= 0.0:
        raise ValueError("area_m2 must be strictly positive.")
    if e_mod <= 0.0:
        raise ValueError("youngs_modulus_pa must be strictly positive.")
    return (f * l0) / (a * e_mod)


def lateral_strain_poisson(axial_strain: float, poissons_ratio: float) -> float:
    """Compute idealized lateral strain epsilon_lat = -nu * epsilon_axial.

    Args:
        axial_strain: Uniaxial longitudinal normal strain [1 (dimensionless)].
        poissons_ratio: Isotropic Poisson's ratio nu in (-1.0, 0.5) [1 (dimensionless)].

    Returns:
        Lateral normal strain epsilon_lat [1 (dimensionless)].

    Assumptions:
        Uniaxial stress state in a homogeneous, isotropic, linear-elastic continuum
        satisfying thermodynamic elastic stability bounds -1 < nu < 0.5.

    Invalid Conditions:
        Raises ValueError if poissons_ratio <= -1.0 or poissons_ratio >= 0.5,
        or inputs are non-finite.

    Numerical Limitations:
        Linear small-strain relation only.
    """
    eps = _validate_finite_number(axial_strain, "axial_strain")
    nu = _validate_finite_number(poissons_ratio, "poissons_ratio")
    if nu <= -1.0 or nu >= 0.5:
        raise ValueError("poissons_ratio must satisfy -1.0 < nu < 0.5 for isotropic stability.")
    return -nu * eps


def isotropic_shear_modulus_pa(youngs_modulus_pa: float, poissons_ratio: float) -> float:
    """Compute isotropic linear-elastic shear modulus G = E / (2 * (1 + nu)).

    Args:
        youngs_modulus_pa: Young's modulus E > 0 [Pa].
        poissons_ratio: Isotropic Poisson's ratio nu in (-1.0, 0.5) [1 (dimensionless)].

    Returns:
        Shear modulus G [Pa].

    Assumptions:
        Homogeneous, isotropic, linear-elastic continuum material.

    Invalid Conditions:
        Raises ValueError if youngs_modulus_pa <= 0, nu not in (-1.0, 0.5), or non-finite.

    Numerical Limitations:
        Standard double-precision division.
    """
    e_mod = _validate_finite_number(youngs_modulus_pa, "youngs_modulus_pa")
    nu = _validate_finite_number(poissons_ratio, "poissons_ratio")
    if e_mod <= 0.0:
        raise ValueError("youngs_modulus_pa must be strictly positive.")
    if nu <= -1.0 or nu >= 0.5:
        raise ValueError("poissons_ratio must satisfy -1.0 < nu < 0.5 for isotropic stability.")
    return e_mod / (2.0 * (1.0 + nu))


if __name__ == "__main__":
    sig = normal_stress_pa(20000.0, 0.0004)
    eps = sig / 200e9
    print(f"Hypothetical bar: sigma={sig/1e6:.2f} MPa, epsilon={eps:.6e}")
