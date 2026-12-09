# MQ-006 — Q6 singular FEEC refinement scaffold

**Status:** exact combinatorial construction and finite-dimensional algebraic checks; continuum convergence OPEN.

## Scope

This record implements a conforming square-grid subdivision of the **2-skeleton** of the six-dimensional cube. It does not replace that object by the full cubical 6-cell complex. At refinement factor (n), each of the 240 original square faces is subdivided into (n^2) squares, with shared vertices and edges globally identified by integer six-tuples.

The construction is a cellular subdivision of the same underlying 2-dimensional polyhedral complex. Its local links remain non-manifold: every original Q6 edge belongs to five square faces. Consequently, standard FEEC convergence theorems stated for smooth closed Riemannian manifolds do not apply automatically.

## Exact combinatorial counts

For (n\geq1), the implementation checks

\[
N_0=64+192(n-1)+240(n-1)^2,
\]
\[
N_1=192n+480n(n-1),\qquad N_2=240n^2.
\]

Thus (N_0-N_1+N_2=112) at every refinement level. The exact incidence matrices (d_0:C^0\to C^1) and (d_1:C^1\to C^2) use integer entries and satisfy (d_1d_0=0) exactly.

The base-level numerical rank audit gives
\[
\operatorname{rank}d_0=63,\qquad
\operatorname{rank}d_1=129,
\]
hence ((\beta_0,\beta_1,\beta_2)=(1,0,111)) for the base 2-complex. These rank values are finite-dimensional numerical linear-algebra checks; the incidence identity and cell counts are exact integer checks. Since the refinement is a subdivision of the same polyhedral complex, it preserves its underlying topology; the code does not recompute exact homology at every level.

## Hodge operators: what is and is not implemented

For strictly positive diagonal reference inner products (M_k), the code defines
\[
\delta_1=M_0^{-1}d_0^TM_1,\qquad
\delta_2=M_1^{-1}d_1^TM_2,
\]
and
\[
\Delta_0=\delta_1d_0,\quad
\Delta_1=d_0\delta_1+\delta_2d_1,\quad
\Delta_2=d_1\delta_2.
\]

The defaults (M_k=I) are algebraic reference weights only. They are **not** geometric Whitney mass matrices, a DEC circumcentric Hodge star, or a continuum-consistent metric. User-supplied positive diagonal weights are accepted for controlled finite-dimensional experiments. The resulting Laplacians are self-adjoint in the corresponding weighted inner products and nonnegative.

## Reproduction

From the repository root:

```bash
python scripts/audit_q6_singular_feec_refinement.py
python -m pytest tests/test_q6_singular_feec_refinement.py -q
```

The default audit checks (n=1,2,4,8). Expected cell counts are:

| n | vertices | edges | square faces | Euler characteristic |
|---:|---:|---:|---:|---:|
| 1 | 64 | 192 | 240 | 112 |
| 2 | 496 | 1344 | 960 | 112 |
| 4 | 2800 | 6528 | 3840 | 112 |
| 8 | 13168 | 28416 | 15360 | 112 |

## Open mathematical obligations

1. Construct geometrically meaningful mass matrices (e.g. a compatible Whitney-type inner product on a suitable cellwise or stratified model); positivity alone is insufficient.
2. Specify the singular-domain operator domains and transmission conditions at lower-dimensional strata.
3. Establish uniform boundedness and commuting properties for cochain projections.
4. Prove a liminf inequality and recovery sequence for a stated family of quadratic forms before claiming Mosco convergence.
5. Establish compactness/resolvent convergence before claiming spectral convergence.
6. Determine whether the intended continuum target is a stratified space, an orbifold-like quotient, or a different regularized geometry. The present construction does not choose one.

## Epistemic classification

- **Exact:** cell-count formulas, integer incidence matrices, and (d_1d_0=0).
- **Numerically checked:** base-level matrix ranks, weighted self-adjointness and nonnegative quadratic forms in tests.
- **Topological:** the refinement is a subdivision of the same 2-complex, so its underlying topology is unchanged.
- **OPEN:** geometric FEEC consistency, Mosco convergence, resolvent/spectral convergence, and physical interpretation in MQM-1/RGS.

This is a first executable scaffold, not a proof of continuum convergence or a validation of quantum morphodynamics.
