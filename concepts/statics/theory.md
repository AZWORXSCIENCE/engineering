# Statics

## 1. Concept Identification

- **Concept ID:** `engineering.fundamentals.statics`
- **Version:** `0.1.0`
- **Domain:** Engineering (`beginner`)
- **Validation Level:** `L0` (Draft research package; pending human review and rights clearance)
- **License:** `NOASSERTION`

## 2. Introduction

Engineering statics is the branch of classical mechanics that analyzes force systems acting on bodies at rest or moving with constant velocity in an inertial reference frame [@hibbeler2016statics; @beer2018vector]. Because acceleration is identically zero under both conditions, Newton's second law reduces to algebraic balance equations constraining external forces and their rotational tendencies (moments). Statics provides the mathematical language for isolating abstract systems, decomposing vector interactions, and determining unknown constraint reactions under idealized geometric conditions [@mitocw2001].

## 3. Scientific Motivation

Before an engineer or physicist can analyze internal material deformation, vibration, or energy conversion, the external force and moment boundary interactions acting on a body must be formulated systematically. Statics establishes this baseline by uniting Newtonian mechanics (`physics.mechanics.newtons-second-law`) with Euclidean vector algebra (`math.geometry.vectors-2d`) [@openstax2016vol1]. Its rigor rests on explicit system isolation (free-body diagrams) and consistent coordinate and sign conventions.

## 4. Learning Objectives

Upon completing this concept, learners should be able to:

1. Distinguish scalar quantities from vector force quantities and define particle versus idealized rigid-body models.
2. Decompose coplanar forces into orthogonal Cartesian components and compute vector resultants in SI units.
3. Formulate conceptual free-body diagrams and establish 2D translational and rotational equilibrium equations.
4. Calculate moments about arbitrary reference points and evaluate the validity boundary of the principle of transmissibility.
5. Determine discrete 2D centers of mass and test conceptual Coulomb dry-friction static equilibrium thresholds.
6. Explain why mathematical static equilibrium is necessary but never sufficient for real-world structural safety.

## 5. Definitions

- **Scalar and Vector Quantities:** A scalar is specified completely by a real magnitude and unit (e.g., mass $m$ in kg), whereas a force vector $\mathbf{F}$ requires magnitude, direction, and (for rigid bodies) a line of action or point of application [@hibbeler2016statics].
- **Particle Model:** An idealization representing a body of mass $m$ whose geometric dimensions are neglected so all forces act concurrently at a single point [@beer2018vector].
- **Idealized Rigid Body:** A collection of mass points whose mutual distances remain strictly constant under any applied force system, exhibiting zero elastic or plastic deformation [@hibbeler2016statics].
- **Free-Body Diagram (FBD):** A conceptual schematic that isolates a chosen body or subsystem from its surroundings and depicts every external applied force, body force, and support reaction acting on that isolated boundary [@mitocw2001].
- **Resultant Force:** A single vector $\mathbf{R} = \sum \mathbf{F}_i$ having the same net translational effect as a collection of applied forces.
- **Moment of a Force:** The rotational tendency of a force $\mathbf{F}$ about a reference point $O$, defined in 3D by the vector cross product $\mathbf{M}_O = \mathbf{r}_{O\to P} \times \mathbf{F}$, where $\mathbf{r}_{O\to P}$ runs from $O$ to any point $P$ on the force's line of action [@beer2018vector].
- **Center of Mass:** The mass-weighted average position of a system of particles, representing the point where a uniform gravitational field's resultant weight effectively acts [@openstax2016vol1].

## 6. Mathematical Foundations

In a right-handed 2D Cartesian frame with unit vectors $\hat{\mathbf{i}}$ (+x right), $\hat{\mathbf{j}}$ (+y upward), and $\hat{\mathbf{k}} = \hat{\mathbf{i}} \times \hat{\mathbf{j}}$ (+z out of the plane), any coplanar force of magnitude $F \ge 0$ at counterclockwise angle $\theta$ from $+x$ decomposes as:

$$F_x = F \cos\theta, \qquad F_y = F \sin\theta$$

For $n$ forces $\mathbf{F}_i = (F_{i,x}, F_{i,y})$, vector addition yields the resultant $\mathbf{R} = (R_x, R_y) = \left(\sum_{i=1}^n F_{i,x}, \sum_{i=1}^n F_{i,y}\right)$ with magnitude $\|\mathbf{R}\| = \sqrt{R_x^2 + R_y^2}$ and direction $\theta_R = \operatorname{atan2}(R_y, R_x)$ when $\|\mathbf{R}\| > 0$.

For a force $\mathbf{F} = (F_x, F_y)$ applied at $P = (x, y)$, its position vector relative to reference point $O = (x_O, y_O)$ is $\mathbf{r} = (x - x_O, y - y_O)$. The out-of-plane scalar moment component $M_{O,z}$ is the 2D cross-product determinant:

