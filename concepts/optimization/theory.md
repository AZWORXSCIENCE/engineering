# Engineering Optimization

## 1. Concept Identification

- **Concept ID:** `engineering.fundamentals.optimization`
- **Version:** `0.1.0`
- **Domain:** Engineering (`intermediate`)
- **Validation Level:** `L0` (Draft research package; pending human review and rights clearance)
- **License:** `NOASSERTION`

## 2. Introduction

Mathematical optimization is the formal study of selecting decision variables from an allowable feasible set to minimize (or maximize) a quantitative objective function subject to explicit constraints [@boyd2004convex; @martins2022optimization]. Within engineering science, optimization turns a verified system model (`engineering.fundamentals.system-modeling`) into a structured decision problem—while demanding critical scrutiny of convexity, convergence, multi-objective trade-offs, and practical feasibility.

## 3. Scientific Motivation

Trial-and-error parameter adjustment quickly fails as objectives compete and constraints tighten. Optimization provides principled optimality criteria (first- and second-derivative tests), deterministic numerical search methods, and Pareto trade-off reasoning to understand *why* a candidate solution is optimal within an assumed model and how sensitive that optimum is to modeling assumptions [@nocedal2006numerical; @mitocw15053].

## 4. Learning Objectives

1. Identify decision variables, objective functions, inequality/equality constraints, and feasible regions.
2. Apply first- and second-derivative optimality criteria and distinguish local extrema, global extrema, and saddle/stationary points.
3. Contrast convex versus nonconvex functions and interior stationary optima versus active boundary solutions.
4. Compare analytical closed-form solutions, bounded deterministic grid search, and 1D gradient descent, including convergence limits, multi-objective Pareto optimality, and mathematical versus practical feasibility.

## 5. Definitions

- **Decision Variable ($x$):** Controllable quantity chosen by the analyst.
- **Objective Function ($f(x)$):** Scalar performance metric to be minimized (maximization of $h(x)$ is equivalent to minimizing $-h(x)$) [@boyd2004convex].
- **Constraints and Feasible Region ($\mathcal{F}$):** Mathematical restrictions ($g_i(x) \le 0$, $h_j(x) = 0$, or interval bounds $L \le x \le U$) defining the allowable set $\mathcal{F}$. Any $x \in \mathcal{F}$ is *feasible*; any $x \notin \mathcal{F}$ is *infeasible* [@mitocw15053].
- **Local vs. Global Minimum:** $x^* \in \mathcal{F}$ is a *global minimum* if $f(x^*) \le f(x)$ for all $x \in \mathcal{F}$, and a *local minimum* if $f(x^*) \le f(x)$ only within some open neighborhood around $x^*$ [@nocedal2006numerical].
- **Stationary Point:** An interior point where $f'(x^*) = 0$.
- **Convex Function:** A function on a convex domain satisfying $f(\lambda x_1 + (1 - \lambda)x_2) \le \lambda f(x_1) + (1 - \lambda)f(x_2)$ for all $\lambda \in [0, 1]$; for twice-differentiable 1D functions, convexity is equivalent to $f''(x) \ge 0$ everywhere [@boyd2004convex].

## 6. Mathematical Foundations

