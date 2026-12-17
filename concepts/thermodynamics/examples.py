"""Educational computational examples for AZWORXSCIENCE Engineering: Thermodynamics.

Concept ID: engineering.fundamentals.thermodynamics
Version: 0.1.0
License: NOASSERTION
Validation Level: L0

Scope Notice:
    All functions implement abstract, idealized macroscopic classroom
    thermodynamic state and energy-balance relations in coherent SI units.
    They must NOT be used for pressure-vessel sizing, combustion engineering,
    engine construction, hazardous heating, or operational thermal equipment design.

Thermodynamic Sign Convention (Closed Systems):
    Delta U = Q - W
- Q > 0: net heat transfer INTO the system across its boundary.
- W > 0: net work done BY the system on its surroundings (e.g., expansion).
- Delta U = U_2 - U_1: change in internal energy of the closed system [J].
"""

from __future__ import annotations

import math

CELSIUS_ZERO_IN_KELVIN = 273.15  # Exact BIPM SI Brochure (2019/2026) offset
MOLAR_GAS_CONSTANT_J_MOL_K = 8.31446261815324  # Exact CODATA 2022 R = N_A * k_B


def _validate_finite_number(value: float, name: str) -> float:
    """Validate that an input is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def celsius_to_kelvin(temp_c: float) -> float:
    """Convert Celsius temperature t [deg C] to thermodynamic temperature T [K].

    Args:
        temp_c: Temperature in degrees Celsius [deg C], must satisfy temp_c >= -273.15.

    Returns:
        Absolute temperature T >= 0 in kelvins [K].

    Assumptions:
        Exact SI definition T/K = t/degC + 273.15 (BIPM SI Brochure Sec. 2.3.1).

    Invalid Conditions:
        Raises ValueError if temp_c < -273.15 or input is non-finite.

    Numerical Limitations:
        Double-precision addition; -273.15 + 273.15 evaluates cleanly to 0.0.
    """
    tc = _validate_finite_number(temp_c, "temp_c")
    if tc < -CELSIUS_ZERO_IN_KELVIN:
        raise ValueError("temp_c cannot be below absolute zero (-273.15 deg C).")
    return tc + CELSIUS_ZERO_IN_KELVIN


def kelvin_to_celsius(temp_k: float) -> float:
    """Convert thermodynamic temperature T [K] to Celsius temperature t [deg C].

    Args:
        temp_k: Absolute temperature T >= 0 [K].

    Returns:
        Celsius temperature t >= -273.15 [deg C].

    Assumptions:
        Exact SI definition t/degC = T/K - 273.15 (BIPM SI Brochure Sec. 2.3.1).

    Invalid Conditions:
        Raises ValueError if temp_k < 0 or input is non-finite.

    Numerical Limitations:
        Double-precision subtraction.
    """
    tk = _validate_finite_number(temp_k, "temp_k")
    if tk < 0.0:
        raise ValueError("temp_k must be non-negative (>= 0 K).")
    return tk - CELSIUS_ZERO_IN_KELVIN


def first_law_closed_system_delta_u_j(
    heat_in_j: float, work_by_system_j: float
) -> float:
    """Compute closed-system internal energy change Delta U = Q - W.

    Args:
        heat_in_j: Net heat transfer into the system Q [J] (+ in, - out).
        work_by_system_j: Net work done by the system W [J] (+ by system, - on system).

    Returns:
        Change in internal energy Delta U [J].

    Assumptions:
        Closed stationary system (negligible macroscopic kinetic and potential
        energy changes, Delta KE = 0, Delta PE = 0).

    Invalid Conditions:
        Raises ValueError/TypeError for non-finite or non-numeric inputs.

    Numerical Limitations:
        Subtraction of nearly equal large energies can cause floating-point cancellation.
    """
    q = _validate_finite_number(heat_in_j, "heat_in_j")
    w = _validate_finite_number(work_by_system_j, "work_by_system_j")
    return q - w


def sensible_heat_transfer_j(
    mass_kg: float, specific_heat_j_kg_k: float, delta_temp_k: float
) -> float:
    """Compute idealized sensible thermal energy transfer Q = m * c * Delta T.

    Args:
        mass_kg: System mass m > 0 [kg].
        specific_heat_j_kg_k: Constant specific heat capacity c > 0 [J/(kg*K)].
        delta_temp_k: Temperature change Delta T = T_2 - T_1 [K] (numerically equal in deg C).

    Returns:
        Sensible heat transfer Q [J].

    Assumptions:
        Constant specific heat capacity over the temperature interval, single-phase
        behavior (no phase change or chemical reaction), and specified path
        (e.g., constant pressure using c_p or constant volume using c_v).

    Invalid Conditions:
        Raises ValueError if mass_kg <= 0, specific_heat_j_kg_k <= 0, or non-finite.

    Numerical Limitations:
        Ignores temperature dependence c(T) present in real substances.
    """
    m = _validate_finite_number(mass_kg, "mass_kg")
    c = _validate_finite_number(specific_heat_j_kg_k, "specific_heat_j_kg_k")
    dt = _validate_finite_number(delta_temp_k, "delta_temp_k")
    if m <= 0.0:
        raise ValueError("mass_kg must be strictly positive.")
    if c <= 0.0:
        raise ValueError("specific_heat_j_kg_k must be strictly positive.")
    return m * c * dt


def ideal_gas_pressure_pa(
    moles_mol: float, temp_k: float, volume_m3: float
) -> float:
    """Compute equilibrium pressure P = n * R * T / V from the ideal-gas equation of state.

    Args:
        moles_mol: Amount of substance n > 0 [mol].
        temp_k: Absolute temperature T > 0 [K].
        volume_m3: System volume V > 0 [m^3].

    Returns:
        Ideal-gas pressure P [Pa].

    Assumptions:
        Ideal-gas limit (negligible intermolecular forces and negligible molecular
        volume; valid approximately at low reduced pressure and high reduced temperature).
        Uses exact CODATA 2022 molar gas constant R = 8.31446261815324 J/(mol*K).

    Invalid Conditions:
        Raises ValueError if moles_mol <= 0, temp_k <= 0, volume_m3 <= 0, or non-finite.

    Numerical Limitations:
        Real gases deviate substantially near saturation or high pressure (compressibility Z != 1).
    """
    n = _validate_finite_number(moles_mol, "moles_mol")
    t = _validate_finite_number(temp_k, "temp_k")
    v = _validate_finite_number(volume_m3, "volume_m3")
    if n <= 0.0:
        raise ValueError("moles_mol must be strictly positive.")
    if t <= 0.0:
        raise ValueError("temp_k must be strictly positive.")
    if v <= 0.0:
        raise ValueError("volume_m3 must be strictly positive.")
    return (n * MOLAR_GAS_CONSTANT_J_MOL_K * t) / v


def isobaric_boundary_work_j(pressure_pa: float, delta_volume_m3: float) -> float:
    """Compute quasi-equilibrium constant-pressure boundary work W = P * Delta V.

    Args:
        pressure_pa: Constant absolute pressure P > 0 [Pa].
        delta_volume_m3: Volume change Delta V = V_2 - V_1 [m^3] (+ expansion, - compression).

    Returns:
        Boundary work done BY the system W [J].

    Assumptions:
        Quasi-equilibrium (internally reversible) moving-boundary process at uniform
        constant pressure P without shaft, electrical, or frictional boundary losses.

    Invalid Conditions:
        Raises ValueError if pressure_pa <= 0 or inputs are non-finite.

    Numerical Limitations:
        IEEE 754 floating-point product.
    """
    p = _validate_finite_number(pressure_pa, "pressure_pa")
    dv = _validate_finite_number(delta_volume_m3, "delta_volume_m3")
    if p <= 0.0:
        raise ValueError("pressure_pa must be strictly positive.")
    return p * dv


def isothermal_reversible_entropy_change_j_k(
    heat_rev_in_j: float, temp_k: float
) -> float:
    """Compute entropy change Delta S = Q_rev / T for an internally reversible isothermal process.

    Args:
        heat_rev_in_j: Reversible heat transfer into the system Q_rev [J].
        temp_k: Constant absolute boundary temperature T > 0 [K].

    Returns:
        Entropy change Delta S [J/K].

    Assumptions:
        Internally reversible heat transfer at constant thermodynamic temperature T.
        For irreversible processes at constant boundary temperature, Delta S > Q / T.

    Invalid Conditions:
        Raises ValueError if temp_k <= 0 or inputs are non-finite.

    Numerical Limitations:
        Double-precision floating-point division.
    """
    q_rev = _validate_finite_number(heat_rev_in_j, "heat_rev_in_j")
    t = _validate_finite_number(temp_k, "temp_k")
    if t <= 0.0:
        raise ValueError("temp_k must be strictly positive.")
    return q_rev / t


def constant_heat_capacity_entropy_change_j_k(
    mass_kg: float,
    specific_heat_j_kg_k: float,
    t_initial_k: float,
    t_final_k: float,
) -> float:
    """Compute entropy change Delta S = m * c * ln(T_2 / T_1) for constant specific heat.

    Args:
        mass_kg: Mass m > 0 [kg].
        specific_heat_j_kg_k: Constant specific heat c > 0 [J/(kg*K)].
        t_initial_k: Initial absolute temperature T_1 > 0 [K].
        t_final_k: Final absolute temperature T_2 > 0 [K].

    Returns:
        Entropy change Delta S [J/K].

    Assumptions:
        Incompressible substance (or ideal gas along a constant-volume/constant-pressure
        path using c_v or c_p respectively) with constant specific heat and no phase change.

    Invalid Conditions:
        Raises ValueError if any argument <= 0 or non-finite.

    Numerical Limitations:
        Uses natural logarithm math.log; assumes c is independent of temperature.
    """
    m = _validate_finite_number(mass_kg, "mass_kg")
    c = _validate_finite_number(specific_heat_j_kg_k, "specific_heat_j_kg_k")
    t1 = _validate_finite_number(t_initial_k, "t_initial_k")
    t2 = _validate_finite_number(t_final_k, "t_final_k")
    if m <= 0.0 or c <= 0.0 or t1 <= 0.0 or t2 <= 0.0:
        raise ValueError("mass_kg, specific_heat_j_kg_k, t_initial_k, and t_final_k must be > 0.")
    return m * c * math.log(t2 / t1)


def carnot_efficiency_bound(t_cold_k: float, t_hot_k: float) -> float:
    """Compute the theoretical reversible Carnot thermal efficiency upper bound.

    Formula:
        eta_Carnot = 1 - T_C / T_H

    Args:
        t_cold_k: Cold thermal reservoir absolute temperature T_C > 0 [K].
        t_hot_k: Hot thermal reservoir absolute temperature T_H >= T_C [K].

    Returns:
        Dimensionless Carnot thermal efficiency upper bound eta_Carnot in [0, 1).

    Assumptions:
        Reversible cyclic heat engine operating strictly between two idealized
        constant-temperature thermal reservoirs. Real irreversible cycles achieve
        strictly lower efficiency (eta_actual < eta_Carnot).

    Invalid Conditions:
        Raises ValueError if t_cold_k <= 0, t_hot_k <= 0, t_cold_k > t_hot_k, or non-finite.

    Numerical Limitations:
        Temperatures MUST be in kelvins (absolute thermodynamic scale), never Celsius.
    """
    tc = _validate_finite_number(t_cold_k, "t_cold_k")
    th = _validate_finite_number(t_hot_k, "t_hot_k")
    if tc <= 0.0 or th <= 0.0:
        raise ValueError("Reservoir temperatures must be strictly positive in kelvins.")
    if tc > th:
        raise ValueError("t_cold_k must be less than or equal to t_hot_k.")
    return 1.0 - (tc / th)


if __name__ == "__main__":
    print(f"25 deg C in K: {celsius_to_kelvin(25.0):.2f} K")
    print(f"Carnot bound (300 K, 600 K): {carnot_efficiency_bound(300.0, 600.0):.4f}")
