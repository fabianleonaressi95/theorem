# Case-3 exact rigid-triangle / cycle-closure reduction

**Date:** 4 December 2026  
**Target:** issue #768  
**Baseline:** merged metric solver PR #771, merge commit `ebf9ca2ae71fa7c59b07793b99bf90f7bc7ac896`  
**Status:** exact reformulation derived; nonlinear cycle system not yet solved; no feasibility or nonexistence claim.

## 1. Combinatorial structure

The eight labelled panels are the eight vertices of the cube graph (Q_3). Its twelve edges are exactly the twelve physical DAP joints. Each panel (p) is incident to three physical joints, denoted (e_{p,0},e_{p,1},e_{p,2}), in the deterministic order returned by `panel_incidence()`.

The 24 metric equations impose unit distance between every pair of the three joints incident to each panel. Thus the three points belonging to any panel form an equilateral triangle of side one. The 24 plane-incidence equations require that triangle to lie in the prescribed panel plane with normal (n_p).

This observation allows an exact change of variables from twelve shared Cartesian joint points plus eight plane offsets to eight rigid equilateral-triangle poses.

## 2. Exact local parametrization

For each panel (p), choose once and for all an orthonormal frame ((a_p,b_p)) spanning (n_p^\perp), with (a_p\times b_p=n_p). Let (\phi_p\in\mathbb R/(2\pi\mathbb Z)) be a phase and let (\varepsilon_p\in\{-1,+1\}) be a discrete chirality.

Define the local position of the (k)-th incident joint, relative to the triangle centre, by

\[
r_{p,k}(\phi_p,\varepsilon_p)
=\frac{1}{\sqrt 3}\left[
a_p\cos\left(\phi_p+\frac{2\pi k}{3}\right)
+\varepsilon_p b_p\sin\left(\phi_p+\frac{2\pi k}{3}\right)
\right],\qquad k=0,1,2.
\]

These three vectors lie in (n_p^\perp), have circumradius (1/\sqrt3), and their pairwise distances are exactly one. Conversely, every labelled equilateral triangle of side one in the prescribed plane has this representation for some phase and one of the two chiralities. The discrete sign is necessary because the three incident physical joints have fixed labels/order.

Let (c_p\in\mathbb R^3) be the centre of panel triangle (p). Its copy of physical joint (e_{p,k}) is

\[
x_{p,e_{p,k}}=c_p+r_{p,k}(\phi_p,\varepsilon_p).
\]

For a physical cube edge (e=\{p,q\}), the two incident panels must agree on the shared physical joint:

\[
c_p+r_{p,e}(\phi_p,\varepsilon_p)
=c_q+r_{q,e}(\phi_q,\varepsilon_q).
\tag{1}
\]

Here (r_{p,e}) means the local vector indexed by the slot occupied by edge (e) at panel (p).

## 3. Eliminate all eight translations by cycle closure

Orient the twelve edges of (Q_3) arbitrarily. For an oriented edge (e:p\to q), define

\[
d_e(\phi,\varepsilon)
=r_{p,e}(\phi_p,\varepsilon_p)
-r_{q,e}(\phi_q,\varepsilon_q).
\]

Equation (1) is equivalent to (c_q-c_p=d_e). Therefore a set of panel centres (c_p) exists if and only if the edge vector assignment (d) is an exact \(\mathbb R^3\)-valued 1-cochain on (Q_3). Since the cube graph is connected, this is equivalent to vanishing circulation on a cycle basis:

\[
\boxed{\quad
\sum_{e\in C_j}\sigma_{j,e}\,d_e(\phi,\varepsilon)=0
\in\mathbb R^3,\qquad j=1,\ldots,5.
\quad}
\tag{2}
\]

The cycle rank is \(|E|-|V|+1=12-8+1=5\). Hence (2) is a system of **15 scalar trigonometric equations in the eight phases** for each fixed chirality vector \(\varepsilon\in\{-1,+1\}^8\). There are 256 discrete chirality assignments. A spanning-tree construction gives the centres after cycle closure; one arbitrary centre fixes the global translation gauge.

This is an equivalence, not merely a necessary condition:

- Any solution of the original plane and 24 unit-edge equations defines eight labelled equilateral triangles, hence phases, chiralities and centres satisfying (1), and therefore (2).
- Any phases/chiralities satisfying (2) define centres by path integration on a spanning tree; zero circulation makes the result path-independent. The reconstructed shared points satisfy all eight panel-plane conditions and all 24 unit-edge equations exactly (up to numerical evaluation error).

The original distinct-joint condition remains a separate global check on the twelve reconstructed points. Cycle closure alone does not guarantee that the twelve physical joints are pairwise distinct.

## 4. Why this is the right next solver

The current SVD solver works with 44 linear coordinates, a 20-dimensional nullspace, and 24 quadratic residuals. The cycle formulation instead works with eight angular variables and 256 finite chirality branches, with only 15 closure residuals per branch. It removes the translation gauge analytically and builds the panel metric constraints into the parametrization, so no least-squares compromise can distort a panel away from an exact unit equilateral triangle.

A reproducible implementation should:

1. Generate a deterministic fundamental cycle basis from the labelled cube graph (a spanning tree plus the five chords).
2. Generate all 256 chirality vectors in lexicographic order.
3. Solve the 15 closure residuals on the eight-dimensional phase torus using deterministic starts and/or interval subdivision.
4. Reconstruct the eight centres from a fixed spanning tree.
5. Independently recompute all 24 original squared-edge residuals, all 24 plane residuals, centroid gauge, and all 66 pairwise joint separations.
6. Classify roots as nondegenerate, degenerate (one or more distinct physical joints coincide), or unresolved. A finite failed search is not a nonexistence proof.

The two exact degenerate roots found by PR #771 should be used as regression targets: the new formulation must be able to reproduce their zero cycle residuals and then identify the same two collapsed physical-joint pairs.

## 5. Epistemic boundary

**Established here:** the exact rigid-triangle parametrization and the equivalence between shared-joint reconstruction and five vector cycle-closure equations.

**Not established here:** existence or nonexistence of a nondegenerate Case-3 static panel lift; the claim that \(\theta_C=\theta_D\) is necessary; any 20-body/24-revolute mechanism, mobility, second-order compatibility, or collision-free thickness realization.

The next deliverable is an executable cycle-closure solver plus independent regression tests, followed—if no admissible root is found—by a certified interval or algebraic exclusion argument.
