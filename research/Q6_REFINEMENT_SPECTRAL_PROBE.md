# Q6 refinement spectral probe — combinatorial Hodge does NOT converge

First falsifiable step toward the continuum Maxwell limit
(coordination item 6 of `research/Q6_MAXWELL_KERNEL_K_Q6.md`).

## Construction (exact)

`audits/audit_q6_refinement_spectral_probe.py::grid_complex(n)` builds
the cubical complex of the (n+1)⁶ grid — the standard cubical
refinement of the 6-cube:

| level | n | vertices | edges | square faces |
|---|---|---|---|---|
| 0 (= Q6) | 1 | 64 | 192 | 240 |
| 1 | 2 | 729 | 2916 | 4860 |

Signed incidence `D0` (E×V), `D1` (F×E) with canonical cubical
orientation; `d1 d0 = 0` verified **exactly** (nnz = 0) at both
levels. Level 0 reproduces the repo's Q6 complex dimensions exactly.

## Result (NUMERICALLY_VERIFIED, eigsh tol 1e-8)

Combinatorial edge Hodge `H1 = d0 d0ᵀ + d1ᵀ d1` (SPD, acyclic
complex):

| level | smallest eigenvalues | largest eigenvalues |
|---|---|---|
| n=1 | 2,2,2,2,4,4,4,4 | 10,10,10,10,12,12,12,12 |
| n=2 | 1,1,2,2,3,3,4,4 | 15,16,16,16,18,18,18,18 |

The spectrum **does not stabilize** under one refinement step:
band edges move by O(1) factors in both directions. This is the
expected behaviour of the *unweighted* combinatorial Hodge — it is
bounded by vertex degree and does not approximate the continuum
Hodge Laplacian. A continuum limit requires FEEC mass matrices
(`projects/de_rham_benchmark/ddr/feec_mass.py`, `hodge.py`).

## Consequence

- The naive "refine the graph" route is **falsified** for spectral
  convergence — documented, not assumed.
- The correct next object is the **mass-weighted Hodge operator**
  `M₁^{-1/2} H1 M₁^{-1/2}` (or the FEEC stiffness/mass formulation)
  on the same refined complexes — OPEN, infrastructure exists.
- `grid_complex(n)` is reusable for n=4,8,…; level-2 (5⁶=15625 v,
  46800 e) is sparse-feasible for extremal eigenvalues.

## Epistemic ledger

| claim | status |
|---|---|
| `grid_complex` cubical refinement, `d1d0=0` exact | EXACT_CERTIFICATE (both levels) |
| level-0 dims = Q6 (64/192/240) | EXACT |
| combinatorial Hodge spectrum n=1 vs n=2 | NUMERICALLY_VERIFIED (eigsh) |
| spectral non-convergence of unweighted Hodge | NUMERICALLY_VERIFIED (one refinement step; trend consistent with theory) |
| continuum Maxwell limit | OPEN — requires FEEC mass matrices + refinement theorem |
