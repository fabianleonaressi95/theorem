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

## Kernel structure of R on coarse 1-cochains — n=1 -> n=2 ONLY

`R : C_c^1 -> C_f^0`, domain dimension 192. At n=1 -> n=2 the numerical
rank is 62 with a clean spectral gap (>3e14 between the smallest
retained and largest discarded singular value).

- `dim ker(delta_c) = 129` (co-closed subspace, the
  `M_{1,c}`-orthogonal complement of `im(d_{0,c})`, `dim im = 63`).
- At n=1 -> n=2, `R` annihilates `ker(delta_c)`: co-closed coarse
  fields prolong to exactly co-closed fine fields (`||R c|| / ||c||
  ~ 1e-15`).
- Equivalent factorization at n=1 -> n=2 (verified to ~1e-13): there is
  a degree-0 map `J : C_c^0 -> C_f^0`, determined on the source
  subspace `im(delta_c)` (codimension 1), such that

  ```
  delta_f I_1 = J delta_c,   hence   R = (J - I_0) delta_c.
  ```

  Equivalently the mass-weighted flux divergence intertwines:
  `d_{0,f}^T M_{1,f} I_1 = T d_{0,c}^T M_{1,c}` for some `T` (the
  stacked matrix `[d_{0,c}^T M_{1,c}; d_{0,f}^T M_{1,f} I_1]` has rank
  63 = rank of `d_{0,c}^T M_{1,c}`). The unweighted version
  `d_{0,f}^T I_1 = T' d_{0,c}^T` also holds. Then
  `ker(delta_c) subset ker(R)` is immediate algebra: `J` is **not**
  the Whitney `I_0`, so `R` is exactly the failure of the Whitney
  choice on sources.
- At n=1 -> n=2, `R` factors through the exact component:
  `R(c) = R(Pi_exact c)` with `Pi_exact` the `M_{1,c}`-orthogonal
  projection onto `im(d_{0,c})` (residual ~2e-15). All of the defect is
  carried by gradient/exact fields; one exact direction also lies in
  `ker(R)` (rank 62 < 63).

### Nested prolongations and the full falsification table — VERIFIED / FALSIFIED / OPEN

`scripts.audit_q6_whitney_nested_transfer.build_nested_whitney_prolongations(n_c, n_f)`
generalizes the injections to any nested pair with `n_c | n_f` (the
"2 -> 3" pair is rejected: the 2x2 and 3x3 subdivisions of a square do
not share grid lines, so it is not a refinement at all; the companion
note `Q6_WHITNEY_NESTED_TRANSFER_2026-12-04.md` treats 2 -> 3 through
the common refinement n=6 with an L2 projection transfer instead).
Checks:

- `(1, 2)` reproduces the merged `build_whitney_prolongations(2)`
  **exactly** (max diff 0.0 on P0, P1, P2).
- `(2, 4)` is a valid FEEC injection: commutation defects are exactly
  zero and all three mass isometries hold to ~2e-16. Its failure of
  the kernel property below is therefore a property of the refinement,
  not of a broken construction.

All five tested pairs (sparse codifferential solves; fine counts in
the JSON report):

| Pair `n_c -> n_f` | ratio r | `||delta_f I_1 - J delta_c|| / ||delta_f I_1||` | `||R - (J - I_0) delta_c|| / ||R||` | worst `||R c|| / ||c||`, `c in ker delta_c` |
|---|---|---|---|---|
| 1 -> 2 | 2 | 3.6e-15 | 4.1e-15 | 3.3e-15 |
| 1 -> 3 | 3 | 0.238 | 0.232 | 2.23 |
| 1 -> 4 | 4 | 0.240 | 0.226 | 3.37 |
| 2 -> 4 | 2 | **0.473** | **0.624** | **11.9** |
| 2 -> 6 | 3 | 0.487 | 0.542 | 25.0 |

**FALSIFIED — the implication "midpoint symmetry => factorization".**
At ratio r = 2 every interior fine edge samples the transverse
coordinate at the midpoint v = 1/2 and receives symmetric prolongation
weights (1/4, 1/4); at r = 3 the interior samples sit at v = 1/3, 2/3
with asymmetric weights (1/9, 2/9). One might conjecture that the
symmetric split is what makes `ker(delta_c) subset ker(R)` hold. The
(2 -> 4) row kills this: it has the same ratio r = 2, the same
symmetric weights, valid commutation and isometries — and the
factorization fails *worse* than at (1 -> 3). Symmetric weights are at
most necessary, not sufficient.

**FALSIFIED — metric origin of the obstruction.** The unweighted
coboundary already fails to intertwine: `d_{0,f}^T I_1 = T' d_{0,c}^T`
holds at (1 -> 2) (residual 2.6e-15) but fails at (1 -> 3) (0.14) and
(2 -> 4) (0.32). The mass matrices are not the obstruction; the
incidence structure of the refinement is.

**OPEN — the (1 -> 2) exception.** The factorization holds only for
the single pair (1 -> 2): not for any other tested level or ratio,
including the same-ratio nested refinement (2 -> 4). Candidate
directions for the responsible combinatorial structure (none verified):
at n_c = 1 every coarse vertex is a 6-cube corner (valence 6, no
interior vertices), `dim ker(delta_c) = 129` has its simplest possible
form, and each coarse edge carries exactly two symmetric fine
children. Isolating which of these features is essential is the next
mathematical problem; no metric explanation should be sought, the data
already contradict it.

Reproduce with
`nested_codifferential_intertwining_residual(n_coarse, n_fine)`
(sparse solves; (2 -> 4) and (2 -> 6) take minutes, (1 -> 3) ~1 min).
Values above are from
`results/json/q6_whitney_nested_intertwining.json`.

### Consequence for the Maxwell bridge — corrected

The earlier hope that divergence-free fields are preserved exactly by
Whitney refinement is **falsified already at n=3** and confirmed as a
(1 -> 2)-only accident by the nested table. What survives at every
tested pair: commutation and mass isometry are exact, `R` is
genuinely nonzero, `R`'s image is `M_{0,f}`-orthogonal to `im(I_0)`
(invisible to coarse probes), and the energy identity
`I_1^T A_{1,f} I_1 - A_{1,c} = R^T M_{0,f} R` holds under the exact
hypotheses. Whether the fine-scale codifferential defect is
controllable for a Maxwell coupling remains open — it is NOT absorbed
by any co-closed subspace preservation.

## Reproduction

```bash
PYTHONPATH=. python -m scripts.audit_q6_whitney_refinement_defects
python -m pytest -q tests/test_q6_whitney_refinement_defects.py
```

Report: `results/json/q6_whitney_refinement_defects_n1_to_n2.json`.
