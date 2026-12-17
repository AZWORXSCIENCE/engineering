# Mathematical Derivations: Thermodynamics

**Concept ID:** `engineering.fundamentals.thermodynamics` | **Version:** `0.1.0`

## Derivation 1: Closed-System First Law Energy Balance and Isobaric Boundary Work

### Starting Principles, Variables, and Sign Convention
1. Conservation of total energy for a closed system (fixed control mass) with negligible kinetic and potential energy changes ($\Delta KE = \Delta PE = 0$) [@moran2018thermodynamics; @openstax2016vol2]:
   $$\Delta U = Q - W$$
   with $Q > 0$ heat **into** the system [J] and $W > 0$ work done **by** the system [J].
2. Mechanical boundary work of a quasi-equilibrium moving planar piston of area $A$ [m²] under uniform interior pressure $P > 0$ [Pa] displacing outward by $dx$ [m]: $\delta W = F\,dx = (PA)\,dx = P\,dV$.

### Derivation Steps
1. Integrate moving-boundary work along a quasi-equilibrium path from $V_1$ to $V_2$:
   $$W_{1\to 2} = \int_{V_1}^{V_2} P\,dV$$
2. For an **isobaric** ($P = \text{const}$) quasi-equilibrium process:
   $$W_{\text{isobaric}} = P\int_{V_1}^{V_2} dV = P(V_2 - V_1) = P\Delta V$$
3. Substituting into the First Law yields:
   $$Q_{\text{isobaric}} = \Delta U + P\Delta V = (U_2 + P V_2) - (U_1 + P V_1) = \Delta H$$
   where $H \equiv U + PV$ is the enthalpy state function [J].

### Dimensional Check
$[P\Delta V] = (\text{N}/\text{m}^2)\cdot\text{m}^3 = \text{N}\cdot\text{m} = \text{J} = [\Delta U] = [Q]$ [@bipm2026si].

### Limitations and Epistemic Note
The First Law is an established universal physical conservation principle. By contrast, $W = \int P\,dV$ assumes a **quasi-equilibrium** (internally reversible) process with uniform pressure and zero boundary friction; irreversible rapid expansion does less work than $\int P\,dV$ [@cengel2019thermodynamics].

---

## Derivation 2: Entropy Change of an Incompressible Substance with Constant Specific Heat

### Starting Principles and Assumptions
From the Clausius definition of entropy change for an internally reversible path between equilibrium states 1 and 2 [@moran2018thermodynamics]:
$$dS = \left(\frac{\delta Q}{T}\right)_{\text{rev}}$$
Assumptions: incompressible substance ($dV = 0 \implies \delta W_{\text{rev}} = 0$), constant specific heat capacity $c > 0$ [J/(kg·K)] (empirical constitutive assumption), single phase, mass $m > 0$ [kg], absolute temperatures $T_1, T_2 > 0$ [K].

### Derivation Steps
1. Since $\delta W_{\text{rev}} = 0$, the First Law gives $\delta Q_{\text{rev}} = dU = m c\,dT$.
2. Substitute into the Clausius entropy differential:
   $$dS = \frac{m c\,dT}{T}$$
3. Integrate from $T_1$ to $T_2$ with constant $m$ and $c$:
   $$\Delta S = S_2 - S_1 = m c \int_{T_1}^{T_2} \frac{dT}{T} = m c \ln\!\left(\frac{T_2}{T_1}\right)$$

### Dimensional Check
$\ln(T_2/T_1)$ is dimensionless [1] because $T_2/T_1$ is a ratio of kelvins; $[mc] = \text{kg}\cdot\text{J}/(\text{kg}\cdot\text{K}) = \text{J/K} = [\Delta S]$.

### Special Cases
- Isothermal reversible transfer at constant $T$: $\Delta S = Q_{\text{rev}} / T$.
- $T_2 = T_1$: $\Delta S = m c \ln(1) = 0$ J/K.
- Since $S$ is a state function, $\Delta S = m c \ln(T_2/T_1)$ gives the exact entropy change between states $T_1$ and $T_2$ for this idealized constant-$c$ substance even if the actual process connecting them is irreversible.

---

## Derivation 3: Theoretical Carnot Thermal Efficiency Upper Bound

### Starting Principles
Consider a cyclic heat engine absorbing heat $Q_H > 0$ from a hot reservoir at constant $T_H > 0$ K, rejecting heat $Q_C > 0$ to a cold reservoir at constant $T_C \in (0, T_H]$ K, and producing net work $W_{\text{net}}$ per cycle [@openstax2016vol2; @moran2018thermodynamics].

### Derivation Steps
1. **Cyclic First Law ($\Delta U_{\text{cycle}} = 0$):** $W_{\text{net}} = Q_H - Q_C$, so thermal efficiency is:
   $$\eta = \frac{W_{\text{net}}}{Q_H} = 1 - \frac{Q_C}{Q_H}$$
2. **Cyclic Second Law ($\Delta S_{\text{engine,cycle}} = 0$):** The composite entropy change of both reservoirs per cycle satisfies:
   $$\Delta S_{\text{universe}} = -\frac{Q_H}{T_H} + \frac{Q_C}{T_C} \ge 0 \implies \frac{Q_C}{Q_H} \ge \frac{T_C}{T_H}$$
3. Substituting the inequality into $\eta = 1 - Q_C/Q_H$ gives:
   $$\eta \le 1 - \frac{T_C}{T_H} \equiv \eta_{\text{Carnot}}$$
   with equality strictly when $\Delta S_{\text{universe}} = 0$ (totally reversible Carnot cycle).

### Dimensional Check and Limitations
$T_C / T_H$ is dimensionless [1], yielding dimensionless $\eta_{\text{Carnot}} \in [0, 1)$. Requires absolute temperature in kelvins; real engines always exhibit $\eta < \eta_{\text{Carnot}}$ due to irreversibilities. Note also that the ideal-gas law $PV = nRT$ is a limiting theoretical/empirical equation of state valid at low density, not an exact law for dense or near-critical fluids [@cengel2019thermodynamics].

## References
`[@bipm2026si]`, `[@cengel2019thermodynamics]`, `[@moran2018thermodynamics]`, `[@openstax2016vol2]`.
