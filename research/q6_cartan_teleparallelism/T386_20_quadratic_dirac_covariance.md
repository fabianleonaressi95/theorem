# T386.20 — Quadratic BGN Dirac covariance and curvature-defect blocks

**Status:** CI superata — workflow #51797905036 (`success`).

## Construction

Use the two opposite torsion backgrounds from T386.19 and the corrected global exchange lift from T386.18. For the covariant incidence operators
\[
d_0^\nabla:C^0\to C^1,\qquad d_1^\nabla:C^1\to C^2,
\]
the self-adjoint block Dirac is
\[
D_\nabla=
\begin{pmatrix}
0&(d_0^\nabla)^*&0\\
d_0^\nabla&0&(d_1^\nabla)^*\\
0&d_1^\nabla&0
\end{pmatrix}.
\]
Its square is retained with all blocks:
\[
D_\nabla^2=
\begin{pmatrix}
(d_0)^*d_0&0&(d_1d_0)^*\\
0&d_0(d_0)^*+(d_1)^*d_1&0\\
d_1d_0&0&d_1(d_1)^*
\end{pmatrix}.
\]
The off-diagonal term \(C=d_1^\nabla d_0^\nabla\) is not discarded: it is the discrete curvature/composition defect. Thus the diagonal terms are Laplacian-type blocks, but the full square is not silently identified with a cochain Hodge Laplacian.

## Assertions

The script checks:
- \(J D(+\tau)^2J^{-1}=D(-\tau)^2\) and the reverse relation;
- covariance of each degree-diagonal Laplacian-type block;
- covariance of both curvature-defect blocks \(C\) and \(C^*\);
- reports the nonzero count and maximum entry of \(C\) for both backgrounds.

Threshold for floating sparse matrix comparisons: \(10^{-10}\). These are exact signed-permutation/construction identities evaluated in the finite sparse matrix model; the threshold accommodates numeric storage.

## Scope

This is **not** yet a Bochner–Weitzenböck formula. No decomposition into scalar curvature, torsion norm, or a curvature endomorphism has been derived. No smooth limit, exact global kernel, or full spectrum is claimed. The result is a quadratic covariance audit with the non-flat composition defect explicitly retained.


## CI results

The run completed successfully on 25 December 2026. All tested covariance errors were exactly zero in the sparse matrix representation:

| Quantity | Maximum error |
|---|---:|
| Full quadratic operator, +τ → −τ | 0 |
| Full quadratic operator, −τ → +τ | 0 |
| Degree-0 diagonal block | 0 |
| Degree-1 diagonal block | 0 |
| Degree-2 diagonal block | 0 |
| Curvature-defect block C | 0 |
| Adjoint curvature-defect block C* | 0 |

For each torsion background, the assembled defect C has 9,216 nonzero entries and maximum absolute entry 0.22145328719723184. This confirms it is not being discarded as zero. The same defect magnitude occurs for both signs of τ, while the exchange maps the full defect block exactly between backgrounds.

Workflow: https://github.com/fabianleonaressi95/theorem/actions/runs/51797905036
