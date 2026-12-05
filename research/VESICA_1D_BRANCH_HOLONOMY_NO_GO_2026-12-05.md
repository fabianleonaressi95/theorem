# Dimensional obstruction to holonomy on the HEUREKA M_O branch

**Date:** 5 December 2026  
**Status:** numerical mobility audit at sampled configurations; geometric no-go conditional on a regular single-valued connection over the one-dimensional branch.

## 1. Why the two-parameter loop cannot be built from the present branch

The existing Stachel HEUREKA M_O reconstruction describes a 20-body, 24-revolute-joint mechanism. Its instantaneous constraint Jacobian has 120 body-twist coordinates and 120 scalar constraints. The expected special mobility is seven: six global SE(3) modes and one internal branch tangent.

The current Jacobian audit samples five points of the branch and checks the rank/nullity and the non-rigid tangent. This follow-up audit makes the dimensional requirement explicit: the sampled ranks must be 113 and nullities 7. After quotienting global rigid motions, the supported local configuration dimension is one.

This is not a two-dimensional configuration surface. A second coordinate cannot be introduced by relabeling the branch parameter or changing the frame gauge.

## 2. Geometric consequence

Let the regular configuration branch be an interval (I), and let (A=A_t(t),dt) be a smooth, single-valued connection one-form on it. Its curvature is

[
F=dA+Awedge A.
]

Since (I) is one-dimensional, every two-form on (I) vanishes, so

[
oxed{F|_I=0.}
]

Moreover, parallel transport on an interval depends only on the endpoints for a regular connection. A closed path in the interval therefore has identity holonomy. A path that moves forward and then retraces itself cancels its own transport; it does not measure a nontrivial curvature.

This statement concerns the pullback connection on the present one-dimensional branch. It does not rule out curvature in a larger configuration space that has not yet been constructed.

## 3. What is required to reopen the holonomy question

At least one additional, independently justified configuration direction is required. It could arise from:
- a mechanically admissible second internal degree of freedom;
- a rigorously defined configuration-space quotient or global branch identification, with its transition/gauge data;
- a separately specified external control family that changes the physical configuration rather than merely its parametrization.

The next construction must derive this extra direction from constraints or an explicit control model, then produce a closed loop whose initial and final physical configurations and fibre identification agree. Only then is it meaningful to compute path-ordered transport and test its conjugacy invariants. A nonzero small-loop area scaling would be needed to support a curvature interpretation.

## 4. Audit and limitations

Run:

```bash
python scripts/audit_vesica_1d_branch_holonomy_no_go.py
python -m pytest -q tests/test_vesica_1d_branch_holonomy_no_go.py
```

The audit imports the existing revolute-Jacobian reconstruction and checks rank 113/nullity 7 at its sampled configurations. CI reruns the audit and regression tests.

The rank result is numerical and sampled, not a global theorem over the entire branch. Singular configurations, branch-end identifications, multivalued frame data, or additional constraints/controls require separate treatment. The report does not claim physical-time dynamics, a finite-CAD mechanism, nontrivial holonomy, or Cartan curvature.

**Epistemic status:** NUMERICALLY SUPPORTED ONE INTERNAL DOF AT SAMPLED CONFIGURATIONS; ZERO PULLBACK TWO-FORM ON A REGULAR ONE-DIMENSIONAL BRANCH; NONTRIVIAL HOLONOMY OPEN PENDING ADDITIONAL CONFIGURATION STRUCTURE.
