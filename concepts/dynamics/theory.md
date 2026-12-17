# Dynamics

## 1. Concept Identification

- **Concept ID:** `engineering.fundamentals.dynamics`
- **Version:** `0.1.0`
- **Domain:** Engineering (`beginner`)
- **Validation Level:** `L0` (Draft research package; pending human review and rights clearance)
- **License:** `NOASSERTION`

## 2. Introduction

Engineering dynamics studies the time-evolving motion of physical bodies and the forces or moments responsible for changing that motion [@hibbeler2016dynamics; @beer2018vector]. Unlike statics, where acceleration vanishes, dynamics explicitly couples spatial geometry, time derivatives, inertia, momentum, and mechanical energy across inertial reference frames [@mitocw2003sc].

## 3. Scientific Motivation

Real engineering systems rarely remain motionless: rotors accelerate, masses oscillate, and energy transforms continuously between kinetic and potential forms. Dynamics establishes three complementary analytical formulations—force-acceleration, impulse-momentum, and work-energy—plus discrete numerical time-stepping when closed-form solutions are unavailable [@kleppner2014mechanics; @beer2018vector].

## 4. Learning Objectives

1. Distinguish kinematics (geometric description of motion) from kinetics (causal force-motion relations).
2. Derive and apply 1D/2D constant-acceleration particle kinematics and fixed-axis angular kinematics.
3. Formulate Newton's second law, linear impulse-momentum, work-energy, and conservation of mechanical energy under explicit validity conditions.
4. Explain the domain limits of classical Newtonian mechanics and diagnose explicit Euler discretization error.

## 5. Definitions

- **Kinematics vs. Kinetics:** Kinematics describes position $\mathbf{r}(t)$, displacement $\Delta\mathbf{r}$, velocity $\mathbf{v} = d\mathbf{r}/dt$, and acceleration $\mathbf{a} = d\mathbf{v}/dt$ purely geometrically without reference to forces or mass. Kinetics links those kinematic changes to forces, mass/inertia, momentum, and energy [@hibbeler2016dynamics].
- **Mass and Inertia:** Inertial mass $m > 0$ quantifies a body's quantitative resistance to linear acceleration under an applied force [@kleppner2014mechanics].
- **Linear Momentum and Impulse:** Linear momentum is $\mathbf{p} = m\mathbf{v}$; linear impulse $\mathbf{J} = \int_{t_1}^{t_2} \mathbf{F}(t)\,dt$ measures the cumulative time-integrated effect of a force.
- **Work, Kinetic Energy, and Potential Energy:** Mechanical work $W_{1\to 2} = \int \mathbf{F}\cdot d\mathbf{r}$ transfers energy via force acting through displacement. Translational kinetic energy is $K = \frac{1}{2}mv^2$. For conservative forces (e.g., idealized uniform gravity), work equals the negative change in potential energy $U_g = mgh$ [@openstax2016vol1].
- **Fixed-Axis Angular Motion:** Angular position $\theta$ [rad], angular velocity $\omega = d\theta/dt$ [rad/s], and angular acceleration $\alpha = d\omega/dt$ [rad/s²] describe planar rotation about a fixed axis (CCW positive).

## 6. Mathematical Foundations

In a fixed inertial Cartesian frame, instantaneous velocity and acceleration satisfy $\mathbf{v}(t) = d\mathbf{r}/dt$ and $\mathbf{a}(t) = d\mathbf{v}/dt$. When $\mathbf{a}$ is strictly constant, orthogonal Cartesian components decouple completely:

$$v_x(t) = v_{x0} + a_x t, \qquad x(t) = x_0 + v_{x0} t + \frac{1}{2} a_x t^2$$

and identically along $y$, with time-eliminated scalar identity $v_x^2 = v_{x0}^2 + 2 a_x (x - x_0)$. Analogous fixed-axis equations hold for constant $\alpha$: $\omega(t) = \omega_0 + \alpha t$ and $\theta(t) = \theta_0 + \omega_0 t + \frac{1}{2}\alpha t^2$ [@hibbeler2016dynamics].

## 7. Engineering Principles

