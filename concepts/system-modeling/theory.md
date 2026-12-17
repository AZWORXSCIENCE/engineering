# System Modeling

## 1. Concept Identification

- **Concept ID:** `engineering.fundamentals.system-modeling`
- **Version:** `0.1.0`
- **Domain:** Engineering (`intermediate`)
- **Validation Level:** `L0` (Draft research package; pending human review and rights clearance)
- **License:** `NOASSERTION`

## 2. Introduction

System modeling is the disciplined process of constructing abstract mathematical representations that map inputs and internal stored states to observable outputs across a defined system boundary [@astrom2021feedback]. Rather than duplicating physical reality in every microscopic detail, an engineering model intentionally retains only the variables, conservation relations, and coupling mechanisms necessary to answer a specific scientific question.

## 3. Scientific Motivation

Across mechanical (`engineering.fundamentals.dynamics`), thermal (`engineering.fundamentals.thermodynamics`), and electrical domains, remarkably diverse physical devices obey identical mathematical structures—such as first-order linear ordinary differential equations (ODEs) or discrete-time state-transition recurrences [@mitocw1803; @mitocw2003sc]. Mastering system abstraction, parameter sensitivity, and the boundary between verification and validation prepares learners for analysis and optimization (`engineering.fundamentals.optimization`).

## 4. Learning Objectives

1. Define systems, boundaries, inputs, outputs, state variables, parameters, initial conditions, and boundary conditions.
2. Classify static vs. dynamic, linear vs. nonlinear, deterministic vs. stochastic, and continuous-time vs. discrete-time models.
3. Formulate and solve elementary algebraic models, first-order continuous linear ODEs, and scalar discrete-time state-space difference equations.
4. Assess dimensional consistency, local parameter sensitivity, explicit-Euler numerical stability, and the distinction between verification, empirical validation, and predictive uncertainty.

## 5. Definitions

- **System and Boundary:** An interconnected set of interacting components separated from its external environment by an explicit conceptual boundary across which inputs enter and outputs leave [@astrom2021feedback].
- **Inputs ($u$) and Outputs ($y$):** Exogenous forcing signals crossing into the boundary ($u$) and measurable responses observed at or across the boundary ($y$).
- **State Variables ($x$):** Minimal internal memory variables whose values at time $t_0$ (or step $k_0$), together with future inputs, uniquely determine future system evolution [@astrom2021feedback].
- **Parameters ($k, \tau, a, b$):** Model constants characterizing system properties (e.g., gain, time constant, damping) held fixed during a single simulation run.
- **Initial Conditions vs. Boundary Conditions:** *Initial conditions* specify system state at the starting time $t = 0$ (e.g., $x(0) = x_0$) for temporal evolution problems; *boundary conditions* specify values or derivatives on spatial boundaries (e.g., fixed temperature at the ends of a rod) for spatially distributed models [@mitocw1803].

## 6. Mathematical Foundations and Model Taxonomy

Engineering models are organized along four orthogonal classification axes [@astrom2021feedback]:
1. **Static (memoryless) vs. Dynamic (with memory):** Static models link output directly to instantaneous input via algebraic equations ($y = ku + b$, strictly linear iff $b = 0$). Dynamic models incorporate storage/memory through differential or difference equations.
2. **Linear vs. Nonlinear:** Linear models obey *superposition*—additivity $T(u_1 + u_2) = T(u_1) + T(u_2)$ and homogeneity $T(\alpha u) = \alpha T(u)$. Real systems are generally nonlinear and approximated linearly only near an operating equilibrium.
3. **Deterministic vs. Stochastic:** Deterministic models map identical inputs and initial states to identical outputs; stochastic models explicitly represent random disturbances or uncertain parameters via probability distributions.
4. **Continuous-Time vs. Discrete-Time:** Continuous-time scalar first-order LTI dynamics take the ODE form $\tau \frac{dx}{dt} + x = ku$ ($\tau > 0$ s), whose exact solution for constant $u$ is $x(t) = ku + (x_0 - ku)e^{-t/\tau}$ [@mitocw1803]. Discrete-time scalar LTI state-space models advance via difference equations:

$$x_{k+1} = a x_k + b u_k, \qquad y_k = c x_k + d u_k$$

*(Local Background on Elementary ODEs and Exponentials: Because $\frac{d}{dt}(e^{-t/\tau}) = -\frac{1}{\tau}e^{-t/\tau}$, substituting $x(t) = ku + (x_0 - ku)e^{-t/\tau}$ into $\tau\frac{dx}{dt} + x$ yields $-(x_0 - ku)e^{-t/\tau} + ku + (x_0 - ku)e^{-t/\tau} = ku$, verifying the solution directly using elementary differentiation.)*

## 7. Engineering Principles

- **Dimensional Consistency:** Every additive term in a model equation must share identical physical dimensions, and transcendental arguments such as $-t/\tau$ must be strictly dimensionless ($[t]/[\tau] = \text{s}/\text{s} = 1$) [@bipm2026si; @thompson2008nist811].
- **Parameter Sensitivity:** Local sensitivity quantifies how strongly output $y$ responds to a small parameter perturbation $\Delta p$: absolute sensitivity $\Delta y / \Delta p$ and dimensionless normalized sensitivity $S_p^y = (\Delta y / y_0) / (\Delta p / p_0)$. High sensitivity signals that small parameter uncertainties produce large prediction errors.
- **Verification vs. Validation (Critical Epistemic Distinction):** Following Oberkampf and Roy [@oberkampf2010vv]:
  - **Verification ("solving the equations right"):** Assessing whether computational algorithms and code accurately solve the stated mathematical model (checked via exact analytical solutions, convergence tests, and residual norms such as MAE and RMSE).
  - **Validation ("solving the right equations"):** Assessing the degree to which the mathematical model accurately represents physical reality by comparing predictions against independent experimental measurements with quantified uncertainty.
  A code can achieve zero verification error against an analytical formula yet remain empirically invalid if key physical effects were omitted from the model.

