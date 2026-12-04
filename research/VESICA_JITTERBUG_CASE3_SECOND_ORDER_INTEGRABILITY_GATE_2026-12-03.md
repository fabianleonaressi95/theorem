> **Superseded status (2026-12-03, after merged PR #756):** The prerequisite stated below (“nonlinear closure map not yet defined”) was subsequently met by `scripts/audit_vesica_jitterbug_case3_second_order.py`. PR #756 reconstructed the 20-body / 24-revolute ideal DAP mechanism from the Stachel axis geometry, built the nonlinear 120-residual closure map, reconciled its Jacobian against the legacy tangent matrix, and found a stable nonzero left-null Hessian projection. The resulting local second-order obstruction is recorded in `research/VESICA_JITTERBUG_CASE3_SECOND_ORDER_OBSTRUCTION_2026-12-03.md`. This does **not** contradict the separate point-joint eight-panel model in PR #703, whose 36×48 constraint Jacobian has full row rank and whose local constraint set is a 12-manifold (six internal dimensions after quotienting SE(3)). These are different mechanical models: point-joint panels versus the Stachel HEUREKA binary-DAP revolute linkage. Do not mix their mobility conclusions.

# Case-3 second-order integrability: required nonlinear closure data

**Date:** 3 December 2026  
**Baseline:** `main` at `0e466133b4edac8f7e97e029af8876e396b0ae8e` (merged PR #754)  
**Status:** second-order compatibility criterion derived; numerical obstruction **not evaluated** because the current lift audit does not define a complete nonlinear 20-body constraint map.
**Historical status at initial drafting:** second-order compatibility criterion derived; the nonlinear 20-body constraint map was then incomplete. See the superseding status note above for the result after PR #756.

## 1. Why the next calculation is not yet determined

PR #754 establishes a singular static incidence/metric lift and a numerical (120\times120) instantaneous matrix with one internal null direction after removing the six rigid-body modes. That is a first-order statement.

A second-order test needs more than a matrix (J(q_0)). It needs a differentiable nonlinear closure map
\[
F:SE(3)^{20}\longrightarrow\mathbb R^{120},\qquad F(q_0)=0,
\]
whose derivative at the candidate is the audited Jacobian:
\[
DF(q_0)=J(q_0).
\]
The current implementation assembles the 5-row linearized block for each of the 24 revolute connections from world-space points, world-space axes, and body origins. It does **not** store the local attachment transforms/axis vectors needed to evaluate all 120 nonlinear closure residuals away from (q_0). In particular, a DAP body has two incident panel connections, and the two local revolute-axis frames on that DAP body must be specified independently. They cannot be inferred merely by reusing the two panel normals as world-space directions.

Therefore (D^2F(q_0)[v,v]) is not currently computable from the committed data without introducing additional mechanical assumptions. A finite-difference Hessian based only on the present (J) would be fabricated, not an audit.

## 2. Exact second-order compatibility criterion

Let (v\ne0) be the internal instantaneous tangent, with
\[
Jv=0,
\]
after fixing an (SE(3)) gauge. A twice differentiable path
\[
q(t)=q_0+t v+\tfrac12t^2a+o(t^2)
\]
satisfying (F(q(t))=0) must obey
\[
J a + H[v,v]=0,\qquad H[v,v]:=D^2F(q_0)[v,v].
\]
Let the columns of (Y) span the left nullspace (ker J^T). The necessary second-order solvability condition is
\[
Y^T H[v,v]=0.
\]
If this projection is nonzero, the instantaneous tangent is obstructed at second order. If it vanishes, an acceleration (a) may be found (up to \\(\ker J\\)); this is still only a second-order compatibility result, not a proof of finite motion or convergence.

The test must be performed on the gauge-fixed system or with the six exact rigid-motion modes explicitly separated. Numerical rank and left-nullspace tolerances must be reported, with stability checks under rescaling and precision changes.

## 3. Nonlinear revolute-joint residuals to implement

For each revolute connection (j) between bodies (b,c), define local attachment points (r_{b,j},r_{c,j}\in\mathbb R^3), local unit axis vectors (u_{b,j},u_{c,j}\in\mathbb R^3), and world poses ((R_b,p_b),(R_c,p_c)\in SE(3)).

The closure residual consists of:

**Point coincidence (3 components)**
\[
g_j(q)=p_b+R_b r_{b,j}-p_c-R_c r_{c,j}=0.
\]

**Axis collinearity (2 independent components)**

Set (a_b=R_bu_{b,j}), (a_c=R_cu_{c,j}). Choose a smooth local orthonormal basis (B_j(q)\in\mathbb R^{2\times3}) for the plane perpendicular to the reference axis at (q_0), and use
\[
h_j(q)=B_j(q_0)(a_b\times a_c)=0.
\]
At a valid aligned configuration this gives two independent scalar constraints. The basis is fixed at (q_0) for the local derivative calculation; the cross-product residual avoids introducing an arbitrary sign choice for the axes.

Stacking ((g_j,h_j)) over 24 joints gives 120 scalar residuals. The implementation must verify (F(q_0)\approx0) and that its analytic or automatic-differentiation Jacobian has the same row space and rank as the current (J) before calculating any Hessian.

## 4. Required mechanical data before numerical evaluation

For each of the 24 panel–DAP connections, the model must provide:

1. The identity of the panel body and DAP body.
2. The panel-local attachment point (r_{b,j}).
3. The DAP-local attachment point (r_{c,j}).
4. The panel-local revolute axis (u_{b,j}).
5. The DAP-local revolute axis (u_{c,j}).
6. A consistent initial body pose for all 20 bodies.
7. A declaration of whether the two axes attached to a given DAP body are independent local axes, coaxial, or constrained by an additional rigid-sector geometry.

The six items are not optional numerical tuning parameters: they define the actual nonlinear mechanism. If the physical DAP construction supplies additional fixed sector angles or offsets, those belong in the body geometry and must be represented explicitly.

## 5. Acceptance gates for the follow-up implementation

- **G0 — pose reconstruction:** all 20 body poses and 24 pairs of local joint frames are explicit and reproduce the static candidate.
- **G1 — closure:** all 120 residual components vanish to a stated tolerance.
- **G2 — Jacobian reconciliation:** (DF(q_0)) agrees with the existing instantaneous constraint row space; report singular values and gauge modes.
- **G3 — tangent:** recover the one-dimensional internal tangent after quotienting (SE(3)), and compare it with the PR #754 tangent.
- **G4 — second order:** compute (H[v,v]), project onto (ker J^T), and report the norm and tolerance sensitivity of (Y^TH[v,v]).
- **G5 — interpretation:** nonzero obstruction means this tangent is not second-order integrable for the specified model; zero obstruction means only that the second-order necessary condition passes.
- **G6 — continuation:** only after G0–G5, attempt predictor-corrector/pseudo-arclength continuation and monitor all 12 physical joints, identified-normal pairs, and the three coincident joint-centre pairs.

## 6. Current conclusion

The only justified result remains the PR #754 first-order diagnosis: one internal instantaneous direction exists in the assembled linearized model, but it breaks the Case-3 normal identifications at the singular candidate. No second-order integrability result is available yet. The correct next action is to complete and validate the local revolute-frame data, not to manufacture a Hessian from the existing Jacobian.

This note deliberately records a **computational prerequisite**, not a negative second-order result and not a proof that the singular static lift is isolated.
