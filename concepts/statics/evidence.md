# Scientific Evidence and Provenance Record: Statics

- **Concept ID:** `engineering.fundamentals.statics`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Generation Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance

Bibliographic metadata, structural chapter outlines, and SI metrological standards were verified from primary standards bodies (BIPM, NIST), university open courseware (MIT OCW 2.001, OpenStax University Physics Vol. 1), and standard engineering mechanics textbooks (Hibbeler 14th ed.; Beer et al. 12th ed.). All explanations, derivations, Python code, and numerical test cases were authored originally for classroom-level conceptual education without reproducing copyrighted text or figures.

## 2. Claim-to-Source Mapping

| Scientific Claim / Principle | Source Key | Verified Location | Epistemic Classification |
| :--- | :--- | :--- | :--- |
| SI base and derived units (N, m, rad, unit one) and SI quantity/unit style rules | `bipm2026si`, `newell2019nist330`, `thompson2008nist811` | BIPM Sec. 2.3.4, 5.4.7; NIST SP 330 Table 4 (p. 15); NIST SP 811 Ch. 4–7 | Metrological standard |
| Particle and rigid-body idealizations, Newton's laws in inertial frames, 2D force decomposition | `hibbeler2016statics`, `beer2018vector`, `openstax2016vol1` | Hibbeler Ch. 1 (Sec. 1.2–1.3), Ch. 2–3; Beer Ch. 1–2; OpenStax Vol. 1 Ch. 2, 5, 12 | Established classical mechanics & vector identity |
| Moments of forces, transmissibility, rigid-body equilibrium, reference-point invariance | `hibbeler2016statics`, `beer2018vector`, `mitocw2001` | Hibbeler Ch. 4–5; Beer Ch. 3–4; MIT OCW 2.001 Part 1 (Lectures 1–3) | Exact rigid-body mathematical model |
| Discrete center of mass | `hibbeler2016statics`, `beer2018vector`, `openstax2016vol1` | Hibbeler Ch. 9; Beer Sec. 5.1; OpenStax Vol. 1 Ch. 9 & 12 | Mathematical definition |
| Coulomb dry static friction inequality $|f_s| \le \mu_s N$ | `hibbeler2016statics`, `beer2018vector` | Hibbeler Ch. 8; Beer Sec. 8.1 | Simplified empirical constitutive model |

## 3. Mathematical, Dimensional, and Computational Verification

- **Mathematical Verification:** Component decomposition, cross-product moment expansion, reference-point invariance ($\sum M_{Q,z} = \sum M_{O,z} + (\mathbf{r}_{Q\to O}\times\sum\mathbf{F})_z$), and 1D support reaction formulas were verified algebraically.
- **Dimensional Consistency:** Verified across M–L–T base dimensions: $[\mathbf{F}] = \text{kg}\cdot\text{m}\cdot\text{s}^{-2} = \text{N}$, $[M_{O,z}] = \text{N}\cdot\text{m}$, $[\mu_s] = 1$, $[x_{\text{cm}}] = \text{m}$.
- **Independent Expected Values:** All 12 test cases in `test_cases.json` derive expected outputs analytically (3-4-5 triangles, $50\sqrt{3}$, exact rational moment balance about shifted point (10, −5) m, pure-couple counterexample, exact impending-slip boundary, and invalid negative magnitude rejection).
- **Actual Test Execution Status:**
  - Prototype execution in Python 3.11.8 (AST parse, compile, stdlib audit, 12/12 unit tests): **PASS**.
  - Core Schema `1.2.0` validation of `concept.json`: **PASS (Prototype)**.
  - Post-export on-disk file and ZIP verification: **NOT RUN / NOT AVAILABLE** (text-only delivery).

## 4. Assumptions, Numerical Limitations, and Scientific Boundaries

- **Model Assumptions:** Perfectly rigid bodies, inertial frame, coplanar forces, idealized point supports, dry Coulomb friction.
- **Numerical Limitations:** IEEE 754 double-precision floating-point arithmetic introduces ~10⁻¹⁶ rounding in trigonometric functions and potential cancellation if reference coordinates far exceed lever arms.
- **Limits of Idealized Models:** Mathematical equilibrium does NOT imply structural safety, strength adequacy, buckling resistance, or compliance with building codes. Computational verification confirms code correctness against idealized equations only—it never constitutes empirical validation or professional engineering approval.

## 5. Governance, AI Disclosure, and Pending Reviews

- **AI-Generated Research Disclosure:** Drafted by an AI research system using verified bibliographic sources and Python prototype execution.
- **Pending Independent Human Scientific Review:** Required before promotion above validation level `L0`.
- **Pending Formal Rights Clearance:** Third-party textbook/OER citations are referenced bibliographically only; no copyrighted material is copied. Repository license remains `NOASSERTION`.
