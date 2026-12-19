# 600-cell boundary complex versus the Q6 2-skeleton

**Date:** 2026-12-19  
**Status:** preliminary computation record; reproducible implementation and CI certificate still pending  
**Epistemic labels:** reported ranks: **NUMERIC (modular computation)**; rational-rank conclusions: **CONDITIONAL on the stated chain identities/connectivity and the reported modular ranks**; homology comparison: **CONDITIONAL**; explicit chain map: **OPEN**.

## 1. Scope

This note records the boundary-chain comparison requested after the 600-cell / binary-icosahedral / Q6 incidence audit. It is deliberately separate from the permutation-module obstruction in PR #1534.

The objects being compared are:

1. the simplicial boundary complex of the 600-cell, a triangulation of a 3-sphere;
2. the 2-dimensional cubical skeleton of the 6-cube Q6.

This comparison does **not** identify either complex with the other, and it does not assert a PSU–Anti-Twin construction.

## 2. 600-cell boundary chain groups

The boundary of the 4-dimensional 600-cell has the following cell counts:

| Dimension | Cells |
|---|---:|
| 0 | 120 vertices |
| 1 | 720 edges |
| 2 | 1200 triangular faces |
| 3 | 600 tetrahedral facets |

With oriented simplices, the boundary operators have dimensions

- B1: 120 × 720,
- B2: 720 × 1200,
- B3: 1200 × 600.

The preliminary exact-integer construction reported the chain identities

\[
B_1 B_2=0,\qquad B_2 B_3=0.
\]

A modular Gaussian-elimination computation over F_101 reported ranks

\[
\operatorname{rank}_{\mathbb F_{101}}(B_1,B_2,B_3)=(119,601,599).
\]

These are **not yet accompanied in this PR by executable code, a stored matrix certificate, or a CI run**. They must therefore be treated as reported computational results pending reproduction.

## 3. Rational-rank deduction, conditional on reproduction

If the reported modular ranks are reproduced, they give lower bounds on the corresponding rational ranks: a nonzero minor modulo 101 is also a nonzero integer minor.

The chain identities and connectedness give the matching upper bounds:

- connectedness gives rank_Q(B1) ≤ 119;
- im(B2) ⊆ ker(B1) gives rank_Q(B2) ≤ 720 − 119 = 601;
- im(B3) ⊆ ker(B2) gives rank_Q(B3) ≤ 1200 − 601 = 599.

Consequently, once the modular lower bounds and chain identities are independently reproduced, the rational ranks are exactly (119, 601, 599).

The resulting Betti numbers are

\[
(b_0,b_1,b_2,b_3)=(1,0,0,1),
\]

as expected for a 3-sphere. This is a deduction from the stated ranks and chain identities, not a claim that CI has verified them.

## 4. Q6 2-skeleton comparison

For the standard cubical 2-skeleton of Q6:

| Dimension | Cells |
|---|---:|
| 0 | 64 |
| 1 | 192 |
| 2 | 240 |

The previously established Q6 incidence coboundary matrices have dimensions

- δ0: 192 × 64, with rank 63;
- δ1: 240 × 192, with rank 129;

and satisfy δ1 δ0 = 0. Over a field, the cohomology dimensions are therefore

\[
(b^0,b^1,b^2)=(64-63,\ 192-63-129,\ 240-129)=(1,0,111).
\]

Equivalently, the homology Betti numbers are (1,0,111), since homology and cohomology have the same dimensions over a field. In standard chain-boundary convention, the corresponding boundary matrices are the transposes of these incidence coboundaries (up to orientation conventions), with the same ranks.

The contrast is therefore the second homology: the 600-cell boundary has b2 = 0, while the Q6 2-skeleton has b2 = 111.

## 5. What this rules out—and what it does not

If the stated homology calculations are reproduced, the two complexes cannot be homotopy equivalent, and in particular cannot be related by a chain-homotopy equivalence between these exact chain complexes.

This does **not** rule out:

- a non-invertible chain map;
- an incidence-preserving map after changing the target complex or adding cells;
- a weighted or equivariant linear intertwiner that is not a chain equivalence;
- a two-sheet construction with additional structure;
- a PSU–Anti-Twin interpretation.

No explicit family of maps F_k has been constructed here. The desired chain-map equations, written with standard chain-boundary operators on both complexes, remain open:

\[
\partial_k^{Q6}F_k=F_{k-1}B_k^{600}.
\]

For the 2-skeleton target, the degree-wise maps would have sizes F0: 64 × 120, F1: 192 × 720, and F2: 240 × 1200. A treatment of the source 3-chains must also specify the target degree-3 group (zero for the bare Q6 2-skeleton) and the compatibility equation in degree 3.

## 6. Required next steps

1. Add a reproducible exact construction of the 600-cell vertices, edges, triangles, and tetrahedra.
2. Store or deterministically regenerate oriented boundary matrices B1, B2, B3.
3. Test B1 B2 = 0 and B2 B3 = 0 over the integers.
4. Reproduce the modular ranks over F_101 and provide nonzero-minor or equivalent rank certificates.
5. Independently verify the Q6 incidence coboundary matrices and ranks in the same conventions.
6. Only then implement a search for non-invertible chain maps F_k, with an explicit statement of coefficient field, equivariance constraints, and normalization.
7. Run the relevant tests and CI; update the epistemic labels based on actual results.

## 7. Relationship to PR #1534

PR #1534 addresses the 600-cell / 2I / Q6 permutation-module and incidence-orbit obstruction. This note is a separate homological comparison. It does not duplicate or supersede that PR, and it does not claim that a graph-level or module-level obstruction is a chain-level obstruction.
