# Stachel HEUREKA Case 3: rigid-body lift formulation

**Date:** 3 December 2026  
**Status:** FORMULATION READY; mechanism-level Case 3 mobility OPEN.  
**Parent:** spherical graph audit PR #723, head `996c9ea633c582ab690fb7307a091b9c84d41592`.

## 1. Purpose and epistemic boundary

The Case 3 spherical quotient has a locally two-dimensional configuration space after quotienting global rotations (see `VESICA_JITTERBUG_HEUREKA_STACHEL_CASE3_GRAPH_AUDIT_2026-12-03.md`). This does **not** establish a two-parameter motion of the HEUREKA polyhedron.

The mechanical question is a lifting problem:

> Does a Case 3 spherical-framework configuration arise from a compatible assignment of poses to the eight rigid triangular panels and twelve rigid DAP sectors, with all 24 revolute joints simultaneously satisfied?

This note fixes the correct nonlinear constraint formulation and the tests needed to answer that question. It deliberately does not invent the missing body-to-joint incidence or local attachment frames.

## 2. Body and joint model

Use 20 rigid bodies:
- (P_1,\ldots,P_8): the eight triangular panels (ternary links);
- (D_1,\ldots,D_{12}): the twelve DAP sectors (binary links).

Use 24 revolute joints. Each joint (k) connects an ordered pair of bodies (i(k),j(k)). Its geometry must be specified by:
- a local pivot point (c_{ik}\in\mathbb R^3) and local unit axis (u_{ik}\in S^2) on body (i);
- a local pivot point (c_{jk}\in\mathbb R^3) and local unit axis (u_{jk}\in S^2) on body (j);
- a consistent sign convention for the two axis directions.

The body incidence table and all local attachment frames are input data, not variables to infer from the spherical graph alone.

Represent body (i)'s pose by
[
T_i=(R_i,t_i)\in SE(3),\qquad R_i\in SO(3),\quad t_i\in\mathbb R^3.
]
A global rigid motion acts on every (T_i) simultaneously. Fix one panel pose, e.g. (T_{P_1}=I), to remove the six-dimensional global (SE(3)) gauge.

## 3. Five scalar constraints per revolute joint

For joint (k=(i,j)), the two world pivot points are
[
p_i=R_i c_{ik}+t_i,\qquad p_j=R_j c_{jk}+t_j.
]
Pivot coincidence contributes three scalar equations:
[
r^{\mathrm{pos}}_k=p_i-p_j=0\in\mathbb R^3.
]

The world axis directions are
[
a_i=R_i u_{ik},\qquad a_j=R_j u_{jk}.
]
Choose a (3\times2) matrix (E_{ik}\) whose columns form an orthonormal basis of the plane perpendicular to the local axis (u_{ik}). Axis alignment contributes two scalar equations:
[
r^{\mathrm{axis}}_k
=E_{ik}^{T}R_i^{T}R_j u_{jk}=0\in\mathbb R^2.
]
The sign of (u_{jk}) is chosen so that the aligned directions agree at the reference pose. Locally, these two equations impose the two independent components of axis alignment; the third component is redundant for unit vectors.

Thus
[
r_k(T)=
\begin{bmatrix}
R_i c_{ik}+t_i-R_j c_{jk}-t_j\\
E_{ik}^{T}R_i^{T}R_j u_{jk}
\end{bmatrix}\in\mathbb R^5,
\qquad r_k(T)=0.
]
This is a local five-constraint representation of a revolute pair: three pivot-coincidence constraints and two axis-direction constraints. Rotation about the common axis remains free.

Stacking all 24 joints gives
[
F(T)=\big(r_1(T),\ldots,r_{24}(T)\big)\in\mathbb R^{120}.
]
After fixing one body pose, the configuration variables have dimension (6(20-1)=114).

## 4. Jacobian test and comparison baseline

At a compatible configuration (T_*), compute the gauge-fixed Jacobian
[
J_{\mathrm{RB}}(T_*)=D F(T_*)\in\mathbb R^{120\times114}.
]

The generic count has 120 scalar constraints on 114 pose variables, so the assembly is overconstrained. The count alone proves neither rigidity nor mobility.

The relevant benchmark already recorded for the generic MT branch is:
- ungauged Jacobian rank: 113;
- ungauged nullity: 7 = six global (SE(3)) modes + one internal mode;
- equivalently, after fixing one body, rank 113 and nullity 1.

The Case 3 lift test must not reuse that rank as an assumed result. It must assemble and evaluate the Case 3 Jacobian at an actual compatible 20-body pose.

