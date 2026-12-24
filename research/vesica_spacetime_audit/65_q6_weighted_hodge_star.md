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


## First reproducible CI spectrum (2026-12-17)

The weighted-Hodge workflow completed successfully (run 50055251746).
The computed low spectra are:

| Quantity | K1 (n=1) | K2 (n=2) |
|---|---:|---:|
| vertices | 64 | 729 |
| edges | 192 | 2,916 |
| squares | 240 | 4,860 |
| M0 diagonal min/max | 0.015625 / 0.015625 | 0.000244140625 / 0.015625 |
| M1 diagonal min/max | 0.03125 / 0.03125 | 0.001953125 / 0.0625 |
| M2 diagonal min/max | 0.0625 / 0.0625 | 0.015625 / 0.25 |
| symmetry Frobenius residual | 0 | 0 |
| lowest six eigenvalues | 3.917766, 3.925498, 3.949629, 3.999471, 4.000197, 4.000337 | 7.932268, 7.933265, 7.933265, 7.935704, 7.935704, 7.992601 |

The weighted operator is exactly symmetric after the stated M1 similarity
transform, and its finite-mesh positivity is tested. However, the low
eigenvalues approximately double from K1 to K2. Therefore this diagonal
star and the present boundary/connection discretization do **not** yet
exhibit a stable low-spectrum refinement trend. This is a diagnostic
negative result, not evidence of spectral convergence. It motivates
checking boundary conditions, cochain scaling conventions, and the
connection discretization before adding a curvature correction term.


## Boundary-versus-curvature diagnostic (follow-up)

The report now evaluates K1, K2, and K3 (n=1,2,3) and, at each
resolution, computes a second spectrum with the connection set identically
flat. This separates two influences that were previously mixed:

1. the mesh and natural boundary treatment, represented by the flat-link
   baseline;
2. the effect of the sampled non-Abelian connection, represented by the
   difference between the two lowest eigenvalues only. Sorted higher
   eigenvalues are not mode-matched, so their rankwise differences are not
   interpreted.

The flat product-grid minimum is calibrated against
\(4n^2\sin^2(\pi/(2n))\), the exact lowest eigenvalue of the scalar
one-dimensional path factor. Agreement checks the mesh scaling and
boundary dual-cell weights in the flat baseline. The curved-minus-flat
minimum shift is a diagnostic only, not the independent curvature
endomorphism required by a Weitzenboeck identity. It does not identify a
curvature term or prove convergence.

The K3 run is intended to show whether the low spectrum begins to settle
after the very coarse K1/K2 levels. All values remain NUMERIC. If the
curved and flat spectra drift together, the dominant issue is likely the
mesh/boundary normalization; if their difference has a controlled trend,
that is useful evidence for a subsequent independent curvature-action
construction. Neither outcome alone establishes a theorem.


## K3 outcome and correction of the comparison protocol

The K3 report completed successfully. Its first eigenvalues are:

| n | curved minimum | flat minimum | flat product-grid prediction |
|---:|---:|---:|---:|
| 1 | 3.9177656 | 4.0000000 | 4.0000000 |
| 2 | 7.9322681 | 8.0000000 | 8.0000000 |
| 3 | 8.8087073 | 9.0000000 | 9.0000000 |

For the flat baseline, the full lowest-six spectra are degenerate/reordered
differently across resolutions. Therefore subtracting the sorted lists
rank-by-rank is not a valid mode comparison. The implementation was
corrected to report only the minimum-eigenvalue shift, while retaining both
spectra separately. This avoids treating eigenvalue rank as mode identity.

The flat minimum agrees with the exact product-grid value
\(4n^2\sin^2(\pi/(2n))\) to numerical precision at all three tested
levels. It approaches \(\pi^2\) from below. The curved minimum also rises
toward that scale over these coarse levels, but three points do not prove
convergence. The curved-flat minimum shifts are approximately
-0.08223, -0.06773, and -0.19129, so they are not yet a clean monotone
curvature signature.

CI run 50055644173 completed the tests and K3 spectral report successfully.
A follow-up run is required for the corrected minimum-only comparison code.
