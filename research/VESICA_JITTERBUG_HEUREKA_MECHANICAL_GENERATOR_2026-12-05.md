# HEUREKA hinge-derived panel-spin generator on the M_O branch

**Date:** 5 December 2026  
**Status:** exact kinematic identity from the ideal revolute constraints; numerically audited on five configurations. This is an instantaneous generator per unit branch parameter, not a finite connection.

## 1. Mechanical derivation

At one binary DAP sector, two panels \(a,b\) are revolutely attached to the same rigid DAP body \(d\). Let \(u_a,u_b\) be the two oriented unit hinge axes, and let \(\dot\alpha_a,\dot\alpha_b\) be the signed hinge rates extracted from the non-rigid tangent of the 20-body/24-hinge Jacobian.

The revolute constraints impose
\[
\omega_a-\omega_d=\dot\alpha_a u_a,\qquad
\omega_b-\omega_d=\dot\alpha_b u_b.
\]
Subtracting eliminates the unobservable common DAP angular velocity:
\[
\boxed{\Delta\omega_{ab}:=\omega_b-\omega_a
=\dot\alpha_bu_b-\dot\alpha_au_a.}
\]
This is invariant under adding the same global angular velocity to all bodies. It is the mechanically selected instantaneous relative panel spin. Its skew representation
\[
A_{ab}(t)=[\Delta\omega_{ab}(t)]_\times\in\mathfrak{so}(3)
\]
is the infinitesimal generator per unit Stachel branch parameter \(t\), not per unit physical time.

The point-velocity constraints remain necessary for the complete revolute model; they are checked by the upstream mechanical-transport audit.

## 2. Finite frame comparison

The analytical reconstruction also supplies proper panel frames \(R_a(t),R_b(t)\in SO(3)\). The pose-derived relative frame map
\[
F_{ab}(t)=R_b(t)R_a(t)^T
\]
maps the panel-a outward normal to the panel-b outward normal. The audit checks \(F_{ab}^TF_{ab}=I\), \(\det F_{ab}=1\), and \(F_{ab}n_a=n_b\).

This map is a finite comparison derived from the actual body poses at a configuration. It is not asserted to be a path-independent connection between configurations, and its products around a panel cycle cannot be interpreted as nontrivial curvature without a separately defined bundle, base-space path, and transport composition law.

## 3. Numerical protocol

Five points are checked:
\[
t\in\left\{0.25,\frac{3-\sqrt5}{2},0.5,\frac{\sqrt5-1}{2},0.75\right\}.
\]
The 24 rates are extracted with central-difference steps \(2\cdot10^{-6}\) and \(10^{-6}\). The audit verifies:
- 12 DAP sectors and 24 hinge rates;
- the identity \(\Delta\omega_{ab}=\dot\alpha_bu_b-\dot\alpha_au_a\);
- proper orthogonality and normal mapping of every pose-derived frame map;
- stability of the hinge rates under finite-difference refinement.

Run:
\`\`\`bash
python scripts/audit_vesica_jitterbug_mechanical_generator.py
python -m unittest tests.test_vesica_jitterbug_mechanical_generator -v
\`\`\`

## 4. Numerical results

The dedicated CI run (47542258948) completed successfully. Across the five sampled configurations, the maximum residuals were:

| Check | Maximum residual |
|---|---:|
| Hinge-derived generator identity | \(1.25\times10^{-10}\) |
| Panel-frame orthogonality | \(1.16\times10^{-15}\) |
| Panel-frame normal mapping | \(3.34\times10^{-16}\) |
| Hinge-rate change under \(2\times10^{-6}\to10^{-6}\) refinement | \(2.13\times10^{-10}\) |

All 12 DAP sectors were represented by 24 signed hinge rates. The CI regression suite passed all three tests.

## 5. Decision and epistemic limits

A successful run establishes the instantaneous mechanical generator on the ideal \(M_O\) branch, subject to numerical differentiation. It does **not** yet integrate \(A_{ab}(t)\) into a unique finite transporter: doing so requires a precise choice of frame trivialization and an ordered evolution equation. It also does not establish a connection over the full configuration space, a \(Q_6\) connection, nonzero holonomy/curvature, dynamics, physical time, or experimental realization.

**Epistemic status:** KINEMATIC_IDENTITY_DERIVED; NUMERICALLY_CHECKED_ON_FIVE_MO_SAMPLES; FINITE_CONNECTION_OPEN.