- **Newton's Laws of Motion (Inertial Frame):** (1) A particle remains at constant velocity unless acted on by a nonzero net force; (2) $\sum \mathbf{F} = d\mathbf{p}/dt = m\mathbf{a}$ for constant mass $m$; (3) Mutual interaction forces between two particles are equal in magnitude, opposite in direction, and collinear [@kleppner2014mechanics].
- **Impulse-Momentum Principle:** Integrating $\sum\mathbf{F} = d\mathbf{p}/dt$ over $[t_1, t_2]$ gives $\mathbf{J} = \mathbf{p}_2 - \mathbf{p}_1$. **Conservation of linear momentum** ($\mathbf{p}_2 = \mathbf{p}_1$) applies strictly when the net external impulse on an isolated system is zero ($\sum \mathbf{J}_{\text{ext}} = \mathbf{0}$) [@beer2018vector].
- **Work-Energy Principle and Mechanical Energy Conservation:** Integrating $\mathbf{F}\cdot d\mathbf{r} = m\mathbf{a}\cdot\mathbf{v}\,dt$ gives $W_{\text{net}} = \Delta K$. Separating conservative work ($W_c = -\Delta U$) from non-conservative work ($W_{nc}$, such as friction or drag) yields $\Delta(K + U) = W_{nc}$. **Conservation of mechanical energy** ($K_1 + U_1 = K_2 + U_2$) holds *only* when $W_{nc} = 0$ [@openstax2016vol1].
- **Numerical Approximation and Discretization:** Replacing derivatives by finite time steps $\Delta t > 0$ yields the explicit Euler scheme $x_{k+1} = x_k + v_k\Delta t$, $v_{k+1} = v_k + a_k\Delta t$. Even for constant acceleration $a$, Euler underestimates quadratic displacement by an exact $O(\Delta t)$ global error $\frac{1}{2}a T \Delta t$ over total time $T = N\Delta t$.

## 8. Equations and Coherent SI Units

All relations follow BIPM SI and CODATA 2022 conventions, including exact conventional standard gravity $g_n = 9.80665$ m/s² when a standard Earth reference value is adopted [@bipm2026si; @mohr2025codata2022]:

| Quantity | Symbol | Coherent SI Unit | Base SI Equivalent |
| :--- | :--- | :--- | :--- |
| Position / Displacement | $x, \mathbf{r}, \Delta\mathbf{r}$ | m | m |
| Velocity / Speed | $\mathbf{v}, v$ | m/s | m·s⁻¹ |
| Acceleration | $\mathbf{a}, a, g$ | m/s² | m·s⁻² |
| Linear momentum / Impulse | $\mathbf{p}, \mathbf{J}$ | kg·m/s or N·s | kg·m·s⁻¹ |
| Work / Mechanical energy | $W, K, U_g$ | J | kg·m²·s⁻² |
| Angular position / vel. / acc. | $\theta, \omega, \alpha$ | rad, rad/s, rad/s² | 1, s⁻¹, s⁻² |

## 9. Idealized Mathematical Models

Classroom dynamics abstracts complex objects into constant-mass point particles moving under uniform prescribed forces (zero air drag, zero rolling resistance, uniform gravity) or perfectly rigid bodies spinning about a frictionless fixed axis. Idealized force models—such as constant forces or linear restoring springs—illustrate governing laws transparently before introducing nonlinear damping or multi-body coupling [@mitocw2003sc].

## 10. Worked Classroom Examples

### Example A: 1D Constant Acceleration and Velocity-Position Check
An abstract particle starts at $x_0 = 5.0$ m with $v_0 = 2.0$ m/s and constant $a = 3.0$ m/s² for $t = 4.0$ s. Then $\Delta x = 2(4) + 0.5(3)(16) = 32.0$ m, $x(4) = 37.0$ m, and $v(4) = 2 + 3(4) = 14.0$ m/s. Verification: $v^2 - v_0^2 = 196 - 4 = 192 = 2(3)(32)$.

