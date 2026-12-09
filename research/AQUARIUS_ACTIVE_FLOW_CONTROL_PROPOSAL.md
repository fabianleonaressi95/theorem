# Aquarius active-flow-control proposal: sustaining an ellipsoidal vortex under no-slip conditions

**Status:** research proposal / falsifiable experimental-computational programme.  
**Version:** 0.2 — 3 December 2026.  
**Scope:** active flow control for the ellipsoidal vortex family used in Aquarius A1–A5.  
**Epistemic rule:** reported analytical identities, numerical outputs, proposed models, and future validation results are kept in separate categories. No experimental result or validated controller is claimed.

## 1. Executive summary

This proposal asks whether an ellipsoidal recirculating flow resembling the Aquarius interior field can be maintained in a *stationary, rigid, no-slip vessel* by supplying controlled mechanical power at the boundary or through distributed actuators.

The objective is not to abolish viscosity or to obtain a passive, zero-dissipation circulation. For a Newtonian fluid with μ>0, non-rigid strain produces viscous dissipation. A stationary no-slip vessel also requires the velocity to vanish at the wall. The ideal Aquarius field has non-zero tangential velocity at the ellipsoid boundary, so it is not itself a solution of that fixed-wall boundary-value problem. The physically meaningful question is whether a controller can:
1. create a near-wall velocity field satisfying no-slip;
2. replenish the energy and angular momentum lost to viscous stresses;
3. keep a specified bulk circulation or vortex-shape observable within tolerance;
4. do so with a measured, finite actuation-power cost;
5. outperform passive and simple forcing baselines on a predeclared metric.

The primary deliverable is a validated operating envelope, not a claim of drag-free flow. The controller will be compared against (i) unforced spin-down, (ii) steady moving-wall/rotating-wall forcing, (iii) open-loop oscillatory forcing, and (iv) closed-loop actuation using velocity and torque feedback.

A second objective is to determine whether the Exact State Contraction (A0) and the earlier discrete/combinatorial papers can contribute a rigorous reduced-observation and controller-state architecture. They may help compress *observables* and certify an observation-relative quotient. They do not, without a physical embedding and validation, imply Navier–Stokes closure, lower dissipation, or an energy-saving controller.

## 2. Research questions and hypotheses

### RQ1 — Boundary compatibility

Can the bulk Aquarius target field be matched away from the wall while a resolved boundary layer enforces no-slip?

- **H1 (boundary-layer matching):** for a specified Reynolds-number range, a controlled solution exists whose bulk velocity error outside a measured boundary layer is smaller than the passive spin-down and unforced mismatch, while the wall trace remains zero.
- **Falsifier:** no converged solution satisfies both the no-slip trace and the predeclared bulk-error tolerance, or the required boundary-layer gradients become unresolved / energetically prohibitive.

### RQ2 — Active maintenance

Can boundary or distributed actuation maintain circulation more efficiently than a simple constant-speed rotating-wall baseline?

- **H2 (control benefit):** feedback control reduces the time-averaged target-circulation error at a fixed actuation-power budget, or reduces actuation power at a fixed circulation-error tolerance, relative to the baseline.
- **Falsifier:** no statistically significant improvement on held-out operating conditions, or apparent benefit disappears when all actuator, pump, and controller power is included.

### RQ3 — Reduced-order observation and control

Can a low-dimensional state retain the observables needed for feedback without losing relevant flow information?

- **H3 (observable sufficiency):** a reduced state built from circulation, selected velocity modes, wall shear/torque, and pressure sensors predicts the control-relevant observables within a preregistered error bound on held-out trajectories.
- **Falsifier:** two physical states mapped to the same reduced state have materially different future control-relevant outputs under the same admissible input (an observation-relative contraction failure).

### RQ4 — Discrete geometry as a computational layer

Can a Q6/DEC-derived reduced representation improve the organisation or compression of the measured state after a physical embedding is explicitly specified?

