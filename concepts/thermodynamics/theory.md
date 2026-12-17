# Thermodynamics

## 1. Concept Identification

- **Concept ID:** `engineering.fundamentals.thermodynamics`
- **Version:** `0.1.0`
- **Domain:** Engineering (`beginner`)
- **Validation Level:** `L0` (Draft research package; pending human review and rights clearance)
- **License:** `NOASSERTION`

## 2. Introduction

Thermodynamics is the macroscopic science of energy, energy transfer, equilibrium states, and directional constraints on physical processes [@cengel2019thermodynamics; @moran2018thermodynamics]. Rather than tracking individual molecules, classical engineering thermodynamics analyzes bulk system boundaries through conservation of energy (First Law) and directional entropy accounting (Second Law).

## 3. Scientific Motivation

Mechanical energy conservation (`physics.mechanics.energy-conservation`) breaks down whenever friction, mixing, or temperature gradients occur. Thermodynamics resolves this by unifying macroscopic mechanical work with microscopic internal energy and heat transfer—while establishing fundamental upper bounds on how efficiently thermal energy can be converted into work [@openstax2016vol2].

## 4. Learning Objectives

1. Define thermodynamic systems, surroundings, and boundaries, and classify open, closed, and isolated systems.
2. Distinguish intensive versus extensive properties, state functions versus path functions, and temperature versus heat transfer versus internal energy.
3. Apply the Zeroth, First, and Second Laws of Thermodynamics under a declared sign convention ($\Delta U = Q - W$) in coherent SI units.
4. Explain entropy accurately as a state function measuring energy dispersal across accessible microstates, contrast reversible and irreversible processes, and evaluate idealized specific-heat, ideal-gas, and Carnot efficiency bounds.

## 5. Definitions

- **System, Surroundings, and Boundary:** The *system* is the chosen region or fixed quantity of matter under study; everything external is the *surroundings*; the real or imaginary surface separating them is the *boundary* [@moran2018thermodynamics].
  - **Closed system (control mass):** Fixed mass; energy (heat and work) may cross the boundary, mass cannot.
  - **Open system (control volume):** Both mass and energy may cross the boundary.
  - **Isolated system:** Neither mass nor energy crosses the boundary.
- **Intensive vs. Extensive Properties:** *Intensive* properties ($T, P, \rho$) do not depend on system size; *extensive* properties ($m, V, U, S$) scale proportionally with system mass/extent.
- **Temperature, Heat Transfer, and Internal Energy (Critical Distinction):**
  - **Temperature ($T$):** An intensive state property governing thermal equilibrium and direction of spontaneous heat flow.
  - **Internal Energy ($U$):** An extensive state property representing the total microscopic kinetic and potential energies stored *within* the system.
  - **Heat ($Q$) and Work ($W$):** Boundary *transfer processes* (path functions, not stored properties). A system contains internal energy $U$, never "contains heat" or "contains work" [@cengel2019thermodynamics; @openstax2016vol2].
- **Heat Capacity ($C$) and Specific Heat ($c$):** $C = \delta Q / dT$ [J/K] along a specified process path; specific heat $c = C/m$ [J/(kg·K)] (distinguishing constant-volume $c_v$ and constant-pressure $c_p$).

## 6. Mathematical Foundations and Sign Convention

**Declared Closed-System Sign Convention:** Throughout this package, we adopt the classical physics/engineering closed-system convention [@moran2018thermodynamics; @openstax2016vol2] (noting that some texts such as Çengel et al. [@cengel2019thermodynamics] alternatively use explicit `in`/`out` subscripts):
- $Q > 0$: net heat transfer **into** the system; $Q < 0$: heat transfer **out** of the system.
- $W > 0$: net work done **by** the system on surroundings (e.g., boundary expansion); $W < 0$: work done **on** the system (e.g., compression).

Under this convention, the First Law for a stationary closed system ($\Delta KE = \Delta PE = 0$) is:

$$\Delta U = U_2 - U_1 = Q - W$$

Temperature conversion follows the exact BIPM SI definition [@bipm2026si]:

$$\frac{t}{^\circ\text{C}} = \frac{T}{\text{K}} - 273.15$$

## 7. Engineering Principles