$$M_{O,z} = (x - x_O) F_y - (y - y_O) F_x$$

By convention, $M_{O,z} > 0$ denotes counterclockwise (CCW) tendency and $M_{O,z} < 0$ denotes clockwise (CW) tendency.

## 7. Engineering Principles

- **Relation Between Net Force, Net Moment, Acceleration, and Equilibrium:** From Newton's second law for a particle ($\sum \mathbf{F} = m \mathbf{a}$) and Euler's rotational law for planar rigid-body motion about its mass center ($\sum M_{G,z} = I_G \alpha$), zero linear acceleration ($\mathbf{a} = \mathbf{0}$) requires $\sum \mathbf{F} = \mathbf{0}$ (translational equilibrium), and zero angular acceleration ($\alpha = 0$) requires $\sum M_{O,z} = 0$ (rotational equilibrium) [@hibbeler2016statics; @openstax2016vol1]. Notice that $\sum \mathbf{F} = \mathbf{0}$ alone does not guarantee equilibrium of a rigid body: two equal, opposite, non-collinear forces form a pure couple with zero net force yet nonzero net moment.
- **Reference-Point Invariance in Equilibrium:** If $\sum \mathbf{F} = \mathbf{0}$ and $\sum M_{O,z} = 0$ about one reference point $O$, then the net moment vanishes about *every* point $Q$ in the plane because $\sum M_{Q,z} = \sum M_{O,z} + (\mathbf{r}_{Q\to O} \times \sum \mathbf{F})_z = 0$ [@beer2018vector].
- **Principle of Transmissibility:** For an idealized rigid body, sliding an external force vector along its own line of action leaves both $\sum \mathbf{F}$ and $\sum \mathbf{M}_O$ unchanged because $\Delta \mathbf{r} \parallel \mathbf{F}$ implies $\Delta \mathbf{r} \times \mathbf{F} = \mathbf{0}$. This is an exact mathematical consequence of the rigid-body idealization for external equilibrium, but it is **invalid** for computing internal stresses or local deformations in real solids [@hibbeler2016statics].
- **Conceptual Dry Friction Model (Coulomb Law):** When two dry surfaces contact with normal force $N \ge 0$, static friction adjusts to oppose impending tangential motion up to an empirical threshold $|f_s| \le f_{s,\max} = \mu_s N$, where $\mu_s \ge 0$ is a dimensionless empirical coefficient [@beer2018vector]. Unlike Newton's laws, Coulomb friction is a simplified empirical constitutive approximation, not a universal law of nature.

## 8. Equations and Coherent SI Units

All quantities follow the International System of Units (SI) [@bipm2026si; @newell2019nist330; @thompson2008nist811]:

| Quantity | Symbol | Equation / Relation | Coherent SI Unit | Base SI Representation |
| :--- | :--- | :--- | :--- | :--- |
| Force | $\mathbf{F}, F_x, F_y$ | $F_x = F\cos\theta,\; F_y = F\sin\theta$ | N | kg·m·s⁻² |
| Length / Coordinate | $x, y, L$ | $r_x = x - x_O$ | m | m |
| Moment of force | $M_{O,z}$ | $M_{O,z} = r_x F_y - r_y F_x$ | N·m | kg·m²·s⁻² |
| Plane angle | $\theta$ | $\theta = \operatorname{atan2}(F_y, F_x)$ | rad (or deg converted) | m·m⁻¹ = 1 |
| Mass | $m_i$ | $x_{\text{cm}} = \sum m_i x_i / \sum m_i$ | kg | kg |
| Static friction coeff. | $\mu_s$ | $|f_s| \le \mu_s N$ | 1 (dimensionless) | 1 |

*Unit nuance:* Although moment (N·m) and energy (J = N·m) share identical base SI dimensions, moments are expressed in N·m rather than joules to distinguish rotational torque from scalar mechanical work [@hibbeler2016statics; @thompson2008nist811].

## 9. Idealized Mathematical Models

Classroom statics relies on abstract boundary models: frictionless pins (supplying two orthogonal reaction components $R_x, R_y$, zero moment), rollers (one reaction normal to the support plane), and weightless rigid segments. When the number of independent scalar equilibrium equations (3 in 2D: $\sum F_x = 0$, $\sum F_y = 0$, $\sum M_{O,z} = 0$) equals the number of unknown external reactions and supports are properly constrained, the abstract problem is **statically determinate**. Adding redundant supports creates static indeterminacy, which cannot be solved by rigid-body statics alone and requires deformable-body compatibility relations (`engineering.fundamentals.stress-strain`) [@mitocw2001].

## 10. Worked Classroom Examples

