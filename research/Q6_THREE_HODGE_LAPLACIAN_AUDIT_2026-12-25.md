# Q6 — Three distinct Hodge Laplacians: incidence audit

**Status:** exact incidence/rank/nullity checks; numerical spectra for degrees 1 and 2. No physical PSU interpretation is asserted.

## Conventions

Let (C_k) be the real cellular chain space on positively oriented (k)-faces of the standard cubical (6)-cube. Let
(B_k:C_k\to C_{k-1}) be the signed boundary matrix. The audit uses
(D_k=B_{k+1}^{T}) for the cochain coboundary.

The cell counts are
[
(\dim C_0,\dim C_1,\dim C_2,\dim C_3)=(64,192,240,160).
]

The boundary identities are checked exactly:
[
B_1B_2=0,\qquad B_2B_3=0.
]

## Operators — do not conflate them

1. **Graph Laplacian on vertices**
   [
   L_0=B_1B_1^T= D-A\quad (64\times64).
   ]
   Its exact spectrum is (2k), with multiplicity \(\binom 6k\), for (k=0,\ldots,6). This is the Walsh-character spectrum of the ordinary hypercube graph.

2. **Cellular Hodge Laplacian on edge 1-cochains**
   [
   L_1=B_1^TB_1+B_2B_2^T\quad (192\times192).
   ]
   This combines the lower and upper incidence contributions.

3. **2-cochain Laplacian on the 2-skeleton**
   [
   L_2^{(2)}=B_2^TB_2\quad (240\times240).
   ]
   There are no 3-cells in the 2-skeleton. Its harmonic kernel has dimension 111.

4. **2-cochain Laplacian in the full cubical 6-cube**
   [
   L_2^{(6)}=B_2^TB_2+B_3B_3^T\quad (240\times240).
   ]
   The upper term is present because the full cube contains 3-cells. The full cube is contractible, so this operator has zero kernel.

## Exact checkpoints

| Quantity | Expected exact value |
|---|---:|
| rank (B_1) | 63 |
| rank (B_2) | 129 |
| rank (B_3) | 111 |
| nullity (L_0) | 1 |
| nullity (L_1) | 0 |
| nullity (L_2^{(2)}) | 111 |
| nullity (L_2^{(6)}) | 0 |

The rank/nullity statements are derived from exact integer incidence matrices and exact rational ranks. The script separately computes floating-point eigenvalues of (L_1), (L_2^{(2)}), and (L_2^{(6)}); these are labelled **NUMERIC**, not exact algebraic spectra.


## Exact spectra of the edge and 2-cochain operators

The numerical diagonalizations above are now accompanied by exact multiplicity formulas.

The cubical 6-cube is the tensor product of six copies of the interval complex. On one interval, the vertex Laplacian has eigenvalues 0 and 2, while the 1-cochain Laplacian has eigenvalue 2. Tensor-product additivity therefore gives, on degree-one cochains,
[
\operatorname{Spec}(L_1)=
\{2(1+j)\text{ with multiplicity }6\binom{5}{j}:j=0,\ldots,5\}.
]
Explicitly:

| Eigenvalue | Multiplicity |
|---:|---:|
| 2 | 6 |
| 4 | 30 |
| 6 | 60 |
| 8 | 60 |
| 10 | 30 |
| 12 | 6 |

For the 2-skeleton, use the exact orthogonal decomposition
[
L_1=B_1^TB_1+B_2B_2^T,
\qquad
\operatorname{im}(B_1^T)\perp\operatorname{im}(B_2),
]
which follows from (B_1B_2=0). The nonzero spectrum of (B_1^TB_1) is the positive graph spectrum, with eigenvalue (2k) of multiplicity (inom{6}{k}). The nonzero spectrum of (B_2B_2^T) equals that of (B_2^TB_2=L_2^{(2)}). Subtracting the former multiplicities from the exact (L_1) multiplicities gives the positive spectrum of (L_2^{(2)}); its zero eigenspace has dimension 111 from the exact rank calculation.

| Eigenvalue | Multiplicity in (L_2^{(2)}) |
|---:|---:|
| 0 | 111 |
| 2 | 0 |
| 4 | 15 |
| 6 | 40 |
| 8 | 45 |
| 10 | 24 |
| 12 | 5 |

The full cubical 6-cube degree-two operator also has an exact tensor-product spectrum:
[
\operatorname{Spec}(L_2^{(6)})=
\{2(2+j)\text{ with multiplicity }\binom{6}{2}\binom{4}{j}:j=0,\ldots,4\}.
]

| Eigenvalue | Multiplicity in (L_2^{(6)}) |
|---:|---:|
| 4 | 15 |
| 6 | 60 |
| 8 | 90 |
| 10 | 60 |
| 12 | 15 |

Thus the exact spectra are labelled **EXACT_COMBINATORIAL**, not inferred from floating-point clustering. The numerical diagonalizations remain as independent implementation cross-checks. The exact derivation is encoded with assertions in the audit script and is exercised by the existing pytest target.


## Exact decomposition into irreducible S6-types

A separate audit, `scripts/audits/q6_s6_exact_spectral_characters.py`, resolves
the scalar eigenspaces into irreducible representations of the coordinate
permutation group (S_6). It reuses the exact Murnaghan–Nakayama character
implementation from the already merged T-Q6-SHEAF-004 work, but does **not**
reuse its numerical eigenspace diagonalization.

For the full cubical complex, the eigenvalue (2(k+j)) in degree (k) has
a basis indexed by disjoint subsets ((I,J)) of the six coordinate axes,
with (|I|=k) and (|J|=j). The set (I) records oriented cochain axes;
permuting these axes contributes the sign of the induced permutation on
(I). The set (J) records Walsh characters and carries the ordinary
permutation action. Therefore each eigenspace character is computed exactly
by summing signed fixed pairs ((I,J)) over a conjugacy-class representative.

For the 2-skeleton, the positive (L_2) eigenspace at eigenvalue (2r)
is equivariantly isomorphic, via the boundary map (B_2), to the complement
of the graph-gradient eigenspace inside the (L_1) eigenspace at (2r).
Its character is thus the exact difference
[
\chi_{L_2^{(2)},2r}=\chi_{L_1,2r}-\chi_{L_0,2r}.
]
The zero eigenspace character is the degree-two cell character minus the
sum of all positive eigenspace characters. This gives the (S_6)-module
structure of the 111-dimensional harmonic sector directly.

All eleven conjugacy classes, signed fixed-pair traces, irreducible character
values, and inner products are integer computations. No floating-point
eigenvalue clustering or rounded restricted traces enter this audit. The
test checks that every isotypic decomposition recovers the exact sector
dimension, in addition to the known eigenvalue multiplicities.

Epistemic status: **EXACT_REPRESENTATION_THEORETIC_CERTIFICATE** for the
coordinate-permutation action on the scalar cubical Hodge eigenspaces.
This does not extend the claim to curved coefficient systems or PSU physics.

## Reproduction

```bash
python scripts/audits/q6_three_hodge_laplacian.py
pytest -q tests/test_q6_three_hodge_laplacian.py
```

The JSON report is written to `reports/Q6_THREE_HODGE_LAPLACIAN_AUDIT.json`.

## Scope

- The exact graph spectrum does not determine the spectra of (L_1) or (L_2).
- The 111-dimensional kernel belongs to the **2-skeleton** operator (L_2^{(2)}), not the full-cube operator.
- The full-cube (B_3) term removes these degree-two harmonic classes by filling them with 3-cells.
- No curved connection, PSU dynamics, physical energy, torsion, or continuum limit is inferred.