- **H4 (Q6 added value):** a Q6-based feature or operator improves held-out prediction/control over matched POD, Fourier, and generic graph baselines, with stability under relabelling and coordinate perturbations.
- **Falsifier:** no reproducible improvement, or performance depends on arbitrary Q6 labels / an unvalidated map from six-dimensional combinatorics to three-dimensional physical space.

## 3. Physical model and boundary conditions

### 3.1 Governing equations

For an incompressible Newtonian fluid in a domain Ω(t), use

\[
\rho\left(\partial_t\mathbf u+(\mathbf u\cdot\nabla)\mathbf u\right)
=\nabla\cdot\boldsymbol\sigma+\mathbf f_{\rm vol},
\qquad \nabla\cdot\mathbf u=0,
\]

\[
\boldsymbol\sigma=-p\mathbf I+2\mu\mathbf D,
\qquad
\mathbf D=\tfrac12(\nabla\mathbf u+\nabla\mathbf u^T).
\]

For constant μ, the local viscous dissipation density is

\[
\Phi=2\mu\,\mathbf D:\mathbf D\geq0.
\]

The initial geometry is the ellipsoid

\[
\Omega=\left\{(x,y,z):
\frac{x^2+y^2}{R^2}+\frac{z^2}{H^2}\leq1\right\},
\qquad \eta=H/R.
\]

The Aquarius velocity field is used as a *bulk target* \(\mathbf u_{\rm tar}\), not imposed unchanged on a stationary solid boundary. The computational domain and all boundary conditions must be explicit.

### 3.2 No-slip and actuator boundary conditions

For a fixed impermeable wall:

\[
\mathbf u|_{\partial\Omega}=\mathbf0.
\]

For a moving wall:

\[
\mathbf u|_{\partial\Omega}=\mathbf U_w(\mathbf x,t),
\]

where \(\mathbf U_w\) is the measured wall velocity, with no penetration relative to the moving wall. For a stationary wall with synthetic jets or slots, impose a measured normal/tangential actuation profile on the actuator apertures and no-slip on the remaining wall; net injected mass flux must be zero over a cycle unless a separately modelled inlet/outlet is present.

These are distinct physical configurations and must not be conflated. A moving-wall experiment supplies mechanical work at the wall. A fixed-wall synthetic-jet experiment supplies work through the actuator/pump and its fluid boundary condition.

### 3.3 Energy identity and accounting

For a fixed control volume with impermeable stationary boundary and no body-force work at the wall, the kinetic-energy balance is

\[
\frac{d}{dt}\int_\Omega\frac12\rho|\mathbf u|^2\,dV
=
-\int_\Omega2\mu\mathbf D:\mathbf D\,dV
+\int_\Omega\mathbf u\cdot\mathbf f_{\rm vol}\,dV,
\]

subject to the usual incompressible Navier–Stokes assumptions and with any inlet/outlet fluxes added explicitly.

For a moving boundary, the mechanical power transferred through the boundary is the traction power

\[
P_{\rm wall}(t)=
\int_{\partial\Omega(t)}
\mathbf U_w\cdot(\boldsymbol\sigma\mathbf n)\,dA
\]

(with sign fixed by the chosen outward-normal / fluid-on-wall convention). The experimental report must state that convention and independently compare torque times angular speed with integrated traction power.

**Important correction to a common shorthand:** for a stationary no-slip wall, the fluid velocity at the wall is zero. Therefore \(\int_{\partial\Omega}\boldsymbol\tau_w\cdot\mathbf u_{\rm wall}\,dA=0\) for that fixed wall. The large near-wall loss is viscous dissipation *within the boundary layer*, not non-zero mechanical work at a stationary wall. An estimate of the form \(\int \tau_w u_{\rm slip}\,dA\) may be used as a boundary-layer scaling proxy only if \(u_{\rm slip}\) means the outer-edge velocity and the matching derivation is supplied; it must not be labelled exact wall power.

The full net power ledger is

\[
P_{\rm net}=P_{\rm wall}+P_{\rm jets}+P_{\rm pumps}
+P_{\rm electronics}+P_{\rm thermal\;management},
\]

with each term measured or bounded. The target is not merely low fluid dissipation: it is favourable performance after actuator and ancillary costs are counted.

