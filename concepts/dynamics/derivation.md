# Mathematical Derivations: Dynamics

**Concept ID:** `engineering.fundamentals.dynamics` | **Version:** `0.1.0`

## Derivation 1: Constant-Acceleration Kinematic Equations (1D)

### Starting Principles, Variables, and Conventions
Definitions of instantaneous velocity and acceleration along a 1D Cartesian axis $+x$ in an inertial frame [@hibbeler2016dynamics]:
$$v = \frac{dx}{dt}, \qquad a = \frac{dv}{dt}$$
- $x(t), x_0$: position and initial position at $t = 0$ [m].
- $v(t), v_0$: velocity and initial velocity [m/s].
- $a$: strictly constant acceleration [m/s²]; $t \ge 0$: elapsed time [s].

### Derivation Steps
1. Integrate $dv = a\,dt$ from $t = 0$ to $t$ with constant $a$:
   $$\int_{v_0}^{v(t)} dv = a\int_0^t d\tau \implies v(t) = v_0 + a t$$
2. Substitute $v(t) = dx/dt$ and integrate again from 0 to $t$:
   $$x(t) - x_0 = \int_0^t (v_0 + a\tau)\,d\tau = v_0 t + \frac{1}{2} a t^2$$
3. Eliminate time via the chain rule $a = \frac{dv}{dx}\frac{dx}{dt} = v\frac{dv}{dx}$:
   $$\int_{v_0}^v v'\,dv' = a\int_{x_0}^x dx' \implies \frac{1}{2}(v^2 - v_0^2) = a(x - x_0) \implies v^2 = v_0^2 + 2a(x - x_0)$$

### Dimensional Check
$[v_0 t] = (\text{m/s})\text{s} = \text{m}$; $[\frac{1}{2}at^2] = (\text{m/s}^2)\text{s}^2 = \text{m}$; $[v^2] = [2a\Delta x] = \text{m}^2/\text{s}^2$ [@bipm2026si].

### Special Cases and Limitations
If $a = 0$, motion reduces to uniform velocity $x(t) = x_0 + v_0 t$. Invalid whenever $a$ depends on $t$, $x$, or $v$ (e.g., springs or drag).

---

## Derivation 2: Linear Impulse-Momentum and Work-Energy Theorems

### Starting Principles and Variables
Newton's second law for a constant-mass classical particle ($m > 0$ kg) in an inertial frame [@kleppner2014mechanics; @beer2018vector]:
$$\mathbf{F}_{\text{net}} = m\frac{d\mathbf{v}}{dt} = \frac{d(m\mathbf{v})}{dt} = \frac{d\mathbf{p}}{dt}$$

### Derivation Steps
1. **Impulse-Momentum:** Integrate with respect to time over $[t_1, t_2]$:
   $$\mathbf{J}_{1\to 2} = \int_{t_1}^{t_2} \mathbf{F}_{\text{net}}(t)\,dt = \int_{\mathbf{p}_1}^{\mathbf{p}_2} d\mathbf{p} = \mathbf{p}_2 - \mathbf{p}_1$$
   For a constant force $\mathbf{F}$ over $\Delta t = t_2 - t_1$, $\mathbf{J} = \mathbf{F}\Delta t$ and $\mathbf{v}_2 = \mathbf{v}_1 + (\mathbf{F}/m)\Delta t$.
2. **Work-Energy:** Take the dot product of $\mathbf{F}_{\text{net}} = m\,d\mathbf{v}/dt$ with infinitesimal displacement $d\mathbf{r} = \mathbf{v}\,dt$:
   $$\mathbf{F}_{\text{net}}\cdot d\mathbf{r} = m\frac{d\mathbf{v}}{dt}\cdot\mathbf{v}\,dt = \frac{1}{2} m\,d(\mathbf{v}\cdot\mathbf{v}) = d\!\left(\frac{1}{2}m v^2\right) = dK$$
   Integrating from state 1 to state 2 yields:
   $$W_{1\to 2} = \int_{\mathbf{r}_1}^{\mathbf{r}_2} \mathbf{F}_{\text{net}}\cdot d\mathbf{r} = K_2 - K_1 = \Delta K$$
3. **Mechanical Energy Conservation:** For uniform gravity $\mathbf{F}_g = -mg\hat{\mathbf{j}}$, $W_g = \int_{h_1}^{h_2} (-mg)\,dy = -(mgh_2 - mgh_1) = -\Delta U_g$. Splitting $W_{\text{net}} = W_c + W_{nc} = -\Delta U + W_{nc}$ yields $\Delta(K + U) = W_{nc}$. Thus $K + U = \text{const}$ iff $W_{nc} = 0$ [@openstax2016vol1].

### Dimensional Check
$[\mathbf{J}] = \text{N}\cdot\text{s} = (\text{kg}\cdot\text{m/s}^2)\text{s} = \text{kg}\cdot\text{m/s} = [\mathbf{p}]$; $[W] = \text{N}\cdot\text{m} = \text{J} = \text{kg}\cdot\text{m}^2/\text{s}^2 = [K] = [U_g]$.

---

## Derivation 3: Exact Global Error of Explicit Euler for Constant Acceleration

### Starting Principles and Steps
Given $x_{k+1} = x_k + v_k \Delta t$ and $v_{k+1} = v_k + a \Delta t$ with constant $a$ and $k = 0, \dots, N-1$:
1. By induction, $v_k = v_0 + k a \Delta t$ (exact at every grid point $t_k = k\Delta t$).
2. Sum position updates:
   $$x_N = x_0 + \sum_{k=0}^{N-1} (v_0 + k a \Delta t)\Delta t = x_0 + v_0 (N\Delta t) + a (\Delta t)^2 \frac{N(N-1)}{2}$$
3. Let $T = N\Delta t$. Compare with $x_{\text{exact}}(T) = x_0 + v_0 T + \frac{1}{2} a T^2$:
   $$x_{\text{exact}}(T) - x_N = \frac{1}{2}a(N\Delta t)^2 - \frac{1}{2}a N(N-1)(\Delta t)^2 = \frac{1}{2}a N (\Delta t)^2 = \frac{1}{2}a T \Delta t$$

### Interpretation and Limitations
The global position error scales linearly with step size $\Delta t$ ($O(\Delta t)$, first-order accuracy) and vanishes as $\Delta t \to 0$. Note that Newton's second law is a foundational empirical postulate of classical physics (limited to $v \ll c$, macroscopic scales, and inertial frames), whereas the kinematic and Euler error formulas above are exact mathematical consequences once $a = \text{const}$ is assumed [@kleppner2014mechanics].

## References
`[@bipm2026si]`, `[@hibbeler2016dynamics]`, `[@beer2018vector]`, `[@kleppner2014mechanics]`, `[@openstax2016vol1]`.
