# T386.28 — Global local-gauge covariance of the BGN face defect

## Purpose

T386.27 matched all global face blocks with the finite-holonomy factor in one fixed trivialization. T386.28 tests whether the same statement survives a genuinely vertex-dependent change of fibre gauge.

At each vertex \(x\in\mathbb F_2^6\), choose a deterministic diagonal signed-orthogonal matrix \(G_x\in O(64)\), with entries \(\pm1\), varying with \(x\). For an oriented edge \(x\to x+e_k\), transform
\[
W_k(x)\longmapsto W_k^G(x)=G_xW_kG_{x+e_k}^{-1}.
\]
The implementation uses signed diagonal gauges, so \(G_x^{-1}=G_x^T=G_x\).

For a square based at \(x\), with free axes \(i<j\), set
\[
A^G_{ij}(x)=W_i^G(x)W_j^G(x+e_i),\quad
B^G_{ij}(x)=W_j^G(x)W_i^G(x+e_j),\quad
H^G_{ij}(x)=A^G_{ij}(x)(B^G_{ij}(x))^{-1}.
\]
The finite factorization to test is
\[
A^G_{ij}(x)-B^G_{ij}(x)=(H^G_{ij}(x)-I)B^G_{ij}(x).
\]

## Global sparse verification

The script applies induced block-diagonal gauge matrices to the T386.14 global incidence operators:
\[
D_0^G=G_1D_0G_0^{-1},\qquad D_1^G=G_2D_1G_1^{-1}.
\]
It assembles \(C^G=D_1^GD_0^G\) and checks all 240 face blocks against the gauge-transformed finite-holonomy factor. It separately verifies
\[
C^G_{x,ij}=G_x C_{x,ij}G_{x+e_i+e_j}^{-1}
\]
and support only on the opposite-vertex fibre.

## Scope and epistemic status

- 240 face blocks; 96 non-flat same-block and 144 flat mixed-block faces.
- Gauge matrices are vertex-dependent orthogonal signed diagonal matrices; this is a nontrivial local gauge test, not a constant global conjugation.
- Local transport matrices originate from exact SymPy rational Cayley construction.
- Global sparse assembly and residual comparisons are floating point, with tolerance \(10^{-11}\).
- Classification: NUMERIC_GLOBAL_SPARSE_GAUGE_COVARIANCE.
- No exact rational certificate for the full global matrix, smooth curvature theorem, Bochner–Weitzenböck identity, or continuum limit is claimed.

## Reproduction

\`\`\`bash
python scripts/audits/q6_bgn_global_gauge_covariance.py
\`\`\`
