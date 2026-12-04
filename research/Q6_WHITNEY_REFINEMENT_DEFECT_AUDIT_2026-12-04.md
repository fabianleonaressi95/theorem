# Q6 Whitney refinement defect audit — 2026-12-04

## Scope

Finite-dimensional defect measurement for the actual nested lowest-order
cubical Whitney injections `I_0, I_1, I_2` of
`scripts.audit_q6_whitney_hodge_transport.build_whitney_prolongations`
on the Q6 2-skeleton at refinement n=1 -> n=2. Companion to
`Q6_WHITNEY_HODGE_TRANSPORT_AUDIT_2026-12-04.md`; this note adds the
four-norm defect table, the formal orthogonality lemma, the general
energy identity with all defect terms, and the kernel structure of `R`.
It does not claim Mosco convergence, norm-resolvent convergence, the
complete coexact spectrum, or any continuum Maxwell limit.

## Conventions (verified identical across implementations)

The prolongations used here are exactly those of the merged Hodge
transport audit. An independent integer-scaled construction
(`audit_q6_feec_commuting_prolongation`, `I_k = P_k / n^2`) produces
bitwise-identical matrices, meshes, coboundaries, and mass matrices on
the shared cell ordering.

## Defect table (n=1 -> n=2)

| Quantity | Value |
|---|---|
| eps_comm,0, eps_comm,1 | 0 (exact, by construction) |
| eps_iso,k spectral, k=0,1,2 | <= 6.9e-16 |
| `||R||_F` | 45.0180 |
| `||R||_2` | 6.7337 |
| `||M_{0,f}^{1/2} R||_F = sqrt(tr R^T M_{0,f} R)` | 17.2564 |
| `||M_{0,f}^{1/2} R M_{1,c}^{-1/2}||_2` (mass-induced) | 1.7692 |
| eps_perp = `||I_0^T M_{0,f} R||` | <= 4.1e-15 |
| energy identity residual | 1.2e-13 (lhs/rhs Frobenius ~39.5) |

The four `R` norms are different measures of the same nonzero matrix:
plain Frobenius, plain spectral, output mass-weighted Frobenius, and the
mass-induced operator norm (worst-case `||R c||_{M_0f} / ||c||_{M_1c}`).
Only the last is directly comparable to a relative energy defect.

## Orthogonality lemma (exact algebraic identity)

Hypotheses: `d_{0,f} I_0 = I_1 d_{0,c}` and
`I_k^T M_{k,f} I_k = M_{k,c}` for `k = 0, 1`, with
`delta = M_{k-1}^{-1} d_{k-1}^T M_k`. Then

```
I_0^T M_{0,f} R
  = I_0^T M_{0,f} delta_f I_1 - I_0^T M_{0,f} I_0 delta_c
  = I_0^T d_{0,f}^T M_{1,f} I_1 - M_{0,c} delta_c          (M delta = d^T M; iso k=0)
  = (d_{0,f} I_0)^T M_{1,f} I_1 - d_{0,c}^T M_{1,c}        (M_{0,c} delta_c = d_{0,c}^T M_{1,c})
  = (I_1 d_{0,c})^T M_{1,f} I_1 - d_{0,c}^T M_{1,c}        (commutation)
  = d_{0,c}^T (I_1^T M_{1,f} I_1) - d_{0,c}^T M_{1,c}      (iso k=1)
  = 0.
```

The measured ~1e-14 is floating-point roundoff; the identity is exact.
Note the hypotheses used: commutation in degree 0 and isometry in
degrees 0 and 1. Isometry in degree 2 and commutation in degree 1 are
not needed for this lemma.

Without the isometry hypotheses the defect operator is

```
Q := I_0^T M_{0,f} R = d_{0,c}^T Delta_1 + E_0^T M_{1,f} I_1 - Delta_0 delta_c,
```

