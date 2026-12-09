# Case-3 exact equilateral-panel reduction

**Date:** 4 December 2026  
**Target:** issue #768; numerical baseline: merged PR #771  
**Status:** exact reformulation; no nonexistence theorem claimed.

## 1. What the current numerical result does and does not establish

PR #771 is merged (merge commit `ebf9ca2ae71fa7c59b07793b99bf90f7bc7ac896`). Its two joint-parameter roots satisfy the plane and metric equations to floating-point precision but have two pairs of coincident physical joints. Its anti-collapse multistart search found no accepted point. This is evidence, not a proof that all non-diagonal parameter values are infeasible.

## 2. Replace the 44-coordinate formulation by eight equilateral triangles

For each labelled panel (P\in\{K123,K124,K135,K145,K236,K246,K356,K456\}), let (n_P(\theta_C,\theta_D)\in S^2) be its prescribed unit normal. Choose any orthonormal frame (u_P,v_P\) of (n_P^\perp), with (u_P\times v_P=n_P).

The three physical joints incident to panel (P) must form an equilateral triangle of side one. Therefore there are a centre (c_P\in\mathbb R^3), a phase \(\phi_P\in\mathbb R/(2\pi\mathbb Z)\), and a labelling permutation \(\sigma_P\in S_3\) such that its three joint positions are exactly

\[
x_{P,k}=c_P+\frac1{\sqrt3}\left[
\cos\!\left(\phi_P+\frac{2\pi\sigma_P(k)}3\right)u_P+
\sin\!\left(\phi_P+\frac{2\pi\sigma_P(k)}3\right)v_P
\right],\quad k=0,1,2.
\]

The plane offset is not an extra unknown: it is \(d_P=n_P\cdot c_P\). Thus planarity and all three unit-distance equations within each panel are built in identically, rather than imposed as 24 residuals.

For every physical DAP joint shared by panels \(P,Q\), impose the vector closure equation

\[
x_{P,k(P,Q)}-x_{Q,k(Q,P)}=0\in\mathbb R^3.
\]

There are twelve such shared-joint equations. The permutations are fixed by the existing labelled incidence table; they must not be freely changed independently during solving. A common translation of all \(c_P\) is a gauge and may be fixed by \(\sum_P c_P=0\).

This is an exact equivalent parameterization whenever the three vertices of each panel are distinct and form a nondegenerate equilateral triangle. It automatically excludes the collapsed-triangle case; the separate global distinctness check between all twelve physical joints is still required.

## 3. Why this is a useful exact reduction

- It eliminates the eight plane offsets and the 24 per-panel metric residuals analytically.
- It reduces each panel's geometry to a two-dimensional centre in its plane plus one phase; the panel triangle's circumradius is fixed at \(1/\sqrt3\).
- It exposes the actual obstruction as compatibility of eight labelled equilateral triangles under twelve shared-vertex identifications.
- It makes degeneracy transparent: two differently labelled physical joints must remain distinct even if their quotient spherical normals coincide.

The resulting closure system is trigonometric-polynomial after substituting half-angle variables for the eight phases. The frame choices can be replaced by rational stereographic tangent frames on charts; chart boundaries must be covered separately. The normal family itself still contains the spherical four-bar closing branch from the Case-3 construction, so a global algebraic certificate must also encode that branch (including its sign) rather than silently treating floating-point `arccos` values as exact coefficients.

## 4. Certification plan

1. Generate the fixed incidence/permutation table directly from `panel_incidence()`; assert every physical joint occurs in exactly two labelled panels and every panel has degree three.
2. Implement the equilateral-triangle parameterization and compare it against the original 44-variable formulation on random nondegenerate configurations (round-trip residual tests).
3. Eliminate the centre variables linearly for fixed phases and parameters; retain exact rational/trigonometric coefficients wherever possible.
4. Use interval branch-and-bound on compact parameter/phase charts. For each box, interval-evaluate the twelve three-component closure equations and discard it only if at least one component interval excludes zero. Subdivide unresolved boxes; report a proof only if every chart box is excluded or certified to contain only a degenerate configuration.
5. Independently validate any surviving box with interval Newton/Krawczyk inclusion and certify strict lower bounds on all pairwise distances of the twelve labelled joints.

A finite grid, local optimizer, or floating-point resultant is not a global certificate. If the interval cover cannot be completed, the correct status remains `UNRESOLVED_NUMERICAL`.

## 5. Immediate algebraic target

The first tractable target is not the full two-parameter global theorem. Fix a generic rationally specified Case-3 parameter pair (or an algebraic isolating box for it), and certify whether the eight equilateral triangles can close. Then continue the certified boxes in \((\theta_C,\theta_D)\), explicitly splitting the diagonal and off-diagonal regions. This can establish local infeasibility regions without overclaiming global nonexistence.

**Conclusion:** this reformulation removes the metric equations by construction and identifies a lower-dimensional labelled-triangle closure problem. It is a mathematically exact reduction, not yet a proof that Case-3 has no nondegenerate lift.


