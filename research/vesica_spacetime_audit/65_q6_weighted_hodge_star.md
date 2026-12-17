# Weighted Hodge star on six-dimensional Q6 refinements

## Purpose

This follow-on audit replaces the counting inner product used in the first
six-dimensional covariant Hodge experiment with an explicit diagonal
primal/dual-volume Hodge star. The mesh remains the non-periodic cubical
subdivision of [0,1]^6, with rank-three SO(3) fibres and the same sampled
smooth non-Abelian connection.

## Hodge-star convention

For each primal k-cell c, use the diagonal weight

\[
(*_k)_c = \frac{|c^*|}{|c|}.
\]

On the orthogonal uniform grid this has the scale h^(6-2k).
At the boundary, the dual cell is truncated: each transverse coordinate
fixed at the boundary contributes a factor 1/2. Thus the weight is
cell-dependent, rather than a single global power of h.

The cochain inner products are
\[
\langle u,v\rangle_k=u^T M_k v,
\]
and the weighted adjoints are
\[
\delta_0=M_0^{-1}D_0^TM_1,\qquad
\delta_1=M_1^{-1}D_1^TM_2.
\]
The degree-one operator is
\[
\Delta_1=D_0\delta_0+\delta_1D_1.
\]
It is self-adjoint in the M1 inner product. The code computes its
spectrum through the symmetric similarity transform
M1^(1/2) Delta_1 M1^(-1/2).

## Epistemic status

- The diagonal primal/dual volume ratio and boundary half-cell convention
  are explicit finite-mesh definitions.
- Weighted adjoints and the symmetric similarity transform are exact
  finite-dimensional algebraic constructions.
- The computed eigenvalues are **NUMERIC**, not a continuum convergence
  result.
- This is one DEC-style diagonal-star choice; it is not asserted to be the
  unique or optimal cubical Hodge star.
- Operator-norm, strong-resolvent, Mosco, and spectral convergence remain
  **OPEN**.
- The independent discrete rough-Laplacian plus curvature-action side of a
  full Weitzenböck decomposition remains **OPEN**.

## Reproduction

```bash
python -m pytest -q tests/test_q6_six_dimensional_hodge_star.py
```

The CI workflow emits the six smallest weighted eigenvalues on K1 and K2.
