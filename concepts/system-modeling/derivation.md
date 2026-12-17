# Mathematical Derivations: System Modeling

**Concept ID:** `engineering.fundamentals.system-modeling` | **Version:** `0.1.0`

## Derivation 1: Exact Solution of First-Order Continuous Linear Time-Invariant (LTI) Model

### Starting Principles, Variables, and Assumptions
Governing scalar first-order LTI ordinary differential equation [@astrom2021feedback; @mitocw1803]:
$$\tau \frac{dx}{dt} + x = k u, \qquad x(0) = x_0$$
- $x(t)$: state variable $[X]$; $x_0$: initial condition $[X]$.
- $\tau > 0$: time constant [s]; $k$: steady-state gain $[X]/[U]$; $u$: constant input $[U]$; $t \ge 0$ [s].
- Assumptions: constant lumped parameters, deterministic constant step forcing $u$, continuous differentiability.

### Derivation Steps
1. Rearrange into standard integrating-factor form:
   $$\frac{dx}{dt} + \frac{1}{\tau} x = \frac{k u}{\tau}$$
2. Multiply both sides by integrating factor $\mu(t) = e^{t/\tau}$:
   $$\frac{d}{dt}\!\left(x(t) e^{t/\tau}\right) = \frac{k u}{\tau} e^{t/\tau}$$
3. Integrate both sides from 0 to $t$:
   $$x(t)e^{t/\tau} - x_0 = k u \left(e^{t/\tau} - 1\right)$$
4. Multiply by $e^{-t/\tau}$ and group steady-state ($x_{\text{ss}} = ku$) and transient terms:
   $$x(t) = k u + (x_0 - k u) e^{-t/\tau}$$

### Dimensional Check
$[t/\tau] = \text{s}/\text{s} = 1$ (dimensionless exponent); $[ku] = ([X]/[U])[U] = [X] = [x_0]$ [@bipm2026si].

### Interpretation and Special Cases
- $t = 0$: $x(0) = x_0$.
- $t = \tau$: $x(\tau) = x_0 e^{-1} + ku(1 - e^{-1}) \approx 0.3679 x_0 + 0.6321 ku$ (63.21% of the step toward steady state).
- $t \to \infty$: $e^{-t/\tau} \to 0$, so $x(t) \to ku$ (asymptotic stability for $\tau > 0$).

---

## Derivation 2: Discrete-Time State Recursion, Fixed Point, and Forward-Euler Stability

### Starting Principles and Variables
Scalar discrete-time LTI state transition $x_{k+1} = a x_k + b u$ for constant input $u$ and dimensionless multiplier $a$ [@astrom2021feedback].

### Derivation Steps
1. **Closed-Form Geometric Sum ($a \neq 1$):** By induction,
   $$x_N = a^N x_0 + b u \sum_{j=0}^{N-1} a^j = a^N x_0 + b u \frac{1 - a^N}{1 - a}$$
2. **Equilibrium Fixed Point:** Setting $x_{k+1} = x_k = x^*$ yields $x^* = a x^* + bu \implies x^* = \frac{bu}{1 - a}$ (for $a \neq 1$). If $x_0 = x^*$, the state remains strictly invariant ($x_k = x^*$ for all $k$).
3. **Stability Condition:** Deviations $e_k = x_k - x^*$ satisfy $e_k = a^k e_0$, which decays to zero iff $|a| < 1$.
4. **Forward-Euler Discretization of $\tau\dot{x} + x = ku$:** Approximating $\dot{x}(t_n) \approx (x_{n+1} - x_n)/\Delta t$ gives:
   $$x_{n+1} = \left(1 - \frac{\Delta t}{\tau}\right) x_n + \left(\frac{\Delta t}{\tau}\right)(k u)$$
   Comparing with $x_{n+1} = a x_n + b u$ identifies $a_{\text{Euler}} = 1 - \Delta t / \tau$. Stability $|a_{\text{Euler}}| < 1$ requires:
   $$-1 < 1 - \frac{\Delta t}{\tau} < 1 \iff 0 < \frac{\Delta t}{\tau} < 2 \iff 0 < \Delta t < 2\tau$$

### Interpretation and Limitations
Even when the underlying physical ODE is stable ($\tau > 0$), choosing $\Delta t \ge 2\tau$ causes numerical instability ($|a_{\text{Euler}}| \ge 1$). Furthermore, monotonic non-oscillatory decay requires $0 < \Delta t \le \tau$ (for $\tau < \Delta t < 2\tau$, $a_{\text{Euler}} < 0$ introduces artificial sign-alternating numerical oscillation). These stability bounds are exact properties of the discrete linear scheme; whether the linear ODE itself accurately mirrors a physical artifact is an empirical validation question [@oberkampf2010vv].

## References
`[@bipm2026si]`, `[@astrom2021feedback]`, `[@oberkampf2010vv]`, `[@mitocw1803]`.