### 3.4 Exact symbolic audit of the supplied interior field

A reproducible SymPy audit has been added at `research/audits/audit_aquarius_ellipsoid_kinematics.py`. The symbolic derivation confirms, for the supplied velocity field:

- \(\nabla\cdot\mathbf u=0\) exactly;
- the listed symmetric strain tensor \(\mathbf D\) exactly;
- the rigid azimuthal swirl contributes zero symmetric strain;
- \(2\mu\mathbf D:\mathbf D\) equals the supplied local dissipation polynomial;
- integration over the ellipsoid gives \(\frac{8\pi\mu U^2R}{15\eta^3}(16\eta^4-2\eta^2+1)\);
- the meridional and swirl kinetic-energy integrals equal the supplied expressions;
- the normal velocity on the ellipsoid is zero: if \(F=x^2/R^2+y^2/R^2+z^2/H^2-1\), then \(\mathbf u\cdot\nabla F=-2UzF/H^2\), which vanishes on \(F=0\).

This is a useful refinement of the boundary critique: the ideal field is **impermeable/tangential at the ellipsoid**, not a field that penetrates the wall. It nevertheless has a non-zero tangential trace at generic boundary points and therefore violates stationary-wall no-slip. The symbolic audit verifies the *interior analytic identities*; it does not solve the no-slip Navier–Stokes problem, derive the boundary-layer spin-down, or reproduce the reported time histories.

## 4. Audit of the supplied spin-down estimates

The numerical values in the supplied report are treated as **reported preliminary outputs**, not independently reproduced results. Before they become proposal baselines, the following must be fixed and archived:

1. Exact definition and units of \(\omega\), including whether it is dimensionless and how it relates to angular velocity.
2. The exact expression for \(\Omega_{\rm eff}\) used in \(\delta=\sqrt{\nu/\Omega_{\rm eff}}\).
3. The derivation and domain of validity of the boundary-layer approximation, including curvature, local rotation, end effects and possible Ekman-type layers.
4. The ODE/PDE actually integrated to produce \(t_{50}\), \(t_{90}\), and cumulative turns. An initial dissipation rate and initial energy alone do not determine those times.
5. The operational definition of “90% extinction” (90% energy lost, 90% amplitude lost, or 10% residual).
6. The definition of a “turn” for a three-dimensional recirculation field and the threshold used to define practical arrest. A dissipative solution generally approaches rest asymptotically; “arrest” must be a stated threshold, not an assumed finite-time stop.
7. Mesh/time-step convergence and uncertainty for the wall-layer gradients and integrated dissipation.

For the stated water case \(R=H=0.01\,\mathrm m\), \(U_0=0.05\,\mathrm{m\,s^{-1}}\), \(\nu\approx10^{-6}\,\mathrm{m^2\,s^{-1}}\):

\[
\mathrm{Re}=\frac{U_0R}{\nu}\approx500,
\qquad
t_{\rm adv}=R/U_0\approx0.20\,\mathrm s,
\qquad
t_{\nu}=R^2/\nu\approx100\,\mathrm s.
\]

These are scale estimates, not evidence that the actual flow is laminar, axisymmetric, or governed by a single spin-down time. The proposed programme begins with a stability and transition check at the actual geometry and forcing.

### 4.1 Landauer comparison: keep it dimensionally and conceptually separate

A power in watts cannot be compared directly with \(k_BT\ln2\), which is an energy per logically erased bit. A valid comparison would require a specified number of logically irreversible bit erasures and a matched energy interval. Viscous dissipation is not itself a bit-erasure operation. Therefore the proposed flow-control paper will report fluid energy, actuator energy and computational energy separately; it will not use a raw “dissipation / Landauer limit” ratio as evidence for or against the thermodynamic cost of computation.

## 5. Control architectures to compare

### C0 — Passive spin-down (reference)

- Fixed rigid ellipsoid, no active forcing after initialisation.
- Measure circulation decay, velocity field, wall shear proxy, pressure and temperature.
- Establish uncertainty and repeatability.

### C1 — Steady moving-wall drive

