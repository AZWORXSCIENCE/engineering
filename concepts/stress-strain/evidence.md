# Scientific Evidence and Provenance Record: Stress and Strain

- **Concept ID:** `engineering.fundamentals.stress-strain`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Generation Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance

Authoritative mechanics-of-materials textbooks (Goodno & Gere 9th ed.; Beer et al. 8th ed.), open university courses (MIT OCW 2.001; OpenStax Vol. 1 Ch. 12), and SI metrology specifications (BIPM SI Brochure 9th ed. v4.01; NIST SP 330 & SP 811) were verified for bibliographic accuracy and section locations. All numerical illustrations use hypothetical classroom values rather than proprietary design tables.

## 2. Claim-to-Source Mapping

| Scientific Claim / Principle | Source Key | Verified Location | Epistemic Classification |
| :--- | :--- | :--- | :--- |
| Pascal (Pa = N/m²), radian, and dimensionless quantities of unit one | `bipm2026si`, `newell2019nist330`, `thompson2008nist811` | BIPM Sec. 2.3.4, 5.4.7; NIST SP 330 Table 4 (p. 15) & Sec. 5.4.7 (p. 33); NIST SP 811 Ch. 4–7 | Metrological standard |
| Continuum idealization, normal/shear stress and strain definitions | `goodno2018mechanics`, `beer2020materials`, `mitocw2001` | Goodno Ch. 1 (Sec. 1.1, 1.4, 1.8); Beer Ch. 1; MIT OCW 2.001 Part 3 | Continuum mathematical definitions |
| Uniaxial Hooke's law, axial elongation, Poisson's ratio, isotropic $G=E/[2(1+\nu)]$ | `goodno2018mechanics`, `beer2020materials`, `openstax2016vol1` | Goodno Sec. 1.7, 2.2, 3.6; Beer Ch. 2; OpenStax Vol. 1 Ch. 12 | Empirical linear constitutive model & isotropic elastic identity |
| Plasticity, yielding, stress concentrations, nonlinear material limitations | `goodno2018mechanics`, `mitocw2001` | Goodno Sec. 1.5–1.6, 2.10–2.11; MIT OCW 2.001 Part 6 | Phenomenological material behavior & model limits |

## 3. Mathematical, Dimensional, and Computational Verification

- **Mathematical Verification:** Algebraic combination of $\sigma = F/A$, $\varepsilon = \Delta L/L_0$, and $\sigma = E\varepsilon$ to yield $\Delta L = FL_0/(AE)$, small-angle expansion $\tan\gamma \approx \gamma$, and isotropic shear-modulus derivation $G = E/[2(1+\nu)]$ were verified symbolically.
- **Dimensional Consistency:** Checked over M–L–T: $[\sigma] = [\tau] = [E] = [G] = \text{Pa} = \text{kg}\cdot\text{m}^{-1}\cdot\text{s}^{-2}$; $[\varepsilon] = [\gamma] = [\nu] = 1$; $[FL_0/(AE)] = \text{m}$.
- **Independent Expected Values:** All 12 test cases use exact hand-derived rational values, sign-convention checks (`SS_S01`, `SS_S02`), isotropic elastic identity (`SS_I01`: 210 / 2.5 = 84 GPa), and stability/physical boundary rejection (`SS_X01` at $\nu = 0.5$, `SS_X02` at $\Delta L = -L_0$).
- **Actual Test Execution Status:**
  - Prototype Python 3.11.8 execution (AST, compile, stdlib audit, 12/12 tests): **PASS**.
  - Core Schema `1.2.0` validation of `concept.json`: **PASS (Prototype)**.
  - Post-export disk/ZIP checks: **NOT RUN / NOT AVAILABLE**.

## 4. Assumptions, Numerical Limitations, and Scientific Boundaries

- **Model Assumptions:** Homogeneous, isotropic, isothermal continuum; small strain ($|\varepsilon| \ll 1$); uniform uniaxial section; strictly below proportional limit.
- **Numerical Limitations:** Functions evaluate idealized linear equations without capping stress at yield/fracture limits; users must verify regime validity externally.
- **Limits of Idealized Models:** Excludes real component sizing, allowable working stresses, structural reinforcement, buckling, fatigue, fracture mechanics, and safety certification.

## 5. Governance, AI Disclosure, and Pending Reviews

- **AI-Generated Research Disclosure:** AI-authored educational research package using verified academic sources and sandboxed prototype execution.
- **Pending Independent Human Scientific Review & Formal Rights Clearance:** Required prior to validation promotion above `L0` or license assignment beyond `NOASSERTION`.
