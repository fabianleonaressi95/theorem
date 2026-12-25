# T386.27 — Global facewise finite-holonomy factorization

## Objective

T386.27 joins the exact local finite-holonomy identity from T386.24 to the global sparse cellular composition audited in T386.26.

For each coordinate pair (i<j), let (W_i,W_j) be the 64-dimensional exterior lifts of the local Cayley transports and define
[
H_{ij}^{\Lambda}=W_iW_jW_i^{-1}W_j^{-1},\qquad
C_{ij}=W_iW_j-W_jW_i.
]
The exact local identity is
[
C_{ij}=(H_{ij}^{\Lambda}-I)W_jW_i.
]

## Global check

The script imports the T386.14 sparse global assembly and forms
[
C_{\mathrm{global}}=d_1^\nabla d_0^\nabla.
]
For each of the 240 square faces based at (x), with free axes (i,j), it checks that the face row block:
1. is supported only on the opposite-vertex fibre (x+e_i+e_j);
2. equals the local finite-holonomy factor ((H_{ij}^{\Lambda}-I)W_jW_i), after the local rational matrix is converted to floating sparse form.

Expected classification: 96 non-flat same-block faces and 144 flat mixed-block faces.

## Epistemic status

- **EXACT_RATIONAL_LOCAL_FACTOR:** all 15 coordinate-pair factorizations and reverse-orientation identities are checked with SymPy exact arithmetic.
- **NUMERIC_GLOBAL_SPARSE_MATCH:** the 240 assembled global face blocks are checked against those exact local factors after float conversion, with tolerance (10^{-12}).
- No exact rational certificate for the full 31,744-dimensional sparse matrix is claimed.
- This is a finite discrete holonomy factorization, not an infinitesimal curvature identity, a smooth Bochner–Weitzenböck theorem, or a continuum-limit result.
- The curvature endomorphism and torsion action remain distinct operators, as recorded in T386.21–T386.23.

## Reproduction

```bash
python scripts/audits/q6_bgn_global_holonomy_factorization.py
```