- Rotating or segmented tangential wall actuation, initially with a simple constant-speed command.
- This is the cleanest positive control because the source of angular momentum and mechanical power is explicit.
- Compare a uniformly rotating shell with independently driven wall sectors only if the latter can be instrumented and balanced.

### C2 — Open-loop oscillatory boundary forcing

- Prescribed sinusoidal or multi-harmonic wall motion / tangential forcing.
- Sweep frequency and amplitude around measured flow timescales.
- Test whether periodic forcing improves mixing or bulk circulation retention at a lower mean power than steady drive. No benefit is presumed.

### C3 — Distributed synthetic-jet control

- Zero-net-mass-flux jets or paired blowing/suction slots at selected boundary locations.
- Characterise each actuator's momentum coefficient, frequency, phase and electrical/pneumatic input power.
- Use only after the C1 moving-wall benchmark is established; otherwise actuator complexity obscures the baseline.

### C4 — Closed-loop feedback

- Inputs: wall-sector speed/phase, jet amplitude/frequency/phase, or a constrained combination.
- Measurements: time-resolved PIV or equivalent velocity field, wall torque, pressure, temperature and actuator state.
- Controller candidates: PI/PID for initial stabilisation; low-order model predictive control (MPC) after a validated reduced model exists.
- Safety constraints: maximum wall speed, acceleration, pressure, temperature rise, actuator power and cavitation margin.

Magnetic forcing is **not** the default actuator for ordinary water. It would require an explicitly justified conducting, magnetically susceptible, or particle-loaded working fluid and a separate electromagnetic energy/momentum model. The first experimental phase should use mechanically measurable actuation.

## 6. Objective function and success criteria

Define a target bulk region \(\Omega_b\) excluding a boundary layer of measured thickness \(\delta_{\rm meas}\). Define a circulation observable \(\Gamma(t)\) on a predeclared closed curve or a volume-integrated vorticity observable. Do not choose the curve after seeing the results.

A candidate control objective is

\[
J=\int_0^T\left[
w_u\frac{\|\mathbf u-\mathbf u_{\rm tar}\|^2_{L^2(\Omega_b)}}{U_0^2|\Omega_b|}
+w_\Gamma\frac{(\Gamma-\Gamma_{\rm tar})^2}{\Gamma_{\rm tar}^2+\epsilon}
+w_P\frac{P_{\rm act}}{P_{\rm ref}}
+w_s\,\mathcal R_{\rm safety}
\right]dt.
\]

Weights and normalisations must be fixed before the final test set. \(P_{\rm act}\) includes the complete actuator chain, not just fluid-side work. Report Pareto curves rather than a single tuned score.

Primary outcomes:

- circulation tracking error and its confidence interval;
- bulk target-field error outside the resolved boundary layer;
- total actuation energy \(E_{\rm act}=\int_0^T P_{\rm act}dt\);
- viscous dissipation \(E_{\rm visc}=\int_0^T\int_\Omega2\mu D:D\,dVdt\);
- energy-balance closure residual;
- torque, wall-shear and pressure spectra;
- repeatability across independent runs.

A controller succeeds only if it meets the predeclared circulation/field tolerance and improves the chosen energy-performance trade-off against C1 or another specified baseline. “Vortex persists longer” alone is not sufficient.

## 7. Computational and experimental work plan

### WP1 — Reproduce and correct the baseline (Months 1–2)

- Re-derive the supplied velocity gradient, symmetric strain tensor, \(\Phi\), volume integral and kinetic energy independently; the exact symbolic identities are now recorded in §3.4 and the audit script.
- Verify incompressibility and the exact boundary trace of the target field.
- Implement unforced no-slip spin-down with a boundary-resolving solver.
- Run mesh, time-step and domain-geometry convergence studies.
- Archive equations, code revision, parameter file, solver tolerances and raw outputs.

**Deliverable D1:** reproducible baseline report with an explicit distinction between bulk analytic field, no-slip solution and boundary-layer estimate.

### WP2 — Establish actuator and power baselines (Months 2–4)

