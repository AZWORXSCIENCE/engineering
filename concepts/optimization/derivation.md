# Mathematical Derivations: Engineering Optimization

**Concept ID:** `engineering.fundamentals.optimization` | **Version:** `0.1.0`

## Derivation 1: Exact Constrained Minimum of a 1D Quadratic on a Closed Interval

### Starting Principles, Variables, and Assumptions
Minimize $f(x) = a x^2 + b x + c$ over compact interval $\mathcal{F} = [L, U]$ with $L \le U$ and real parameters $a, b, c$ [@boyd2004convex; @nocedal2006numerical]. By the Weierstrass extreme value theorem, a global minimum exists in $[L, U]$.

### Derivation Steps
1. Differentiate twice: $f'(x) = 2ax + b$, $f''(x) = 2a$.
2. **Case 1 ($a > 0$, strictly convex):** Unique unconstrained stationary point is $x_{\text{stat}} = -b/(2a)$ with $f''(x_{\text{stat}}) = 2a > 0$.
  - If $L < x_{\text{stat}} < U$: $x^* = x_{\text{stat}}$ is the unique **interior** global minimum with $f(x^*) = c - b^2/(4a)$.
  - If $x_{\text{stat}} \le L$: $f'(x) = 2a(x - x_{\text{stat}}) \ge 0$ for all $x \in [L, U]$, so $f$ is non-decreasing and $x^* = L$ (**lower boundary**).
  - If $x_{\text{stat}} \ge U$: $f'(x) \le 0$ on $[L, U]$, so $x^* = U$ (**upper boundary**).
3. **Case 2 ($a \le 0$, linear or concave):** For $a < 0$, $f''(x) < 0$ everywhere so any interior stationary point is a strict maximum; for $a = 0$, $f$ is linear/constant. In both cases the global minimum must be attained at an endpoint: $x^* \in \arg\min_{x \in \{L, U\}} f(x)$ (or everywhere if $a = b = 0$).

### Dimensional Check
$[ax^2] = [bx] = [c] = [F]$, hence $[x_{\text{stat}}] = [-b/(2a)] = ([F]/[x])/([F]/[x]^2) = [x]$ [@bipm2026si].

---

## Derivation 2: Exact Convergence Condition of Fixed-Step Gradient Descent on a Convex Quadratic

### Starting Principles and Variables
Apply fixed-step 1D gradient descent $x_{k+1} = x_k - \alpha f'(x_k)$ ($\alpha > 0$) to strictly convex $f(x) = ax^2 + bx + c$ ($a > 0$) with unique minimizer $x^* = -b/(2a)$ [@boyd2004convex; @nocedal2006numerical].

### Derivation Steps
1. Express the gradient relative to $x^*$: since $b = -2ax^*$,
   $$f'(x_k) = 2a x_k + b = 2a(x_k - x^*)$$
2. Subtract $x^*$ from both sides of the iteration rule and let $e_k = x_k - x^*$:
   $$e_{k+1} = e_k - \alpha (2a e_k) = (1 - 2a\alpha) e_k$$
3. By induction, after $k$ iterations:
   $$e_k = (1 - 2a\alpha)^k e_0, \qquad |f'(x_k)| = 2a |1 - 2a\alpha|^k |e_0|$$
4. **Exact Convergence Criterion:** $e_k \to 0$ for arbitrary $e_0 \neq 0$ iff $|1 - 2a\alpha| < 1$:
   $$-1 < 1 - 2a\alpha < 1 \iff 0 < 2a\alpha < 2 \iff 0 < \alpha < \frac{1}{a} = \frac{2}{L_{\text{Lip}}}$$
   where $L_{\text{Lip}} = f''(x) = 2a$ is the Lipschitz constant of $f'$.

### Special Cases and Limitations
- **Exact one-step convergence:** $\alpha = 1/(2a)$ gives $1 - 2a\alpha = 0 \implies x_1 = x^*$ in a single step (equivalent to Newton's method for quadratics).
- **Divergence:** If $\alpha > 1/a$, $|1 - 2a\alpha| > 1$ and $|e_k| \to \infty$ geometrically (e.g., for $a = 2$, $1/a = 0.5$, so $\alpha = 0.6$ amplifies error by −1.4 per step).
- **Nonconvex limitation:** For nonconvex polynomials such as $p(x) = 3x^4 - 4x^3 - 12x^2 + 20$ ($p'(x) = 12x(x-2)(x+1)$), local curvature varies with $x$, and gradient descent has no global convergence guarantee—converging to local minimum $x = -1$ ($p = 15$) from $x_0 = -1.5$ rather than global minimum $x = 2$ ($p = -12$).

### Epistemic Note
Optimality theorems are exact deductive results within their assumed mathematical formulation; practical engineering validity depends entirely on whether the objective and constraints faithfully model physical reality [@martins2022optimization; @oberkampf2010vv].

## References
`[@boyd2004convex]`, `[@nocedal2006numerical]`, `[@martins2022optimization]`, `[@oberkampf2010vv]`, `[@bipm2026si]`.
