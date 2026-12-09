# Finite kinematic transport and the curvature obstruction on HEUREKA M_O

**Date:** 3 December 2026  
**Status:** finite pose reconstruction numerically audited; curvature not inferred.

## 1. Integrating the mechanically reconstructed twist

The previous audit extracts the unique non-rigid tangent of Stachel's 20-body, 24-revolute-joint M_O branch. This follow-up integrates all 20 body twists over t in [0.25, 0.75] using a Lie-midpoint update:

\[
R_{k+1}=\exp\!\left(h[\omega(t_{k+1/2})]_\times\right)R_k,
\qquad
o_{k+1}=o_k+h v(t_{k+1/2}).
\]

The initial pose is taken from the analytical Stachel reconstruction. The integrated poses are compared with the analytical endpoint poses at 32, 64, and 128 steps. The angular velocity is spatial/world-frame angular velocity, consistent with \(\dot R=[\omega]_\times R\). All derivatives are with respect to the branch parameter t, not physical time.

## 2. Panel-adjacency frame cocycle

The eight triangular panels form a graph with 12 adjacency edges. For each directed adjacency a→b define the frame transition

\[
U_{ab}(t)=R_b(t)R_a(t)^T.
\]

For any closed graph cycle a→b→c→d→a, the product is

\[
U_{da}U_{cd}U_{bc}U_{ab}=I.
\]

This is an exact telescoping identity because all transitions are built from one globally assigned set of panel frames. The numerical loop residual checks implementation consistency. It is **not** a measurement of mechanical/configuration-space holonomy and does not imply that physical curvature vanishes.

## 3. Important geometric obstruction

After quotienting global SE(3), the audited M_O mechanism has one internal degree of freedom. Its regular branch is therefore one-dimensional. If a Cartan or principal connection is defined on a larger configuration space, its curvature is a two-form; the pullback of any two-form to a one-dimensional branch is identically zero:

\[
\iota_{M_O}^{*}\Omega=0,
\qquad \dim M_O=1.
\]

Thus M_O alone cannot reveal a nonzero curvature component, even if its finite body transport is reconstructed perfectly. A meaningful curvature test requires at least a two-dimensional family of admissible configurations (or a larger configuration/base space with two independent tangent directions), together with a specified connection and a nontrivial closed loop in that base. The graph cycles of panel adjacency are not substitutes for such loops.

## 4. Reproducibility

Run `python scripts/audit_vesica_jitterbug_finite_transport.py`. Regression tests are in `tests/test_vesica_jitterbug_finite_transport.py`. The CI workflow runs the integration and frame-cocycle checks.

## 5. Epistemic status

**NUMERICALLY VERIFIED:** integration of the reconstructed twist field against analytical endpoint poses at three resolutions; identity of panel-frame graph cocycles at three configurations.

**EXACT ALGEBRAIC OBSERVATION:** the pullback of a curvature two-form to a one-dimensional branch vanishes.

**OPEN:** construction of a two-dimensional admissible configuration family; derivation of a finite mechanical connection on that family; nontrivial configuration-space holonomy and curvature; continuum/physical interpretation.
