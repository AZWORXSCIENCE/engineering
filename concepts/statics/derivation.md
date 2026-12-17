# Mathematical Derivations: Statics

**Concept ID:** `engineering.fundamentals.statics` | **Version:** `0.1.0`

## Derivation 1: Orthogonal Force-Vector Decomposition and Resultant

### Starting Principles and Variables
From 2D Euclidean vector geometry in a right-handed Cartesian plane $(\hat{\mathbf{i}}, \hat{\mathbf{j}})$ [@hibbeler2016statics; @openstax2016vol1]:
- $\mathbf{F}$: coplanar force vector [N], magnitude $F = \|\mathbf{F}\| \ge 0$ [N].
- $\theta$: angle measured counterclockwise (CCW) from the $+x$ axis [rad].
- $F_x, F_y$: orthogonal scalar projections along $+x$ and $+y$ [N].

### Assumptions and Conventions
Planar Euclidean geometry; $+x$ right, $+y$ up; $\theta$ positive CCW.

### Derivation Steps
1. Express the unit vector along $\mathbf{F}$ as $\hat{\mathbf{u}}_F = \cos\theta\,\hat{\mathbf{i}} + \sin\theta\,\hat{\mathbf{j}}$.
2. Multiply by scalar magnitude $F$:
   $$\mathbf{F} = F\hat{\mathbf{u}}_F = (F\cos\theta)\hat{\mathbf{i}} + (F\sin\theta)\hat{\mathbf{j}} \implies F_x = F\cos\theta, \quad F_y = F\sin\theta$$
3. For a system of $n$ forces $\{\mathbf{F}_i\}_{i=1}^n$, vector addition distributes over basis vectors:
   $$\mathbf{R} = \sum_{i=1}^n \mathbf{F}_i = \left(\sum_{i=1}^n F_{i,x}\right)\hat{\mathbf{i}} + \left(\sum_{i=1}^n F_{i,y}\right)\hat{\mathbf{j}} = R_x\hat{\mathbf{i}} + R_y\hat{\mathbf{j}}$$
4. By the Pythagorean identity on orthogonal components, $\|\mathbf{R}\| = \sqrt{R_x^2 + R_y^2}$ and $\theta_R = \operatorname{atan2}(R_y, R_x)$ for $\|\mathbf{R}\| > 0$.

### Dimensional Check
$\cos\theta$ and $\sin\theta$ are dimensionless [1], so $[F_x] = [F_y] = [\text{N}][1] = \text{N}$ and $[\sqrt{R_x^2 + R_y^2}] = \sqrt{\text{N}^2} = \text{N}$ [@bipm2026si].

### Interpretation, Special Cases, and Limitations
When $\mathbf{R} = \mathbf{0}$, direction $\theta_R$ is mathematically undefined (assigned 0° by numerical convention in `examples.py`). This derivation is an exact mathematical identity of Euclidean vector spaces.

---

## Derivation 2: 2D Scalar Moment, Reference-Point Shift, and Transmissibility

### Starting Principles and Variables
From the 3D vector definition of moment about reference point $O = (x_O, y_O, 0)$ for a force $\mathbf{F} = (F_x, F_y, 0)$ applied at $P = (x, y, 0)$ [@beer2018vector]:
$$\mathbf{M}_O = \mathbf{r}_{O\to P} \times \mathbf{F}$$
- $\mathbf{r}_{O\to P} = (x - x_O)\hat{\mathbf{i}} + (y - y_O)\hat{\mathbf{j}}$ [m]; $\mathbf{F}$ [N]; $\mathbf{M}_O$ [N·m].

### Assumptions and Conventions
Idealized rigid body in an inertial frame; coplanar vectors in $z = 0$; $+z$ out of page (CCW positive).

### Derivation Steps
1. Expand the cross product determinant:
   $$\mathbf{M}_O = \begin{vmatrix} \hat{\mathbf{i}} & \hat{\mathbf{j}} & \hat{\mathbf{k}} \\ x - x_O & y - y_O & 0 \\ F_x & F_y & 0 \end{vmatrix} = \left[(x - x_O)F_y - (y - y_O)F_x\right]\hat{\mathbf{k}}$$
   Hence the scalar moment is $M_{O,z} = (x - x_O)F_y - (y - y_O)F_x$.