- Design a transparent ellipsoidal test vessel with torque-instrumented rotating wall or segmented mechanical drive.
- Calibrate torque, angular speed, electrical input, wall velocity, temperature and pressure.
- Compare C0 and C1; validate energy-balance closure.
- Use PIV to resolve the bulk and near-wall velocity field; document optical access and spatial resolution.

**Deliverable D2:** actuator calibration, uncertainty budget and C0/C1 benchmark dataset.

### WP3 — Identify reduced dynamics (Months 4–6)

- Build POD / balanced reduced-order baselines from training trajectories.
- Estimate circulation, dominant modes, wall torque and pressure observables.
- Test Markovian and memory-kernel models on held-out forcing sequences.
- Check observability: states indistinguishable under the proposed sensors must not be assumed dynamically equivalent.

**Deliverable D3:** validated reduced-order model and sensor/actuator observability report.

### WP4 — Active control experiments and simulation (Months 6–9)

- Test C2 oscillatory forcing and then C3 synthetic jets if instrumentation supports it.
- Develop C4 feedback with hard actuator/safety constraints.
- Compare open-loop and closed-loop performance at matched power and matched tracking error.
- Test robustness to viscosity/temperature variation and initial-condition variation.

**Deliverable D4:** controller comparison with held-out operating points and full power ledger.

### WP5 — Q6/A0 integration and independent validation (Months 9–11)

- Treat A0 as an observation-relative factorisation problem: determine which measured state variables can be contracted while preserving the selected outputs under the tested input class.
- Compare POD / conventional reduced models with any Q6-based feature map.
- A Q6 physical operator is admissible only after specifying the map from the Q6 complex to the physical domain, metric/Hodge matrices, units, boundary operators and refinement family.
- Require Q6 relabelling/permutation controls and matched graph baselines.
- Do not infer a 3D ellipsoid mesh directly from the 6D hypercube.

**Deliverable D5:** exact-versus-empirical contraction audit and Q6 added-value report.

### WP6 — Synthesis and publication (Months 11–12)

- Release the reproducible data, solver settings, control scripts and analysis.
- Publish the physical benchmark and controller results independently of speculative interpretations.
- State clearly which Aquarius claims are retained as analytic interior identities, which are corrected by boundary physics, and which remain unvalidated.

**Deliverable D6:** journal-ready manuscript and public reproducibility package.

## 8. How the 21-source corpus contributes — and where it does not

The supplied corpus inventory describes 21 files, 17 unique works and four exact duplicate pairs. That inventory is treated here as the user's current corpus audit; the underlying SHA-256 values and full texts have not been independently re-hashed in this proposal.

The useful methodological connection is **not** that all 17 works prove a fluid-control theorem. It is that they develop different ways to represent, contract, compose, and observe state. The proposed mapping is:

| Corpus family | Works in the supplied inventory | Potential role in this proposal | Limit |
|---|---|---|---|
| Observation-relative exact contraction | Paper 1 TAA; Paper 10 DefContr; Aquarius A0 | Formal language for an observation map and a quotient state preserving declared outputs | Does not establish Navier–Stokes closure or a physically sufficient state without testing |
| Two-sheet / cyclic geometry | Paper 2 Winding; Paper 17 AffineCyc | Candidate organisation of phase, parity and cyclic state variables | No automatic relation to vortex topology or boundary layers |
| Trit / carry / finite-state arithmetic | Paper 3 Unifier; Papers 4, 5, 7, 11, 12, 13 | Finite-state bookkeeping, exact state-count bounds and controller implementation ideas | Arithmetic state counts are not fluid degrees of freedom |
| Amplitude / recurrence / spectral response | Papers 14, 15, 16 | Candidate reduced response, damping and frequency-domain identification tools | A discrete recurrence spectrum is not a measured fluid impedance without a calibrated map |
| Sparse operators and composition tensors | Paper 18 Sparse; Papers 19–20 Tensor35 / Signed20 | Structured operator factorisation and compact composition of finite-state maps | Algebraic rank or product count does not imply low actuation energy or physical optimality |
| Aquarius fluid synthesis | Aquarius A1–A5, as described in the supplied report | Target interior field, analytical kinematics and initial spin-down hypothesis | Must be reconciled with no-slip, boundary layers, actuator work and measured dissipation |

