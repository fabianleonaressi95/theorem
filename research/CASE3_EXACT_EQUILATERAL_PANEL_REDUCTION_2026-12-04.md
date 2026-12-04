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