Interpretation after gauge fixing:
- nullity 0: infinitesimal rigidity at the tested regular configuration;
- nullity 1: one infinitesimal internal motion;
- nullity 2: two infinitesimal internal motions, still only a first-order candidate;
- larger nullity: inspect singular values, special configurations, and possible rank defects before interpreting.

Report singular values and rank thresholds, not only an integer rank.

## 5. The missing lift map

The spherical graph data consists of six quotient nodes and seven equal-angle bars. It does not specify:
1. which labelled panel normals or plane normals define each original knot (K_{ijk});
2. how the Case 3 identifications are represented in the labelled eight-panel assembly;
3. the 24 ordered body-pair incidences;
4. the local pivot points and axis directions on every panel and DAP sector;
5. the reference pose and the rigid dimensions of each DAP sector.

These data must be reconstructed from Stachel's full geometric construction (especially the joint definition and labelled diagrams) or from a dimensioned physical model. Do not assign arbitrary frames and call the result the HEUREKA mechanism.

Once the body/joint data are available, define a lift map
[
\Phi:\mathcal C_{\mathrm{RB}}\longrightarrow\mathcal C_{\mathrm{sph}},
]
from the rigid-body constraint set to the Case 3 spherical framework. The exact definition of \(\Phi\) must follow the actual geometric meaning of Stachel's spherical knots and bars; it must not be guessed from the quotient graph labels.

At a candidate pose, compare the image of the mechanical tangent kernel under (D\Phi) with the two-dimensional internal tangent space of the spherical graph. In particular, determine whether either or both graph directions lie in the image of mechanically admissible infinitesimal motions.

## 6. Required sequence of tests

### Stage A — exact kinematic data

Create a machine-readable table with 20 body IDs, 24 joint IDs, ordered body pairs, and local pivot/axis data. Add incidence and frame-consistency tests. Preserve units and source provenance for every dimension.

### Stage B — compatible reference pose

Construct at least one full rigid-body pose assignment (T_*) satisfying all 120 scalar equations to a declared tolerance. A graph-level configuration is not a substitute. Check all panel edge lengths, DAP dimensions, pivot coincidences, and axis alignment independently.

### Stage C — first-order mobility

Assemble the gauge-fixed (120\times114) Jacobian by analytic or automatic differentiation. Verify it against central finite differences on random tangent perturbations. Compute SVD and identify the nullspace with a documented tolerance sweep.

### Stage D — lift of the two graph directions

Compute a basis for the two-dimensional internal spherical tangent space from PR #723. Test whether each direction can be lifted by solving the linearized system
[
J_{\mathrm{RB}}\,\delta q=0,
\qquad D\Phi(\delta q)=v_{\mathrm{graph}}.
]
A least-squares residual is diagnostic only; report conditioning and compatibility residuals.

### Stage E — second-order compatibility

For every candidate internal null vector (v), solve
[
J_{\mathrm{RB}}\,a
=-D^2F(T_*)[v,v].
]
For a two-dimensional candidate space, also test mixed terms (D^2F[v_1,v_2]). Failure of the range condition is an obstruction to a finite motion, even when the first-order Jacobian has a nontrivial kernel.

### Stage F — finite continuation

Only after second-order compatibility, use pseudo-arclength continuation or a constrained nonlinear solver to trace a finite branch. Monitor all 120 residuals, panel congruence, DAP rigidity, joint-axis coincidence, and branch rank. Compare with the known (M_O) and (M_T) motions.

## 7. Falsifiable outcomes

| Outcome | Classification |
|---|---|
| A compatible Case 3 rigid-body pose is not found | OPEN; no mechanical mobility conclusion |
| A compatible pose exists and gauge-fixed Jacobian nullity is 0 | NUMERICALLY RIGID at that pose; not a global proof |
| Nullity 1 or 2, but second-order compatibility fails | Infinitesimal candidate obstructed; no finite flex established |
| Nullity 2 and second-order tests pass | Candidate two-parameter mechanism; continuation still required |
| A two-parameter finite branch is continued with residual and rigidity controls | NUMERICALLY VERIFIED finite Case 3 mechanism motion |
| Exact symbolic proof of a finite branch or obstruction | PROVED, subject to stated hypotheses |

## 8. Current conclusion

**NUMERICALLY VERIFIED:** the Case 3 spherical graph has two internal local degrees of freedom.

**FORMULATED, NOT COMPUTED:** the full rigid-body constraint system for the 20-body / 24-revolute assembly.

**OPEN:** the Case 3 lift, mechanical Jacobian rank, second-order compatibility, and finite mechanism continuation.

Stachel's observation that no corresponding Case 3 motion of the HEUREKA polyhedron had been found remains the correct mechanical status. The graph result does not overturn it.
