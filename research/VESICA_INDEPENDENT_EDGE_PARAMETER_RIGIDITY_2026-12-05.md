# Independent edge-split rigidity audit for the Stachel M_O construction

**Date:** 5 December 2026  
**Status:** numerical local-rank result in a restricted 12-parameter geometric ansatz.

## 1. Question

The full hinge Jacobian supports one internal degree of freedom at sampled configurations. To test whether the one-parameter Stachel reconstruction merely imposed symmetry by hand, this audit relaxes the common split parameter: each of the 12 octahedron edges receives its own independent parameter.

The eight triangular face panels are still required to be rigid, congruent equilateral panels. This gives 24 squared side lengths. Eliminating their common side-length scale leaves 23 scalar equality constraints.

## 2. Result

At each of five symmetric branch samples
[
tinleft{0.25,rac{3-sqrt5}{2},0.5,
rac{sqrt5-1}{2},0.75ight},
]
the finite-difference constraint Jacobian has shape (23	imes12), rank 11, and nullity 1. Its normalized kernel vector agrees with
[
rac1{sqrt{12}}(1,1,ldots,1),
]
to within (2	imes10^{-6}). Thus the only infinitesimal edge-split variation in this ansatz that preserves all panel side equalities is the uniform variation already parameterized by Stachel's common (t).

The audit does not use the 20-body joint Jacobian to obtain this rank; it independently tests the restricted geometric parameterization.

## 3. Meaning for the holonomy programme

This closes one possible loophole: allowing the 12 edge split parameters to vary independently does not produce a second infinitesimal configuration direction while preserving the rigid equilateral-panel geometry in this ansatz.

It does **not** prove that the complete mechanism has no other flex outside this ansatz. Nor does it rule out an independently actuated external control, alternate assembly modes, or a larger configuration space with additional physical components. The result therefore strengthens, but does not globalize, the one-dimensional branch boundary established in the full hinge-Jacobian audit.

## 4. Reproducibility

```bash
python scripts/audit_vesica_independent_edge_parameter_rigidity.py
python -m pytest -q tests/test_vesica_independent_edge_parameter_rigidity.py
```

The dedicated GitHub Actions workflow runs both commands.

**Epistemic status:** NUMERICALLY VERIFIED LOCAL RIGID-PANEL CONSTRAINT RANK AT FIVE SYMMETRIC CONFIGURATIONS; ONE UNIFORM TANGENT IN THE 12-PARAMETER EDGE-SPLIT ANSATZ; NOT A GLOBAL MOBILITY PROOF OR FULL JOINT-CLOSURE THEOREM.
