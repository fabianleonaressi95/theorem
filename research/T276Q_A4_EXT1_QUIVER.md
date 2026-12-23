# T276-Q — Exact Ext^1 quiver for A4 over GF(2)

**Status: EXACT_CERTIFICATE** (finite group cohomology reduced to exact GF(2) ranks).

## Question

For the two simple modules of (A_4) over (k=\mathbb F_2), compute
\[
\operatorname{Ext}^1_{kA_4}(S_i,S_j)
\cong H^1(A_4,\operatorname{Hom}_k(S_i,S_j)).
\]
Here (S_1=k) is trivial and (S_2) is the two-dimensional simple inflated
from (A_4/V_4\cong C_3). In particular,
\(\operatorname{End}_{kA_4}(S_2)\cong\mathbb F_4\).

## Exact method

Represent (A_4=V_4\rtimes C_3), with (C_3) cycling the three nonzero
elements of (V_4\cong\mathbb F_2^2). The representation (S_2) sends
the (C_3)-generator to
\[
C=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad C^3=I,
\]
and (V_4) acts trivially.

For (M=\operatorname{Hom}_k(S_i,S_j)), the action is
\(g\cdot X=\rho_j(g)X\rho_i(g)^{-1}\). A 1-cocycle is a function
(z:A_4\to M) satisfying
\[
z(gh)=z(g)+g\cdot z(h).
\]
Coboundaries have the form (z(g)=g\cdot X-X). Thus the computation is
\(\dim H^1=\dim Z^1-\dim B^1\), with both dimensions obtained by
Gaussian elimination over GF(2), without floating-point arithmetic.

## Results

| Source (S_i) | Target (S_j) | (dim_{\mathbb F_2} Z^1) | (dim_{\mathbb F_2} B^1) | (dim_{\mathbb F_2}\operatorname{Ext}^1(S_i,S_j)) |
|---|---:|---:|---:|---:|
| (S_1) | (S_1) | 0 | 0 | **0** |
| (S_1) | (S_2) | 4 | 2 | **2** |
| (S_2) | (S_1) | 4 | 2 | **2** |
| (S_2) | (S_2) | 4 | 2 | **2** |

The rank of the cocycle-equation matrix is respectively (12,20,20,44);
the total number of cocycle variables is (12,24,24,48). These ranks,
together with the coboundary ranks, are asserted by the executable audit.

## Quiver/species interpretation

There are no self-extensions at (S_1). Each of the other three Ext spaces
has dimension two over (mathbb F_2). Since (S_2) has endomorphism field
(mathbb F_4), these two-dimensional GF(2) spaces are the expected
one-dimensional (mathbb F_4)-sized arrow spaces in the corresponding
two-vertex species description: one extension direction each way between
the vertices, and one loop at the (S_2) vertex. The orientation convention
depends on whether arrows are read as \(\operatorname{Ext}^1(S_i,S_j)\)
or the opposite; the table fixes the Ext convention explicitly.

This is a species/quiver summary, not a claim that the algebra is a split
basic algebra over \(\mathbb F_2\). The non-split endomorphism field of
(S_2) must be retained.

## Relation to T276-M/P

The calculation is compatible with the previously audited Loewy layers:
\[
P(1): S_1/S_2/S_1,\qquad
P(2): S_2/(2S_1\oplus S_2)/S_2.
\]
The middle radical layers encode the same nonzero extension pattern. The
present audit independently computes (H^1) from the group action, rather
than inferring Ext dimensions only from a Loewy diagram.

## Reproduction

\`\`\`sh
python3 scripts/audits/t276q_a4_ext_quiver.py
python3 -m unittest discover -s tests -p 'test_t276q_a4_ext_quiver.py' -v
\`\`\`

Expected terminal marker: `PASS_T276Q_A4_EXT1_QUIVER`.
