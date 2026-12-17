# Stress and Strain

## 1. Concept Identification

- **Concept ID:** `engineering.fundamentals.stress-strain`
- **Version:** `0.1.0`
- **Domain:** Engineering (`beginner`)
- **Validation Level:** `L0` (Draft research package; pending human review and rights clearance)
- **License:** `NOASSERTION`

## 2. Introduction

While statics idealizes bodies as perfectly rigid, every real solid deforms under applied loads [@goodno2018mechanics; @beer2020materials]. Mechanics of deformable bodies bridges external equilibrium forces (`engineering.fundamentals.statics`) to internal material response by introducing **stress** (internal force intensity per unit area) and **strain** (normalized geometric deformation).

## 3. Scientific Motivation

Knowing that an abstract rod carries an internal force of 20 kN reveals nothing about whether it stretches imperceptibly or permanently yields unless cross-sectional geometry and material stiffness are accounted for. Normalizing force by area and elongation by initial length separates geometry from intrinsic material constitutive behavior [@mitocw2001].

## 4. Learning Objectives

1. Explain the continuum idealization and define average engineering normal stress, shear stress, normal strain, and small-angle shear strain.
2. Apply uniaxial Hooke's law, axial elongation, Poisson's lateral-strain relation, and the isotropic shear-modulus identity using hypothetical SI parameters.
3. Distinguish exact equilibrium/kinematic definitions from empirical constitutive approximations.
4. Explain elastic versus conceptual plastic, yield, and failure behavior, material variability, and why mathematical stress does not equal structural safety.

## 5. Definitions

- **Continuum Idealization:** Real matter consists of discrete atoms, crystals, or grains; the continuum hypothesis averages over scales far larger than atomic/microstructural dimensions so mass density, displacement, stress, and strain can be treated as smooth continuous fields [@goodno2018mechanics].
- **Normal Stress ($\sigma$):** Intensity of internal force acting perpendicular to an imagined cut section, averaged as $\sigma = F / A$ (+ tension, − compression).
- **Shear Stress ($\tau$):** Intensity of internal force acting tangentially within a cut section, averaged as $\tau = V / A_s$.
- **Normal Strain ($\varepsilon$):** Dimensionless relative change in length $\varepsilon = \Delta L / L_0$ (+ elongation, − contraction).
- **Shear Strain ($\gamma$):** Small-angle change (in radians) of an initially right angle between two orthogonal material lines; for uniform simple shear, $\gamma \approx \delta_s / h$ [@beer2020materials].
- **Elastic vs. Plastic Deformation:** Elastic deformation is fully recoverable upon unloading (returning to original geometry). Conceptual plastic deformation involves permanent, irreversible rearrangement (e.g., dislocation slip in crystalline solids) that persists after load removal [@goodno2018mechanics].
- **Young's Modulus ($E$) and Poisson's Ratio ($\nu$):** For an idealized linear-elastic isotropic solid, $E = \sigma/\varepsilon$ quantifies axial stiffness [Pa], while $\nu = -\varepsilon_{\text{lat}}/\varepsilon_{\text{axial}}$ quantifies transverse contraction during axial tension [@goodno2018mechanics].

## 6. Mathematical Foundations