## 8. Equations and Consistent Units

| Model Form | Equation | Unit Consistency Rule |
| :--- | :--- | :--- |
| Static affine / linear | $y = ku + b$ | $[k] = [Y]/[U],\; [b] = [Y]$ |
| Discrete-time LTI state-space | $x_{k+1} = ax_k + bu_k,\; y_k = cx_k + du_k$ | $[a] = 1,\; [b] = [X]/[U],\; [c] = [Y]/[X],\; [d] = [Y]/[U]$ |
| Continuous-time 1st-order ODE | $\tau (dx/dt) + x = ku$ | $[\tau] = \text{s},\; [t/\tau] = 1,\; [k] = [X]/[U]$ |
| Forward Euler discretization | $x_{n+1} = (1 - \Delta t/\tau)x_n + (\Delta t/\tau)(ku)$ | $[\Delta t / \tau] = 1$; stable iff $0 < \Delta t < 2\tau$ |
| Normalized sensitivity | $S_p^y = (\Delta y / y_0) / (\Delta p / p_0)$ | $[S_p^y] = 1$ (dimensionless) |

## 9. Idealized Mathematical Models

Lumped-parameter models collapse spatially distributed phenomena into a finite number of scalar state variables (ignoring spatial PDE gradients). While extraordinarily useful for conceptual insight, lumped linear models neglect unmodeled high-frequency dynamics, time delays, actuator saturation, and stochastic disturbances [@astrom2021feedback].

## 10. Worked Classroom Examples

### Example A: Discrete-Time State-Transition Sequence
Given $x_0 = 0$, constant input $u_k = 1.0$ for $k = 0, 1, 2$, parameters $a = 0.5$, $b = 0.5$, $c = 2.0$, $d = 0.0$:
- $k = 0$: $y_0 = 2(0) = 0$; $x_1 = 0.5(0) + 0.5(1) = 0.5$.
- $k = 1$: $y_1 = 2(0.5) = 1.0$; $x_2 = 0.5(0.5) + 0.5(1) = 0.75$.
- $k = 2$: $y_2 = 2(0.75) = 1.5$; $x_3 = 0.5(0.75) + 0.5(1) = 0.875$.
Notice the equilibrium fixed point $x^* = bu/(1 - a) = 0.5/0.5 = 1.0$.

### Example B: Continuous-Time Exact Response vs. Forward Euler Discretization
For $\tau = 2.0$ s, $k = 10.0$, $u = 1.0$, $x_0 = 0$: at $t = \tau = 2.0$ s, exact response is $x(2) = 10(1 - e^{-1}) \approx 6.3212$. With coarse Euler step $\Delta t = 1.0$ s ($\alpha = \Delta t/\tau = 0.5$, 2 steps): $x_1 = 5.0$, $x_2 = 7.5$ (discretization error +1.1788). Worse, if $\Delta t = 2.5\tau$ ($\alpha = 2.5 > 2$) with $u = 0, x_0 = 1$, Euler yields $x_1 = -1.5$, $x_2 = +2.25$—oscillatory numerical blow-up despite a decaying continuous ODE.

## 11. Scientific Assumptions

1. Finite-dimensional lumped-parameter scalar representation.
2. Time-invariant constant parameters and exact known initial state $x_0$.
3. Deterministic forcing with zero process or sensor noise.
4. Small-perturbation local linearization for sensitivity and linear models.

## 12. Common Misconceptions

- **Equating mathematical correctness with real-world reliability:** Passing unit tests verifies code accuracy, not empirical physical validity [@oberkampf2010vv].
- **Treating $y = ku + b$ ($b \neq 0$) as strictly linear:** A nonzero intercept makes the map *affine*; superposition fails because $f(0) = b \neq 0$.
- **Assuming numerical solvers always preserve continuous stability:** Explicit Euler becomes unstable whenever $\Delta t \ge 2\tau$, even for stable continuous dynamics.
- **Confusing initial conditions with parameters:** Initial conditions define where a trajectory starts ($x_0$); parameters define the governing law ($\tau, k$).

## 13. Model Limitations, Uncertainty, and Operational Boundaries

Every mathematical model contains *epistemic* uncertainty (unmodeled physics, structural simplification, unknown parameters) and *aleatory* uncertainty (irreducible randomness) [@oberkampf2010vv]. Predictions outside the calibrated operating domain are extrapolations with unknown error. Classroom scalar models **must not** be used as operational digital twins for critical infrastructure, autonomous machinery controllers, or safety-critical industrial systems.

## 14. Connections to Related Disciplines

- **Dynamics & Mathematics:** Generalizes `engineering.fundamentals.dynamics` and `math.functions.linear-functions` into abstract state-space and difference/ODE frameworks.
- **Downstream Engineering:** Directly supplies the mathematical system models whose decision variables and constraints are optimized in `engineering.fundamentals.optimization`.

## 15. Citation Keys Referenced

`[@bipm2026si]`, `[@thompson2008nist811]`, `[@astrom2021feedback]`, `[@oberkampf2010vv]`, `[@mitocw1803]`, `[@mitocw2003sc]`.

## 16. Summary

System modeling translates physical and conceptual phenomena into explicit input–state–output equations obeying dimensional consistency. Combining state-space algebra, elementary ODE/difference representations, parameter sensitivity, and a strict separation between mathematical verification and empirical validation equips learners to analyze abstract engineering systems responsibly.
