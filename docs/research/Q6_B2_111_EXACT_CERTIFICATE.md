# Exact certificate: \(b_2=111\) for the 2-skeleton of the 6-cube

**Status: EXACT_CERTIFICATE** for the standard cubical 2-skeleton of \(I^6\), with integral cellular chains and ranks computed exactly over \(\mathbb Q\).

## Definition

Let \(I^6=[0,1]^6\) with its standard cubical cellulation. Let \(K=I^{6,(2)}\) denote its 2-skeleton: all vertices, edges and square faces are retained, and no 3-cells are attached. This definition matters. The graph alone has no second homology, while the full cube is contractible.

The cell counts are
\[
f_0=2^6=64,\qquad
f_1=6\,2^5=192,\qquad
f_2=\binom 62 2^4=240,\qquad
f_3=\binom 63 2^3=160.
\]

## Oriented boundary convention

Vertices are bit strings \(v\in\{0,1\}^6\). An edge \((v;i)\), with \(v_i=0\), is oriented from \(v\) to \(v+e_i\). A square \((v;i,j)\), with \(i<j\) and \(v_i=v_j=0\), is oriented by \(e_i\wedge e_j\). Its boundary is
\[
\partial_2(v;i,j)
=(v+e_i;j)-(v;j)-(v+e_j;i)+(v;i).
\]
A 3-cell is oriented by \(e_i\wedge e_j\wedge e_k\), \(i<j<k\), and its boundary is the alternating sum of its upper and lower square faces. These conventions fix every matrix entry, including signs.

## Exact rank certificate

The reproducible script constructs the matrices \(D_1,D_2,D_3\) with integer entries and computes their ranks over \(\mathbb Q\) using sparse Gaussian elimination with exact rational arithmetic. It also checks both chain identities.

\[
\begin{array}{c|c|c}
\text{map}&\text{matrix size}&\text{exact rank}\\
D_1:C_1\to C_0&64\times192&63\\
D_2:C_2\to C_1&192\times240&129\\
D_3:C_3\to C_2&240\times160&111
\end{array}
\]
The chain identities are \(D_1D_2=0\) and \(D_2D_3=0\).

For the 2-skeleton, \(C_3=0\), so
\[
b_2(K)=\dim\ker D_2
=240-\operatorname{rank}D_2
=240-129=\boxed{111}.
\]
Also \(\operatorname{rank}D_1=63\), hence \(b_1=192-63-129=0\), and
\[
\chi(K)=64-192+240=112=1-0+111.
\]

If the standard 3-cells are attached, then
\[
b_2(I^6)=240-129-111=0.
\]
Thus 111 is the second Betti number of the **2-skeleton**, not of the full 6-cube. The 160 three-cells kill the 111 independent 2-cycles; the remaining 49 three-cell boundary relations are dependent.

## Reproduction

```bash
python3 scripts/audit_q6_b2_111_exact.py
python3 -m pytest tests/test_q6_b2_111_exact.py
```

The script uses only the Python standard library. The certificate is exact over \(\mathbb Q\); it does not use floating-point rank tolerances.

## Scope

## Match with the repository's Q6 definition

This is the repository's Q6 carrier, not merely a model with the same cell counts. The canonical construction in `scripts/audit_q6_cubical_chain_complex.py` defines a six-bit binary vertex, Hamming-one edges, and k-cells by choosing k free bit positions and fixing the remaining bits; its companion specification is `research/Q6_CUBICAL_CHAIN_COMPLEX_AUDIT_2026-11-27.md`. That is precisely the standard cubical cell structure on the six-cube used here. The repository's `scripts/audit_q6_full_cubical_hodge.py` independently constructs the same cubical incidence maps and computes their ranks exactly with SymPy; `tests/test_q6_full_cubical_hodge.py` checks the cell counts, ranks, chain identities, and full-complex Betti numbers.

Therefore the identification is established: the repository's 64-vertex, 192-edge, 240-square Q6 carrier is the 2-skeleton of the six-cube, and its second Betti number is exactly 111. This statement does not assert that the full cubical 6-complex has b2=111: its 160 three-cells kill those classes, and its full Betti vector is (1,0,0,0,0,0,0).