### Example B: Impulse-Momentum and Conservative Energy Exchange
An abstract 2.5 kg particle moving at 4.0 m/s receives a constant force of 10.0 N for 1.5 s: $J = 15.0$ N·s, $p_1 = 10.0$ kg·m/s, $p_2 = 25.0$ kg·m/s, and $v_2 = 10.0$ m/s. Separately, for an abstract 2.0 kg particle in a uniform gravity model ($g = 10.0$ m/s², $W_{nc} = 0$), state 1 ($h = 0$ m, $v = 10$ m/s) has $K = 100$ J, $U_g = 0$ J, $E = 100$ J, matching state 2 ($h = 5.0$ m, $v = 0$ m/s) where $K = 0$ J, $U_g = 100$ J, $E = 100$ J.

### Example C: Explicit Euler Discretization Error
For $x_0 = 0$, $v_0 = 0$, $a = 2.0$ m/s², $\Delta t = 0.5$ s, $N = 4$ ($T = 2.0$ s): step velocities at start of each interval are 0, 1, 2, 3 m/s, giving $x_{\text{Euler}} = 0.5(0 + 1 + 2 + 3) = 3.0$ m, whereas $x_{\text{exact}} = 0.5(2)(2^2) = 4.0$ m. The exact error 1.0 m matches $\frac{1}{2}a T \Delta t = 0.5(2)(2)(0.5) = 1.0$ m.

## 11. Scientific Assumptions

1. Inertial (non-accelerating, non-rotating) reference frame; fictitious Coriolis and centrifugal forces are excluded.
2. Constant mass ($dm/dt = 0$); variable-mass propulsion is excluded.
3. Strictly constant acceleration for kinematic algebraic formulas; isolated/conservative boundaries for conservation laws.
4. Neglected dissipative resistance (aerodynamic drag, dry friction, internal hysteresis) unless explicitly included in $W_{nc}$.

## 12. Common Misconceptions

- **Applying constant-acceleration formulas to variable acceleration:** Equations like $x = x_0 + v_0 t + \frac{1}{2}at^2$ are invalid when $a(t)$ varies with time or position; integration or numerical discretization is required.
- **Confusing velocity direction with acceleration direction:** A particle can move in $+x$ while experiencing negative acceleration (deceleration).
- **Assuming mechanical energy is always conserved:** Whenever friction, drag, or inelastic impact acts ($W_{nc} \neq 0$), mechanical energy dissipates into thermal internal energy (bridging to `engineering.fundamentals.thermodynamics`).
- **Ignoring reference-frame dependence:** Both velocity and kinetic energy depend on the chosen inertial frame, though $\Delta K = W_{\text{net}}$ holds in every inertial frame [@kleppner2014mechanics].

## 13. Limits of Classical Mechanics and Operational Boundaries

Classical Newtonian dynamics breaks down at speeds approaching the speed of light $c$ (requiring special relativity), at atomic/subatomic scales (requiring quantum mechanics), and in strong gravitational fields (requiring general relativity) [@kleppner2014mechanics]. Furthermore, classroom particle equations exclude operational vehicle dynamics, real machinery vibration, ballistics, and safety-critical motion control systems.

## 14. Connections to Related Disciplines

- **Physics:** Extends `physics.mechanics.newtons-second-law` and `physics.mechanics.energy-conservation` with vector integration and numerical discretization.
- **Downstream Engineering:** Directly underpins `engineering.fundamentals.system-modeling` (state equations $\dot{x} = v$, $\dot{v} = F/m$ and discrete state updates) and connects energy dissipation to `engineering.fundamentals.thermodynamics`.

## 15. Citation Keys Referenced

`[@bipm2026si]`, `[@mohr2025codata2022]`, `[@hibbeler2016dynamics]`, `[@beer2018vector]`, `[@kleppner2014mechanics]`, `[@mitocw2003sc]`, `[@openstax2016vol1]`.

## 16. Summary

Engineering dynamics links motion geometry (kinematics) to physical causes (kinetics) through Newton's second law, impulse-momentum, and work-energy formulations in coherent SI units. Rigorous attention to inertial frames, conservation prerequisites, classical-mechanics limits, and numerical discretization error separates disciplined engineering modeling from blind formula substitution.