Using the method of sections from statics, an imaginary cut through an axially loaded prismatic bar reveals internal resultant axial force $F$ or tangential shear force $V$. The kinematic definitions $\varepsilon = \Delta L / L_0$ and $\gamma \approx \delta_s / h$ relate geometry to strain. Coupling them with the **empirical linear-elastic constitutive assumption** (uniaxial Hooke's law, $\sigma = E\varepsilon$) yields the axial force-elongation relation:

$$\Delta L = \varepsilon L_0 = \frac{\sigma}{E} L_0 = \frac{F L_0}{A E}$$

For a homogeneous, isotropic, linear-elastic continuum, only two elastic constants are independent; shear modulus $G$ relates to $E$ and $\nu$ via $G = E / [2(1 + \nu)]$, with thermodynamic elastic stability requiring $-1 < \nu < 0.5$ [@goodno2018mechanics].

## 7. Engineering Principles

- **Linear Elasticity as a Restricted Approximation:** Hooke's law is *not* a universal physical law; it is a first-order Taylor approximation valid only below the **proportional limit** for small strains ($|\varepsilon| \ll 1$), quasi-static loading, and constant temperature [@goodno2018mechanics].
- **Conceptual Yield and Failure Regimes:** Beyond the proportional and elastic limits, ductile materials exhibit yielding (large strain increases for small stress changes) followed by strain hardening, necking, and fracture; brittle materials fracture with minimal prior plastic strain [@beer2020materials].
- **Material Variability and Geometry Effects:** Real specimens exhibit batch-to-batch property scatter, anisotropy (e.g., composites, timber, rolled alloys), residual stresses, notches or holes (stress concentrations where local peak stress greatly exceeds $F/A$), time-dependent creep, and cyclic fatigue [@goodno2018mechanics].

## 8. Equations and Coherent SI Units

All stress and modulus quantities use the coherent SI derived unit pascal (Pa = N/m²), while strains and Poisson's ratio are dimensionless quantities of unit one [@bipm2026si; @newell2019nist330; @thompson2008nist811]:

| Quantity | Symbol | Equation | Coherent SI Unit | Base SI Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| Normal / Shear stress | $\sigma, \tau$ | $\sigma = F/A,\; \tau = V/A_s$ | Pa (N/m²) | kg·m⁻¹·s⁻² |
| Normal strain | $\varepsilon, \varepsilon_{\text{lat}}$ | $\varepsilon = \Delta L / L_0$ | 1 (dimensionless) | 1 |
| Shear strain | $\gamma$ | $\gamma \approx \delta_s / h$ | rad (dimensionless) | 1 |
| Young's / Shear modulus | $E, G$ | $\sigma = E\varepsilon,\; G = E/[2(1+\nu)]$ | Pa | kg·m⁻¹·s⁻² |
| Poisson's ratio | $\nu$ | $\varepsilon_{\text{lat}} = -\nu\varepsilon_{\text{axial}}$ | 1 (dimensionless) | 1 |

## 9. Idealized Mathematical Models

Classroom mechanics of materials treats bars as uniform prismatic continua under purely centroidal axial loading away from end fixtures (Saint-Venant's principle). Multi-axial stress tensors, bending curvature, torsion, thermal strains, and nonlinear elastoplasticity are intentionally deferred to advanced modules [@mitocw2001].

## 10. Worked Classroom Examples (Hypothetical Values)

### Example A: Hypothetical Uniaxial Tension Bar
Consider a hypothetical classroom prismatic rod with $L_0 = 2.0$ m, $A = 4.0 \times 10^{-4}$ m², hypothetical modulus $E = 200$ GPa ($2.0 \times 10^{11}$ Pa), and Poisson's ratio $\nu = 0.30$ under axial tension $F = 20,000$ N (assumed well below yield):
1. Average normal stress: $\sigma = 20\,000 / (4.0 \times 10^{-4}) = 5.0 \times 10^7$ Pa (50 MPa).
2. Linear-elastic normal strain: $\varepsilon = \sigma / E = (5.0 \times 10^7)/(2.0 \times 10^{11}) = 2.5 \times 10^{-4}$ (dimensionless).
3. Axial elongation: $\Delta L = \varepsilon L_0 = (2.5 \times 10^{-4})(2.0\text{ m}) = 5.0 \times 10^{-4}$ m (0.5 mm).
4. Lateral strain: $\varepsilon_{\text{lat}} = -0.30(2.5 \times 10^{-4}) = -7.5 \times 10^{-5}$ (transverse contraction).

### Example B: Hypothetical Direct Shear and Isotropic Shear Modulus
An idealized shear plane of area $A_s = 2.0 \times 10^{-4}$ m² carries tangential force $V = 6,000$ N: $\tau = 6\,000 / (2.0 \times 10^{-4}) = 3.0 \times 10^7$ Pa (30 MPa). For a hypothetical isotropic solid with $E = 210$ GPa and $\nu = 0.25$, $G = 210 / [2(1.25)] = 84$ GPa.

## 11. Scientific Assumptions

1. Continuum, homogeneous, isotropic material response.
2. Small deformations ($|\varepsilon| \ll 1$, $|\gamma| \ll 1$) permitting engineering stress/strain definitions and $\tan\gamma \approx \gamma$.
3. Linear-elastic isothermal response strictly below the proportional limit.
4. Uniform cross-sectional stress distribution; no buckling in compression, no stress raisers, no self-weight.

## 12. Common Misconceptions

- **Stress is the same as force:** Stress is force per unit area; identical forces produce vastly different stresses on different cross-sectional areas.
- **Hooke's law holds for all loads:** Real materials deviate nonlinearly, yield permanently, or fracture once stress exceeds material limits.
- **Engineering strain equals true strain at large deformations:** When $\Delta L$ is comparable to $L_0$, cross-sectional area shrinks appreciably and true logarithmic strain $\ln(L/L_0)$ diverges from $\Delta L / L_0$.
- **Low average stress guarantees a safe part:** Local geometric notches, cracks, buckling in slender compression members, cyclic fatigue, or material defects can cause catastrophic failure well below nominal yield stress [@goodno2018mechanics].

## 13. Model Limitations and Safety Boundaries

Idealized calculations of $\sigma = F/A$ and $\Delta L = FL_0/(AE)$ provide educational insight into proportionality and units, **not** engineering design certification. Real structural or mechanical qualification requires statistical material testing, multi-axial yield/fracture criteria, stability (buckling) analysis, fatigue/environmental evaluation, and licensed professional codes—none of which are performed here.

## 14. Connections to Related Disciplines

- **Engineering Statics:** Supplies internal section forces $F$ and $V$ via `engineering.fundamentals.statics`.
- **Physics Metrology:** Enforces coherent SI pascals and dimensionless unit-one ratios (`physics.measurement.si-units`) [@bipm2026si].
- **Materials Science & Energy (Future Links):** Connects continuum moduli $(E, G, \nu)$ to interatomic bonding, crystal defects, and thermal expansion.

## 15. Citation Keys Referenced

`[@bipm2026si]`, `[@newell2019nist330]`, `[@thompson2008nist811]`, `[@goodno2018mechanics]`, `[@beer2020materials]`, `[@mitocw2001]`, `[@openstax2016vol1]`.

## 16. Summary

Stress and strain normalize internal forces and deformations within a continuum idealization. While uniaxial Hooke's law ($\sigma = E\varepsilon$), Poisson's ratio ($\varepsilon_{\text{lat}} = -\nu\varepsilon_{\text{axial}}$), and isotropic $G = E/[2(1+\nu)]$ cleanly model small linear-elastic behavior in coherent SI units, they remain bounded empirical approximations fundamentally distinct from real-world structural safety design.