with `Delta_k = I_k^T M_{k,f} I_k - M_{k,c}` and
`E_0 = d_{0,f} I_0 - I_1 d_{0,c}` (verified numerically).

## General energy identity

With `A_{1,*} = d_1^T M_2 d_1 + delta^T M_0 delta` the Hodge-1 stiffness,
the identity

```
I_1^T A_{1,f} I_1 - A_{1,c}
  = R^T M_{0,f} R + Lambda + delta_c^T Delta_0 delta_c + Q^T delta_c + delta_c^T Q
```

holds for arbitrary prolongation matrices, where
`Lambda = (d_{1,f} I_1)^T M_{2,f} (d_{1,f} I_1) - d_{1,c}^T M_{2,c} d_{1,c}`
absorbs the degree-1 commutation and degree-2 isometry defects, and `Q`
is the orthogonality defect above. Verified numerically with all
prolongations perturbed (residual 7.4e-13 against terms of size ~700).
Under exact commutation and isometry only the first term survives.
When only `Delta_0 != 0`, `Q = -Delta_0 delta_c` and the metric defect
enters as `R^T M_{0,f} R - delta_c^T Delta_0 delta_c`.

## Kernel structure of R on coarse 1-cochains

`R : C_c^1 -> C_f^0`, domain dimension 192. Numerical rank 62 with a
clean spectral gap (>3e14 between the smallest retained and largest
discarded singular value).

- `dim ker(delta_c) = 129` (co-closed subspace, the
  `M_{1,c}`-orthogonal complement of `im(d_{0,c})`, `dim im = 63`).
- `R` annihilates `ker(delta_c)`: co-closed coarse fields prolong to
  exactly co-closed fine fields (`||R c|| / ||c|| ~ 1e-15`).
- Equivalent exact factorization (verified to ~1e-15): there is a
  degree-0 map `J : C_c^0 -> C_f^0`, determined on the source subspace
  `im(delta_c)` (codimension 1), such that

  ```
  delta_f I_1 = J delta_c,   hence   R = (J - I_0) delta_c.
  ```

  Equivalently, the mass-weighted flux divergence intertwines:
  `d_{0,f}^T M_{1,f} I_1 = T d_{0,c}^T M_{1,c}` for some `T`
  (rank of the stacked matrix `[d_{0,c}^T M_{1,c}; d_{0,f}^T M_{1,f} I_1]`
  equals 63 = rank of `d_{0,c}^T M_{1,c}`). Then
  `ker(delta_c) subset ker(R)` is immediate: the fine codifferential of
  a prolonged field depends only on the coarse codifferential, through
  a *modified* degree-0 prolongation `J` that is **not** the Whitney
  `I_0`. The defect `R` is exactly the failure of the Whitney choice
  `I_0` to serve as that intertwining map on sources.
- `R` factors through the exact component: `R(c) = R(Pi_exact c)` with
  `Pi_exact` the `M_{1,c}`-orthogonal projection onto `im(d_{0,c})`
  (residual ~2e-15). All of the defect is carried by gradient/exact
  fields; one exact direction also lies in `ker(R)` (rank 62 < 63).
- Field-class table: constant-per-axis fields have the largest
  *relative* defect (~1.32); random fields ~1.0; exact fields the
  largest absolute defect; co-closed fields exactly zero.

Consequence for the Maxwell bridge: the codifferential defect never
touches divergence-free (co-closed) coarse fields, and its image is
`M_{0,f}`-orthogonal to `im(I_0)`, so it cannot be detected by any
coarse probe — it only redistributes fine-scale "sources". Whether this
is sufficient for a controlled Maxwell coupling is an open modelling
question, not a verified result.

## Reproduction

```bash
PYTHONPATH=. python -m scripts.audit_q6_whitney_refinement_defects
python -m pytest -q tests/test_q6_whitney_refinement_defects.py
```

Report: `results/json/q6_whitney_refinement_defects_n1_to_n2.json`.