## 6. Vesica-piscis realization of the \(1/\sqrt3\) circumradius

The factor \(\sqrt3\) has a direct, exact vesica construction. In a panel plane, take two circles of radius \(2/3\) whose centres are separated by \(2/3\). If their centre line is the unit vector \(a\), and \(b\) is the perpendicular in-plane unit vector, their two intersection points are

\[
c\pm\sqrt{(2/3)^2-(1/3)^2}\,b
=c\pm\frac1{\sqrt3}b.
\]

Thus the positive vesica intersection is exactly at the circumradius required by a unit-side equilateral panel triangle. For its three vertices choose

\[
b_k=\cos(\phi+2\pi k/3)u+\sin(\phi+2\pi k/3)v,
\qquad
a_k=\sin(\phi+2\pi k/3)u-\cos(\phi+2\pi k/3)v,
\]

and the three vesica pairs have centres \(c\pm a_k/3\), all with circle radius \(2/3\). Their positive intersections are the three vertices \(c+b_k/\sqrt3\).

**Important distinction:** one vesica supplies an antipodal pair of points; the equilateral triangle is obtained by taking three vesica orientations separated by 120 degrees. This is not a claim that a single classical vesica is itself an equilateral triangle. The common \(\sqrt3\) is now an exact metric identity, not merely a visual analogy.

Executable implementation: `scripts/case3_vesica_equilateral.py`. Regression tests: `tests/test_case3_vesica_equilateral.py`. The tests compare the vesica intersections against the direct circumcircle parameterization, verify unit side lengths, plane membership, circle radii, and the 2/3 centre separation.

This establishes the panel-level vesica representation only. The eight-panel Case-3 problem still requires the twelve labelled shared-joint closure equations; the vesica identity by itself does not prove that the full assembly closes or is impossible.


## 7. Eliminate panel centres: the five-cycle vesica phase system

The shared-joint equations admit a further exact linear-algebra reduction. Regard the eight labelled panels as the vertices of the cube graph and the twelve physical DAP joints as its edges. Fix an orientation of every graph edge and let

\[
B\in\{-1,0,1\}^{12\times8}
\]

be the oriented vertex-edge incidence matrix (one +1 and one -1 in each row). The cube graph is connected, hence

\[
\operatorname{rank}B=8-1=7,
\qquad \dim\ker B^T=12-7=5.
\]

For each panel \(P\), choose a right-handed tangent frame \((u_P,v_P,n_P)\). Its three vertices are

\[
x_{P,k}=c_P+R\bigl(\cos(\phi_P+s_P 2\pi k/3)u_P
+\sin(\phi_P+s_P 2\pi k/3)v_P\bigr),
\qquad R=1/\sqrt3,
\]

where \(s_P\in\{-1,+1\}\) records the cyclic-order parity. The six permutations of three labelled joints reduce to these two parity choices: the three cyclic shifts are absorbed into \(\phi_P\). Thus all \(2^8=256\) orientation-parity assignments exhaust the local labelling possibilities, provided the incidence order is fixed once and used consistently.

For an oriented physical edge \(e=(P,Q)\), let \(a_{P,e}(\phi_P,s_P)\) and \(a_{Q,e}(\phi_Q,s_Q)\) be the two local radius vectors. Closure is

\[
c_P-c_Q=a_{Q,e}-a_{P,e}.
\]

Collect the twelve right-hand sides into \(D(\phi,s)\in\mathbb R^{12\times3}\). The complete system for the eight panel centres is simply

\[
B C=D(\phi,s),\qquad C\in\mathbb R^{8\times3}.
\]

Let \(L\in\mathbb R^{12\times5}\) have orthonormal columns spanning \(\ker B^T\). The centre variables can be eliminated exactly:

\[
\boxed{\quad L^T D(\phi,s)=0\in\mathbb R^{5\times3}.\quad}
\]

This leaves **eight phase variables, 256 discrete parity cases, and fifteen scalar cycle-closure equations**. For any phase solution, the centres are recovered by solving \(BC=D\), with the translation gauge \(\sum_P c_P=0\). The residual used by the numerical implementation is the orthogonal projection of \(D\) onto \(\ker B^T\); its zero set is exactly the centre-solvability condition, not a heuristic penalty.

Implementation: `scripts/audit_vesica_jitterbug_case3_phase_closure.py`. Tests: `tests/test_vesica_jitterbug_case3_phase_closure.py`. The dedicated workflow tests the reduction and searches all 256 parity assignments at both previously reported diagonal roots and one cross-parameter off-diagonal check.

**Interpretation boundary:** exhausting the 256 discrete parity assignments is exhaustive only for the combinatorial orientation choices. The continuous eight-phase optimization is still a finite multistart numerical search. A small residual is a candidate requiring independent validation; failure to find one is not nonexistence. Even an exact static closure would not yet establish a 20-body/24-revolute mechanism or its full kinematic Jacobian.
