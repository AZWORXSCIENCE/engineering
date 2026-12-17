# Scientific Evidence and Provenance Record: Thermodynamics

- **Concept ID:** `engineering.fundamentals.thermodynamics`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Generation Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance

Metrological temperature definitions and exact molar gas constant $R$ were verified directly from BIPM SI Brochure (9th ed. v4.01), NIST SP 330 (2019), and CODATA 2022 (`JPCRD` 54, 033105). Classical engineering thermodynamics foundations were cross-checked across Çengel, Boles, & Kanoğlu (9th ed.), Moran et al. (9th ed.), OpenStax University Physics Vol. 2, and peer-reviewed pedagogical literature on entropy (Lambert, *J. Chem. Educ.*, 2002).

## 2. Claim-to-Source Mapping

| Scientific Claim / Principle | Source Key | Verified Location | Epistemic Classification |
| :--- | :--- | :--- | :--- |
| Exact Celsius–kelvin offset $t/^\circ\text{C} = T/\text{K} - 273.15$ and SI energy/temperature units | `bipm2026si`, `newell2019nist330` | BIPM Sec. 2.3.1, 2.3.4; NIST SP 330 Table 4 (p. 15) | Metrological standard |
| Exact CODATA 2022 molar gas constant $R = N_A k = 8.31446261815324$ J/(mol·K) | `mohr2025codata2022` | NIST CUU `Value?r` (`8.314 462 618...`) & JPCRD 54, 033105 ($R = N_A k$) | Exact SI defining-constant product |
| Open/closed/isolated systems, intensive vs. extensive properties, general energy balance, specific heats | `cengel2019thermodynamics`, `moran2018thermodynamics`, `openstax2016vol2` | Çengel Ch. 1–2, 4 (uses `in`/`out` subscript notation); Moran Ch. 1–3; OpenStax Vol. 2 Ch. 1, 3 | Established macroscopic principles & idealized models |
| Closed-system formal First Law sign convention $\Delta U = Q - W$ | `moran2018thermodynamics`, `openstax2016vol2` | Moran Ch. 2; OpenStax Vol. 2 Ch. 3 (Sec. 3.1–3.2) & Ch. 4 | Declared thermodynamic sign convention |
| Second Law (Clausius, Kelvin–Planck), reversible/irreversible processes, Carnot bound | `cengel2019thermodynamics`, `moran2018thermodynamics`, `openstax2016vol2` | Çengel Ch. 6–7; Moran Ch. 5–6; OpenStax Vol. 2 Ch. 4 (Sec. 4.1–4.2) | Established physical law & theoretical bound |
| Critique of equating entropy solely with "disorder"; energy-dispersal microstate framing | `lambert2002entropy` | *J. Chem. Educ.* 79(2), pp. 187–192 | Peer-reviewed scientific pedagogy |

## 3. Mathematical, Dimensional, and Computational Verification

- **Mathematical Verification:** Isobaric work integration, Clausius entropy integration for constant specific heat, and Carnot efficiency inequality from $\Delta S_{\text{universe}} \ge 0$ were verified symbolically; $R = N_A k$ exact decimal digits were verified via Python `Decimal` arithmetic.
- **Dimensional Consistency:** Checked over M–L–T–Θ–N: $[PV]=[nRT]=\text{J}$, $[mc\Delta T]=\text{J}$, $[Q_{\text{rev}}/T]=[mc\ln(T_2/T_1)]=\text{J/K}$, $[\eta_{\text{Carnot}}]=1$.
- **Independent Expected Values:** All 12 test cases derive exact analytical targets (exact SI offset 298.15 K, absolute zero 0.0 K, adiabatic compression sign check +150 J, exact decimal ideal-gas pressure 99,773.55141783888 Pa, $1000\ln(2)$ entropy change, zero-efficiency boundary, and invalid inverted reservoir rejection).
- **Actual Test Execution Status:**
  - Prototype Python 3.11.8 execution (AST, compile, stdlib audit, 12/12 tests): **PASS**.
  - Core Schema `1.2.0` validation of `concept.json`: **PASS (Prototype)**.
  - Post-export disk/ZIP verification: **NOT RUN / NOT AVAILABLE**.

## 4. Assumptions, Numerical Limitations, and Scientific Boundaries

- **Model Assumptions:** Macroscopic equilibrium, stationary closed systems, ideal gas ($Z = 1$), constant specific heat, single phase, reversible idealized bounds.
- **Numerical Limitations:** IEEE 754 floating point; `ideal_gas_pressure_pa` does not enforce real-gas compressibility or phase-boundary limits.
- **Limits of Idealized Models:** Excludes real-fluid equations of state, chemical/combustion kinetics, pressure-vessel engineering, hazardous heating, and operational thermal plant design.

## 5. Governance, AI Disclosure, and Pending Reviews

- **AI-Generated Research Disclosure:** Drafted by AI using verified standards, textbooks, peer-reviewed literature, and sandboxed prototype checks.
- **Pending Independent Human Scientific Review & Formal Rights Clearance:** Required before advancing beyond `L0` or altering `NOASSERTION`.