### Example A: Force Decomposition and Resultant
An abstract point experiences $\mathbf{F}_1 = (30, 0)$ N and $\mathbf{F}_2 = (0, 40)$ N. The resultant is $\mathbf{R} = (30, 40)$ N, with magnitude $\|\mathbf{R}\| = \sqrt{30^2 + 40^2} = 50$ N and direction $\theta_R = \operatorname{atan2}(40, 30) \approx 53.13^\circ$ CCW from $+x$.

### Example B: Idealized Two-Point Rigid Line Reactions
A weightless, rigid 1D line segment of length $L = 4.0$ m rests on abstract vertical supports at $A$ ($x = 0$) and $B$ ($x = 4.0$ m), with a single downward abstract force $P = 120$ N at $x = 1.0$ m.
1. Rotational equilibrium about $A$ (CCW positive): $\sum M_{A,z} = -(120\text{ N})(1.0\text{ m}) + R_B(4.0\text{ m}) = 0 \implies R_B = 30.0\text{ N}$.
2. Translational equilibrium in $y$: $\sum F_y = R_A + R_B - 120\text{ N} = 0 \implies R_A = 90.0\text{ N}$.
3. Reference-point check about $Q = (10.0, -5.0)$ m: $(-10)(90) + (-9)(-120) + (-6)(30) = -900 + 1080 - 180 = 0$ N·m.

### Example C: Discrete 2D Center of Mass and Friction Check
Two abstract point masses $m_1 = 2.0$ kg at $(0, 0)$ m and $m_2 = 3.0$ kg at $(5.0, 10.0)$ m have center of mass $x_{\text{cm}} = (0 + 15)/5 = 3.0$ m and $y_{\text{cm}} = (0 + 30)/5 = 6.0$ m. Separately, for an abstract block with normal force $N = 50$ N and empirical $\mu_s = 0.4$, $f_{s,\max} = 20$ N. A tangential push of +20 N sits exactly at the impending-slip threshold with required static friction −20 N.

## 11. Scientific Assumptions

1. **Inertial frame:** Reference axes neither translate with acceleration nor rotate.
2. **Rigid-body idealization:** Geometry does not change under load; equilibrium equations are evaluated on the undeformed configuration.
3. **Coplanar loading:** All forces lie in the $xy$ plane and moments act purely about the $z$ axis.
4. **Point loads:** Distributed surface tractions are abstracted into concentrated resultant vectors.

## 12. Common Misconceptions

- **Equilibrium means zero motion:** Static equilibrium means zero *acceleration*; a body translating at constant velocity also satisfies $\sum \mathbf{F} = \mathbf{0}$ [@openstax2016vol1].
- **Zero net force implies full equilibrium:** For extended rigid bodies, a force couple produces $\sum \mathbf{F} = \mathbf{0}$ while causing angular acceleration ($\sum M_z \neq 0$).
- **Static friction always equals $\mu_s N$:** In equilibrium below slip, $|f_s|$ equals only the tangential force required to prevent motion, which may be strictly less than $\mu_s N$ [@hibbeler2016statics].
- **Mathematical equilibrium guarantees structural safety:** Computing exact reaction forces proves only rigid-body balance, not that a real material can sustain internal stresses without yielding, fracturing, buckling, or deflecting excessively.

## 13. Model Limitations and Safety Boundaries

Idealized classroom statics omits material elasticity, plastic yielding, stress concentrations, fatigue, creep, thermal expansion, geometric buckling, dynamic impact, and foundation settlement. Consequently, classroom equilibrium equations **cannot** establish structural adequacy, component sizing, load-bearing capacity, or safety margins for real-world construction or machinery. Exact mathematical relationships (vector addition, cross-product moment algebra) must be distinguished clearly from empirical approximations (Coulomb friction coefficients) and simplified geometric models (point supports, rigid links).

## 14. Connections to Related Disciplines

- **Mathematics:** Builds directly on `math.geometry.vectors-2d` (vector components, norms, trigonometry) and linear systems of algebraic equations.
- **Physics:** Specializes `physics.mechanics.newtons-second-law` to $\mathbf{a} = \mathbf{0}$ and utilizes coherent SI metrology [@bipm2026si].
- **Downstream Engineering:** Directly serves as a prerequisite for `engineering.fundamentals.stress-strain`, where external equilibrium reactions determine internal section forces that generate continuum stress and strain.

## 15. Citation Keys Referenced

`[@bipm2026si]`, `[@newell2019nist330]`, `[@thompson2008nist811]`, `[@hibbeler2016statics]`, `[@beer2018vector]`, `[@mitocw2001]`, `[@openstax2016vol1]`.

## 16. Summary

Engineering statics formalizes the conditions $\sum \mathbf{F} = \mathbf{0}$ and $\sum M_{O,z} = 0$ for idealized particles and rigid bodies in coherent SI units. By pairing disciplined free-body isolation with explicit sign conventions, vector decomposition, moment algebra, center-of-mass weighting, and conceptual friction limits, statics forms the mathematical gateway to deformable-body mechanics—while remaining strictly distinct from real-world structural safety certification.