2. **Transmissibility along the line of action:** Shift the application point to $P' = P + s\mathbf{F}$ ($s \in \mathbb{R}$):
   $$\mathbf{M}_O' = (\mathbf{r}_{O\to P} + s\mathbf{F}) \times \mathbf{F} = \mathbf{r}_{O\to P}\times\mathbf{F} + s(\mathbf{F}\times\mathbf{F}) = \mathbf{M}_O$$
   because $\mathbf{F}\times\mathbf{F} = \mathbf{0}$.
3. **Reference-point invariance under translational equilibrium:** For any second reference point $Q$, $\mathbf{r}_{Q\to P_i} = \mathbf{r}_{Q\to O} + \mathbf{r}_{O\to P_i}$, so:
   $$\sum_{i=1}^n \mathbf{M}_{Q,i} = \sum_{i=1}^n (\mathbf{r}_{Q\to O} + \mathbf{r}_{O\to P_i})\times\mathbf{F}_i = \mathbf{r}_{Q\to O}\times\left(\sum_{i=1}^n \mathbf{F}_i\right) + \sum_{i=1}^n \mathbf{M}_{O,i}$$
   If $\sum \mathbf{F}_i = \mathbf{0}$ and $\sum \mathbf{M}_{O,i} = \mathbf{0}$, then $\sum \mathbf{M}_{Q,i} = \mathbf{0}$ for every point $Q$.

### Dimensional Check
$[(x - x_O)F_y] = \text{m}\cdot\text{N} = \text{N}\cdot\text{m}$ [@newell2019nist330].

### Interpretation, Special Cases, and Limitations
- *Special case (line of action through $O$):* If $\mathbf{r}_{O\to P} \parallel \mathbf{F}$, then $M_{O,z} = 0$.
- *Special case (pure couple):* If $\mathbf{F}_1 = -\mathbf{F}_2$ at separation $\mathbf{d}$, then $\sum \mathbf{F} = \mathbf{0}$ and $\mathbf{M}_Q = \mathbf{d}\times\mathbf{F}_1$ is independent of reference point $Q$.
- *Scientific limitation:* Transmissibility is valid solely for external rigid-body equilibrium; real deformable solids experience different internal stresses depending on the exact point of load application [@hibbeler2016statics].

---

## Derivation 3: Static Equilibrium Reactions on an Idealized 1D Rigid Line

### Starting Principles and Variables
Newton's second law ($\mathbf{a}=\mathbf{0}$) and rotational equilibrium ($\alpha=0$) for a weightless rigid line segment $[0, L]$ ($L > 0$ m) with upward reactions $R_A$ at $x=0$, $R_B$ at $x=L$, and downward point loads $P_i$ [N] at $x_i \in [0, L]$ [m] [@hibbeler2016statics; @mitocw2001].

### Derivation Steps
1. Sum moments about $A$ ($x_A = 0$, CCW positive):
   $$\sum M_{A,z} = L R_B - \sum_{i=1}^n P_i x_i = 0 \implies R_B = \frac{1}{L}\sum_{i=1}^n P_i x_i$$
2. Sum vertical forces ($+y$ upward):
   $$\sum F_y = R_A + R_B - \sum_{i=1}^n P_i = 0 \implies R_A = \sum_{i=1}^n P_i - R_B = \sum_{i=1}^n P_i\left(1 - \frac{x_i}{L}\right)$$

### Dimensional Check
$[R_B] = (\text{N}\cdot\text{m})/\text{m} = \text{N}$; $1 - x_i/L$ is dimensionless, so $[R_A] = \text{N}$.

### Special Cases and Empirical Distinction
- Single load $P$ at midpoint $x_1 = L/2$: $R_A = R_B = P/2$.
- Note on friction: By contrast with these exact equilibrium derivations, the dry-friction bound $|f_s| \le \mu_s N$ is an **empirical constitutive model** summarizing macroscopic surface contact experiments, not a deductive theorem from Newton's laws [@beer2018vector].

## References
`[@bipm2026si]`, `[@newell2019nist330]`, `[@hibbeler2016statics]`, `[@beer2018vector]`, `[@mitocw2001]`, `[@openstax2016vol1]`.
