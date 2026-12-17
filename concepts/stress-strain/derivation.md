# Mathematical Derivations: Stress and Strain

**Concept ID:** `engineering.fundamentals.stress-strain` | **Version:** `0.1.0`

## Derivation 1: Uniaxial Linear-Elastic Axial Elongation Formula

### Starting Principles and Variables
We combine three distinct foundations for an idealized prismatic rod of constant cross-sectional area $A > 0$ [m²] and undeformed length $L_0 > 0$ [m] [@goodno2018mechanics; @beer2020materials]:
1. **Static Equilibrium & Average Normal Stress Definition:** $\sigma = F / A$ [Pa], where $F$ [N] is the centroidal axial force (+ tension, − compression).
2. **Kinematic Strain Definition (Uniform Deformation):** $\varepsilon = \Delta L / L_0$ [1].
3. **Empirical Constitutive Law (Uniaxial Hooke's Law):** $\sigma = E \varepsilon$, where $E > 0$ [Pa] is Young's modulus. *(Explicitly an empirical linear approximation, not a universal derivation.)*

### Assumptions and Conventions
Continuum, homogeneous, isotropic solid; uniform uniaxial stress field (Saint-Venant region away from fixtures); small deformation ($|\varepsilon| \ll 1$); isothermal, quasi-static loading strictly below proportional limit; no compressive buckling.

### Derivation Steps
1. Express axial strain from the empirical constitutive relation:
   $$\varepsilon = \frac{\sigma}{E}$$
2. Substitute average normal stress $\sigma = F / A$:
   $$\varepsilon = \frac{F}{A E}$$
3. Substitute kinematic engineering strain $\varepsilon = \Delta L / L_0$ and solve for $\Delta L$:
   $$\frac{\Delta L}{L_0} = \frac{F}{A E} \implies \Delta L = \frac{F L_0}{A E}$$

### Dimensional Check
$$\left[\frac{F L_0}{A E}\right] = \frac{\text{N}\cdot\text{m}}{\text{m}^2 \cdot (\text{N}/\text{m}^2)} = \frac{\text{N}\cdot\text{m}}{\text{N}} = \text{m}$$
Exact SI dimensional homogeneity confirmed [@bipm2026si; @newell2019nist330].

### Interpretation, Special Cases, and Limitations
- *Special case ($F = 0$):* $\Delta L = 0$ m.
- *Axial stiffness interpretation:* Rewriting $F = (AE/L_0)\Delta L$ defines an equivalent linear spring stiffness $k_{\text{axial}} = AE/L_0$ [N/m].
- *Limitations:* Fails if $A(x)$ or $F(x)$ varies along length (requires integration $\int_0^{L_0} \frac{F(x)}{A(x)E}\,dx$), if stress exceeds the proportional limit (plasticity), if $|\varepsilon|$ is finite (cross-sectional area changes), or if slender compression triggers elastic buckling.

---

## Derivation 2: Small-Angle Shear Strain Approximation and Isotropic $E$–$G$–$\nu$ Relation

### Starting Principles and Variables
1. Consider a rectangular continuum element of height $h > 0$ [m] whose top edge shifts tangentially by $\delta_s$ [m] relative to its fixed bottom edge [@beer2020materials]. The exact angular distortion $\gamma$ [rad] satisfies $\tan\gamma = \delta_s / h$.
2. For an isotropic linear-elastic solid in pure shear ($\sigma_x = \sigma_y = 0, \tau_{xy} = \tau$), rotating the element by 45° yields principal normal stresses $\sigma_1 = +\tau$ and $\sigma_2 = -\tau$ with zero shear on the principal planes [@goodno2018mechanics].

### Derivation Steps
1. **Small-Angle Shear Strain:** Expanding $\tan\gamma = \gamma + \frac{1}{3}\gamma^3 + \dots$ for $|\gamma| \ll 1$ gives the linearized engineering approximation $\gamma \approx \delta_s / h$.
2. **Isotropic Shear Modulus Identity:** Under plane stress with principal stresses $\sigma_1 = +\tau$, $\sigma_2 = -\tau$, generalized Hooke's law incorporating Poisson contraction gives principal strain:
   $$\varepsilon_1 = \frac{\sigma_1}{E} - \nu\frac{\sigma_2}{E} = \frac{\tau}{E} - \nu\frac{(-\tau)}{E} = \frac{\tau(1 + \nu)}{E}$$
3. Pure-shear small-strain geometry links principal diagonal stretch to engineering shear strain by $\gamma = 2\varepsilon_1$ [@goodno2018mechanics]:
   $$\gamma = \frac{2\tau(1 + \nu)}{E}$$
4. Comparing with Hooke's law in shear ($\tau = G\gamma$, empirical isotropic constitutive relation) gives:
   $$G = \frac{\tau}{\gamma} = \frac{E}{2(1 + \nu)}$$

### Dimensional Check
Since $\nu$ is dimensionless [1], $[G] = [E]/[1] = \text{Pa}$.

### Special Cases and Scientific Limitations
- Thermodynamic stability of an isotropic linear-elastic solid requires $E > 0$, $G > 0 \implies \nu > -1$, and bulk modulus $K = E/[3(1-2\nu)] > 0 \implies \nu < 0.5$.
- Incompressible limit ($\nu \to 0.5^-$): $G \to E/3$ while $K \to \infty$.
- *Limitation:* Invalid for anisotropic solids (e.g., fiber composites, wood, single crystals), where $G$ is independent of $E$ and $\nu$.

## References
`[@bipm2026si]`, `[@newell2019nist330]`, `[@goodno2018mechanics]`, `[@beer2020materials]`.