### 8.1 Exact contraction as a control-observation contract

Let \(x(t)\) denote a high-dimensional physical state, \(u_c(t)\) a control input, \(\Phi_{u_c}\) the controlled evolution, and \(h(x)\) the vector of control-relevant observations. A candidate reduced state \(z=E(x)\) and decoder \(D\) are acceptable only if, for the declared initial-state and input class,

\[
h(\Phi_{u_c}(t,x))=
\bar h(\bar\Phi_{u_c}(t,E(x)))
\]

within an exact theorem (for a genuinely finite model) or a quantified error tolerance (for measured Navier–Stokes trajectories). This is an observation-relative condition. It is not enough that the reduced state reproduces a single snapshot or a fitted trajectory.

The project will distinguish:
- **exact finite-state contraction:** a theorem about a specified finite transition system;
- **empirical reduced-order adequacy:** a statistical statement over a declared dataset and input distribution;
- **physical model closure:** a separate claim requiring governing-equation and boundary-condition justification.

## 9. Data and reproducibility contract

Each run must record:

- geometry, wall roughness, surface treatment and dimensional tolerances;
- fluid identity, density, dynamic/kinematic viscosity and temperature;
- initial velocity field and initialisation procedure;
- boundary condition and actuator calibration;
- synchronized velocity, pressure, torque, angular speed and temperature data;
- raw and processed PIV data, masks and uncertainty;
- solver, mesh, time step, convergence tolerances and code commit;
- all power terms and sign conventions;
- preregistered exclusions, metrics, thresholds and statistical procedures.

No controller result is accepted if the fluid-side energy balance or the actuator power ledger fails its predeclared closure tolerance.

## 10. Risk register

| Risk | Consequence | Mitigation / decision rule |
|---|---|---|
| Boundary layer unresolved | False low dissipation and incorrect wall stress | Near-wall mesh/PIV refinement; reject unconverged estimates |
| Actuator power omitted | Artificial apparent efficiency | Measure electrical/pneumatic input and fluid-side work separately |
| Flow transitions or becomes three-dimensional | Invalid axisymmetric reduced model | 3D measurements/simulation; report stability envelope |
| Sensor set is not observable | Controller loses hidden flow modes | Observability tests and sensor augmentation |
| Q6 embedding is arbitrary | Spurious geometric claims | Compare conventional baselines; require explicit metric and refinement |
| Thermal drift changes viscosity | Biased spin-down/control comparison | Temperature control and viscosity calibration |
| Synthetic jets add net mass or momentum bias | Wrong physical boundary model | Zero-net-flux verification and actuator calibration |

## 11. Expected outcomes and decision gates

The project may yield one of three scientifically useful outcomes:

1. **Successful active maintenance:** a controller maintains the target bulk circulation with quantified positive input power and a favourable, reproducible energy-performance trade-off.
2. **Limited or uneconomic control:** circulation can be maintained, but the actuator power or complexity makes it inferior to simple moving-wall drive. This is still a valid negative result.
3. **Target-field incompatibility:** the desired Aquarius bulk profile cannot be sustained within the selected geometry, Reynolds range and actuator constraints. The target field or operating envelope must then be revised.

The project will not claim zero viscous dissipation, passive perpetual circulation, a Landauer-limited fluid computation, or a universal Q6 derivation of fluid mechanics.

## 12. Immediate next technical tasks

1. Recover the exact spin-down ODE/PDE and boundary-layer formula used for the reported \(t_{50}\), \(t_{90}\), \(\delta_0\) and turn counts.
2. Build a minimal 3D no-slip solver benchmark for the ellipsoid and verify energy-balance closure.
3. Define the mechanical actuator geometry and measure its input power.
4. Only after these steps, train and test the reduced-order / A0 / Q6 control layer.

**Decision:** proceed with a mechanically actuated, instrumented no-slip ellipsoid as the first physical baseline. Treat magnetic actuation and Q6-derived spatial discretisation as later extensions requiring their own physical justification.
