# Jitterbug–Aquarius Q6 coupled RL bridge

**Status:** conditional numerical research model; not a calibrated electromagnetic device.

## Purpose

This note connects the finite-source flux histories on the eight actual Jitterbug triangular panels (PR #855) to the Q6 loop-current network with resistance and mutual inductance (PR #844). It does not identify a Jitterbug panel with a physical coil. Instead, it makes the missing panel-to-loop map explicit and testable.

## Geometry-to-circuit interface

The geometry audit supplies interval EMFs for each panel,
[
\mathcal E^{\rm motion}_{j,k},\qquad
\mathcal E^{\rm source}_{j,k},\qquad
\mathcal E_{j,k}=\mathcal E^{\rm motion}_{j,k}+\mathcal E^{\rm source}_{j,k}.
]
These arise from the finite-source Biot–Savart field integrated over the actual triangular surfaces. The symmetric endpoint decomposition is inherited from #855.

For selected Q6 faces \(F\), define the loop-edge map
[
C=D_1[F,:]^T,\qquad i=C I.
]
Then \(D_0^T C=0\), so the edge current satisfies KCL. The reduced operators are
[
M=C^TLC,\qquad A=C^TRC,
]
where the edge resistance \(R\) is positive diagonal and edge inductance \(L\) is symmetric positive semidefinite, including mutual terms.

A declared panel-to-loop matrix \(P\) maps panel EMFs to loop EMFs:
[
E_{\rm loop,k}=P^T E_{\rm panel,k}.
]
The implementation stores panel EMFs as row vectors and therefore applies the equivalent right multiplication by \(P\). The default 8×8 identity is only an algebraic benchmark. It is not inferred from panel geometry, wire routing, coil turns, polarity, or Q6 face geometry.

## Time-domain coupled RL system

The network equation is
[
M\dot I + A I=E_{\rm loop}(t).
]
On each possibly nonuniform time interval, the implicit trapezoidal update is
[
\left(\frac{M}{\Delta t}+\frac A2\right)I_{k+1}
=
\left(\frac{M}{\Delta t}-\frac A2\right)I_k+E_{\rm loop,k}.
]
The forcing is the interval-average EMF supplied by the geometry model. The same linear solver is run for the total, panel-motion and source-time components; their currents must superpose.

## Discrete energy identity

With \(I_{k+1/2}=(I_{k+1}+I_k)/2\), the update implies
[
\sum_k\Delta t_k I_{k+1/2}^T E_k
=
\Delta\left(\frac12 I^TMI\right)
+
\sum_k\Delta t_k I_{k+1/2}^T A I_{k+1/2}.
]
The tests check this source-work = magnetic-energy change + Joule dissipation identity, KCL, and linear superposition. This is a discrete identity for the declared RL network, not evidence of net energy gain.

## Reproducible audit

Run:
```bash
python -m audits.jitterbug_aquarius_q6_coupling --output /tmp/jitterbug_aquarius_q6_coupling.json
python -m unittest discover -s tests -p 'test_jitterbug_aquarius_q6_coupling.py' -v
```

The audit uses a prescribed circular filament source, constant pseudo-arclength speed, synthetic positive edge resistances, and a synthetic reciprocal PSD inductance matrix. The chosen eight Q6 face boundaries and identity panel map are explicitly declared benchmark coordinates.

## What is and is not established

- **Inherited from #855:** discrete geometry of the sampled triangular panels, polygonal Biot–Savart and quadrature approximations, and numerical sensitivity study.
- **Exact algebraic property:** \(D_0^TD_1[F,:]^T=0\) for the Q6 chain complex.
- **Numerically tested here:** trapezoidal RL solve, KCL, energy balance, and linear superposition of the two EMF contributions.
- **Not established:** physical panel-to-coil construction, winding polarity/turns, real R/L values, field reaction/back-action, stator/actuator energy closure, continuous-time convergence of the coupled model, or experimental voltage/power.

The next physically meaningful step is to replace \(P\), \(R\), and \(L\) with a winding layout and field/circuit parameters derived from a specified apparatus, then include the source circuit and mechanical actuator in the energy balance.