- **Zeroth Law of Thermodynamics:** If systems $A$ and $B$ are each in thermal equilibrium with a third system $C$, then $A$ and $B$ are in thermal equilibrium with each other—providing the logical foundation for thermometry [@cengel2019thermodynamics].
- **First Law of Thermodynamics (Energy Balance):** Energy cannot be created or destroyed; any change in stored system energy equals net energy transferred across the boundary by heat and work (and mass flow in open systems).
- **Second Law of Thermodynamics and Entropy:** Energy transfers exhibit a preferred direction: heat never flows spontaneously from a colder body to a hotter body without external work (Clausius statement), and no cyclic device can convert heat from a single thermal reservoir completely into work (Kelvin–Planck statement) [@openstax2016vol2]. Entropy $S$ is an extensive state function defined via reversible heat transfer $dS = \delta Q_{\text{rev}} / T$. For any process in an isolated composite (system + surroundings), $\Delta S_{\text{universe}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0$, with equality strictly for idealized **reversible** processes and strict inequality for real **irreversible** processes (friction, finite-$\Delta T$ heat transfer, unrestrained expansion, mixing).
- **Accurate Interpretation of Entropy:** Avoid reducing entropy merely to visual "disorder" or "chaos." As documented in thermodynamics education literature, entropy change quantitatively indexes **energy dispersal**—the spreading of thermal energy at a defined temperature across a larger number of accessible microscopic quantum states [@lambert2002entropy].
- **Carnot Efficiency Bound:** Any cyclic heat engine exchanging heat strictly with two idealized reservoirs at absolute temperatures $T_H > T_C > 0$ K satisfies $\eta = W_{\text{net}} / Q_H \le \eta_{\text{Carnot}} = 1 - T_C / T_H$ [@moran2018thermodynamics].

## 8. Equations and Coherent SI Units

All constants align with BIPM SI Brochure (9th ed. v4.01) and CODATA 2022, where the molar gas constant $R = N_A k = 8.31446261815324$ J/(mol·K) is exact (tabulated concisely as `8.314 462 618... J mol⁻¹ K⁻¹`) [@bipm2026si; @newell2019nist330; @mohr2025codata2022]:

| Quantity | Symbol | Coherent SI Unit | Base SI Equivalent |
| :--- | :--- | :--- | :--- |
| Thermodynamic temperature | $T$ | K | K |
| Celsius temperature | $t$ | °C | K (shifted by 273.15) |
| Energy, Heat, Work | $U, Q, W$ | J | kg·m²·s⁻² |
| Entropy | $S, \Delta S$ | J/K | kg·m²·s⁻²·K⁻¹ |
| Specific heat capacity | $c, c_p, c_v$ | J/(kg·K) | m²·s⁻²·K⁻¹ |
| Pressure / Volume / Moles | $P, V, n$ | Pa, m³, mol | kg·m⁻¹·s⁻², m³, mol |
| Thermal efficiency | $\eta, \eta_{\text{Carnot}}$ | 1 (dimensionless) | 1 |

## 9. Idealized Mathematical Models

Elementary engineering thermodynamics employs idealized reference processes: isothermal ($T = \text{const}$), isobaric ($P = \text{const}$, $W = P\Delta V$), isochoric ($V = \text{const}$, $W = 0$), and adiabatic ($Q = 0$), coupled with the ideal-gas equation of state $PV = nRT$ and constant specific heat approximations [@cengel2019thermodynamics].

## 10. Worked Classroom Examples (Abstract States)

### Example A: Closed-System First Law Energy Accounting
An abstract closed system receives $Q = +500$ J of heat while doing $W = +200$ J of expansion work: $\Delta U = Q - W = 500 - 200 = +300$ J. In a separate adiabatic compression ($Q = 0$, 150 J of work done *on* the system, so $W = -150$ J), $\Delta U = 0 - (-150) = +150$ J.

### Example B: Ideal-Gas State and Constant-Heat-Capacity Entropy
For $n = 1.0$ mol of an abstract ideal gas at $T = 300.0$ K (26.85 °C) in $V = 0.025$ m³:
$$P = \frac{nRT}{V} = \frac{1.0 \times 8.31446261815324 \times 300.0}{0.025} = 99\,773.5514\text{ Pa}$$
For $m = 1.0$ kg of an incompressible idealized substance with constant $c = 1,000$ J/(kg·K) heated from $T_1 = 300$ K to $T_2 = 600$ K, $\Delta S = m c \ln(T_2/T_1) = 1\,000 \ln(2) \approx 693.147$ J/K.

### Example C: Carnot Efficiency Bound
Between abstract reservoirs at $T_C = 300$ K and $T_H = 600$ K, $\eta_{\text{Carnot}} = 1 - 300/600 = 0.50$ (50%). No real engine between these reservoirs can attain or exceed 0.50.

## 11. Scientific Assumptions

1. Macroscopic local/global equilibrium so $T, P, U, S$ are well-defined single values.
2. Stationary closed systems ($\Delta KE = \Delta PE = 0$) with explicit $Q - W$ sign convention.
3. Ideal-gas limit (negligible intermolecular forces and finite molecular volume).
4. Constant specific heat capacities without phase changes or chemical reactions.

## 12. Common Misconceptions

- **Equating heat with temperature or internal energy:** Heat is energy *in transit* due to a temperature difference; temperature measures average thermal equilibrium potential, and internal energy is stored energy.
- **Using Celsius in $PV = nRT$ or $\eta_{\text{Carnot}}$:** Both equations strictly require absolute temperature in kelvins (K).
- **Equating entropy strictly with "visual messiness":** Entropy quantifies energy dispersal across microstates, not macroscopic aesthetic clutter [@lambert2002entropy].
- **Thinking $\Delta S_{\text{sys}} < 0$ violates the Second Law:** A system's entropy can decrease (e.g., cooling) provided the surroundings' entropy increases by at least as much so $\Delta S_{\text{universe}} \ge 0$.

## 13. Model Limitations and Safety Boundaries

Real gases deviate significantly from $PV = nRT$ at high pressures or near phase transitions; real specific heats vary with temperature; and real processes are irreversible with finite heat-transfer rates. Classroom state equations **must not** be used for pressure-vessel design, combustion systems, boiler/engine construction, or hazardous thermal equipment specifications.

## 14. Connections to Related Disciplines

- **Physics:** Generalizes `physics.mechanics.energy-conservation` and relies on `physics.measurement.si-units` [@bipm2026si].
- **Chemistry, Materials & Energy (Future Links):** Underpins chemical equilibrium, phase diagrams, thermal properties of solids, and conceptual energy-conversion efficiency.

## 15. Citation Keys Referenced

`[@bipm2026si]`, `[@newell2019nist330]`, `[@mohr2025codata2022]`, `[@cengel2019thermodynamics]`, `[@moran2018thermodynamics]`, `[@lambert2002entropy]`, `[@openstax2016vol2]`.

## 16. Summary

Thermodynamics governs macroscopic energy conservation ($\Delta U = Q - W$) and process directionality ($\Delta S_{\text{universe}} \ge 0$) across well-defined system boundaries in coherent SI units. Rigorous separation of state properties from path transfers, absolute kelvin scaling, and energy-dispersal entropy reasoning establish the theoretical limits of thermal systems.