For a twice continuously differentiable scalar objective $f: \mathbb{R} \to \mathbb{R}$:
- **First-order necessary condition (interior):** If $x^*$ is an unconstrained or interior local extremum, then $f'(x^*) = 0$.
- **Second-order sufficient condition (interior):** If $f'(x^*) = 0$ and $f''(x^*) > 0$, then $x^*$ is a strict local minimum; if $f''(x^*) < 0$, a strict local maximum; if $f''(x^*) = 0$, the test is inconclusive (e.g., inflection point $x^3$ at $x = 0$).
- **Fundamental Property of Convexity:** Every local minimum of a convex optimization problem (convex objective on a convex feasible set) is automatically a **global minimum** [@boyd2004convex].
- **Compact Interval Constrained Minimization:** On a closed bounded interval $[L, U]$, continuous $f$ always attains a global minimum (Weierstrass extreme value theorem), which occurs either at an interior stationary point $x^* \in (L, U)$ or at a **boundary solution** $x = L$ or $x = U$ (where $f'(x)$ need not vanish).

## 7. Engineering Principles

- **Analytical vs. Numerical Optimization:** Elementary convex quadratics admit exact closed-form minima ($x^* = -b/(2a)$ clamped or checked against boundaries). General nonlinear or high-dimensional models require iterative numerical algorithms [@nocedal2006numerical].
- **Deterministic Grid Search vs. Gradient Descent:** Uniform grid search evaluates $f$ on a bounded mesh; it avoids local-minimum traps on 1D nonconvex problems up to mesh spacing $\Delta x$, but scales exponentially poorly in high dimensions. Fixed-step gradient descent $x_{k+1} = x_k - \alpha f'(x_k)$ leverages slope information to converge rapidly on smooth functions, but (a) diverges if $\alpha$ is too large (for quadratic $ax^2 + bx + c$ with $a > 0$, convergence requires $0 < \alpha < 1/a$), and (b) gets trapped in whichever local minimum basin contains initial guess $x_0$ on nonconvex problems [@boyd2004convex; @martins2022optimization].
- **Multiple Objectives and Pareto Trade-offs:** Engineering tasks routinely balance conflicting objectives $(f_1(x), f_2(x))$ (e.g., minimizing abstract cost and abstract error simultaneously). A feasible candidate is **Pareto optimal (non-dominated)** if no other feasible point improves one objective without worsening another [@martins2022optimization]. Weighted-sum scalarization $J = w_1 f_1 + (1 - w_1)f_2$ explores convex portions of the Pareto front as $w_1 \in [0, 1]$ varies, provided objectives are comparably scaled.
- **Sensitivity to Assumptions:** Changing constraint bounds, weights, or model parameters can abruptly shift an optimum from interior to boundary or from one local basin to another.

## 8. Equations and Dimensional Discipline

Every term combined inside a scalarized or constrained objective must be dimensionally consistent or explicitly normalized to dimensionless form [@bipm2026si]. In gradient descent $x_{k+1} = x_k - \alpha f'(x_k)$, the step size carries effective dimensions $[\alpha] = [x]^2/[F]$ unless $x$ and $f$ are nondimensionalized prior to optimization.

## 9. Idealized Mathematical Models

Classroom optimization studies smooth 1D quadratics, nonconvex quartic polynomials, and small discrete bi-objective candidate sets so learners can cross-check numerical iterates directly against exact calculus.

## 10. Worked Classroom Examples

### Example A: Interior vs. Boundary Minimum of a Convex Quadratic
Consider $f(x) = 2x^2 - 8x + 11$: $f'(x) = 4x - 8 = 0 \implies x^* = 2$, $f''(2) = 4 > 0$, $f(2) = 3$.
- On [0, 5]: $x^* = 2 \in (0, 5)$ is the **interior** global minimum ($f = 3$).
- On [3, 5]: $x^* = 2$ is infeasible; because $f'(x) > 0$ on [3, 5], the constrained global minimum shifts to the **lower boundary** $x = 3$ ($f(3) = 5$).
- By contrast, for concave $g(x) = -x^2 + 4x$ on [0, 5], $x = 2$ is a maximum ($g(2) = 4$), so the global minimum lies at the **upper boundary** $x = 5$ ($g(5) = -5$).

### Example B: Local vs. Global Minimum on a Nonconvex Quartic
Consider $p(x) = 3x^4 - 4x^3 - 12x^2 + 20$. Its derivative factors cleanly as $p'(x) = 12x^3 - 12x^2 - 24x = 12x(x - 2)(x + 1)$, with $p''(x) = 36x^2 - 24x - 24$:
- $x = -1$: $p''(-1) = +36 > 0 \implies$ **local minimum** with $p(-1) = 15$.
- $x = 0$: $p''(0) = -24 < 0 \implies$ **local maximum** with $p(0) = 20$.
- $x = 2$: $p''(2) = +72 > 0 \implies$ **global minimum** with $p(2) = -12$.
Gradient descent ($\alpha = 0.01$) starting at $x_0 = -1.5$ becomes trapped at $x = -1$ ($p = 15$), whereas starting at $x_0 = 1.5$ finds the global minimum $x = 2$ ($p = -12$).

### Example C: Bi-Objective Pareto Non-Dominance
Given four abstract candidate designs with $(f_1, f_2)$ to minimize: $P_0 = (1, 6)$, $P_1 = (3, 2)$, $P_2 = (4, 3)$, $P_3 = (6, 1)$. Point $P_2$ is strictly dominated by $P_1$ ($3 \le 4$ and $2 \le 3$), leaving Pareto-optimal set $\{P_0, P_1, P_3\}$. Equal-weight scalarization ($w_1 = 0.5$) selects $P_1$ ($J = 2.5$).

## 11. Scientific Assumptions

1. Deterministic, known, smooth objective functions without noisy evaluations.
2. Closed, bounded feasible intervals or finite discrete candidate sets.
3. Exact derivative evaluation (no finite-difference gradient noise).
4. Commensurate scaling when combining multiple objectives via weighted sums.

## 12. Common Misconceptions

- **Assuming $f'(x^*) = 0$ always finds the global minimum:** Stationary points can be local minima, local maxima, or inflection points; constrained optima often lie on boundaries where $f' \neq 0$.
- **Assuming gradient descent always finds the global optimum:** On nonconvex functions, gradient descent only guarantees local convergence at best, and diverges if step size $\alpha$ exceeds stability bounds.
- **Confusing mathematical optimality with practical engineering suitability:** An optimizer exploits every weakness or omitted constraint in an idealized model ("garbage in, optimal garbage out") [@martins2022optimization; @oberkampf2010vv].

## 13. Model Limitations and Safety Boundaries

Mathematical feasibility ($x \in \mathcal{F}$) only confirms satisfaction of encoded equations—never manufacturability, robustness to parameter uncertainty, regulatory compliance, or physical safety. These abstract classroom tools **must never** be applied to weapons, destructive processes, safety bypasses, critical infrastructure, or unvalidated operational engineering deployments.

## 14. Connections to Related Disciplines

- **System Modeling & Mathematics:** Combines models from `engineering.fundamentals.system-modeling` with differential calculus from `math.calculus.derivative-intro`.
- **Cross-Disciplinary Reach:** Directly parallels loss minimization in AI/machine learning, trajectory planning in robotics, and resource allocation across energy and aerospace systems.

## 15. Citation Keys Referenced

`[@boyd2004convex]`, `[@nocedal2006numerical]`, `[@martins2022optimization]`, `[@oberkampf2010vv]`, `[@mitocw15053]`, `[@bipm2026si]`.

## 16. Summary

Engineering optimization formalizes decision-making through objective functions, feasible regions, derivative optimality conditions, convexity, iterative search, and Pareto trade-offs. Recognizing the gap between local and global optima—and between mathematical optimality and real-world engineering feasibility—is essential for scientifically responsible design thinking.
