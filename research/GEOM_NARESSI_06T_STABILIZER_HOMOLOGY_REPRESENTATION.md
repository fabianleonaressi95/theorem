# GEOM-NARESSI-06T — stabilizer representation on the Fano defect homology

## Result

For the 06S incidence complex associated with the selected Fano line
\[
L=\{1,2,3\}\subset \mathbb F_2^3,
\]
the first homology is the permutation module on the three edges of that line:
\[
H_1(K_L;\mathbb F_2)\cong \mathbb F_2^{\{12,13,23\}}.
\]
The line stabilizer \(G_L\cong S_4\) acts through its quotient
\(S_4/V_4\cong S_3\), permuting those three coordinates. The dual
description gives the same permutation representation on \(H^1\).

Consequently, as an \(\mathbb F_2[S_4]\)-module,
\[
H^1(K_L;\mathbb F_2)
=\langle(1,1,1)\rangle\oplus
\{(x_{12},x_{13},x_{23}):x_{12}+x_{13}+x_{23}=0\}.
\]
The first summand is trivial; the second is the natural irreducible
two-dimensional representation of \(S_3\cong GL(2,2)\), inflated to
\(S_4\). In particular, the extension splits.

## Proof from the cell construction

Write the vertices of one channel as \(0,1,\ldots,7\), where 0 is
the zero vector, and let \(L=\{1,2,3\}\). The 1-skeleton is \(K_8\).
For every pair \(i<j\), the triangle
\[
c_{ij}=[0,i]+[i,j]+[j,0]
\]
is a cycle. These 21 cycles form a basis of the cycle space of \(K_8\):
they are the standard basis obtained by choosing the star at 0.

The 06S rule retains a non-Fano triangle precisely when its number of
edges belonging to \(E(L)=\{12,13,23\}\) is even. Therefore:

- If \(ij\notin E(L)\), the triangle \(\{0,i,j\}\) is non-Fano and
  has zero selected-line edges. It is attached, and its boundary kills
  \([c_{ij}]\).
- If \(ij\in E(L)\), the triangle \(\{0,i,j\}\) has exactly one
  selected-line edge. It is omitted, so it does not kill \([c_{ij}]\).
- Every other attached non-Fano triangle has zero selected-line edges:
  a triangle with exactly two vertices in L has exactly one L-edge and
  is omitted; the triple L itself is Fano and is not attached. Thus no
  attached triangle boundary contains any of the three remaining
  star-basis coordinates.

It follows that the three classes \([c_{12}],[c_{13}],[c_{23}]\) are
independent and span the left-factor first homology.

For the right factor, every star triangle \(\{0,i,j\}\) is non-Fano
and attached, since there is no selected defect line in that factor.
These boundaries kill all 21 star-basis cycles. The product squares
identify the fibre copies in the product-complex manner and add no
first-homology generators. Hence the full 06S complex has precisely
the same three-dimensional \(H_1\).

Every element of \(G_L\) fixes 0 and permutes the three nonzero points
of L. Its induced action therefore permutes the three cycles
\(c_{12},c_{13},c_{23}\). The action on the three edges is onto
\(S_3\); its kernel has order four, the Klein group \(V_4\).

## Cohomology and the defect class

In the dual coordinate basis, the defect cohomology class is
\[
[\eta_L]=(1,1,1),
\]
because it evaluates to 1 on each of the three surviving cycles. It is
fixed by the full line stabilizer.

Since 3 is odd, the all-ones vector is not in the even-coordinate-sum
plane. Thus
\[
\mathbb F_2^3
=\langle(1,1,1)\rangle\oplus W_0,
\quad
W_0=\{x_{12}+x_{13}+x_{23}=0\}.
\]
Both summands are invariant under coordinate permutations. The
two-dimensional plane \(W_0\) is the standard irreducible
\(S_3\)-module over \(\mathbb F_2\).

## Status and limits

- **PROVED (structural):** explicit homology basis, stabilizer action,
  factorization \(S_4\to S_3\), and the split decomposition
  \(\mathbf 1\oplus W_0\).
- **EXACT_CERTIFICATE (from 06S):** the 06S bit-packed audit reports
  \(\operatorname{rank}D_1=63\), \(\operatorname{rank}D_2=382\),
  \(\dim H_1=3\), flatness on retained faces, and nontrivial selected
  Wilson loop. Its CI for the corrected head was queued at last check;
  this dossier's structural proof is not a claim that CI passed.
- **OPEN:** identify an additional canonical map from this two-dimensional
  summand to a Cartan coframe subspace or a Majorana/Spin^c sector.
  No such intertwiner is asserted here.

## Consequence for the Cartan comparison

The invariant line is the defect/holonomy direction. The remaining
two-dimensional sector is an irreducible S3 module, not a second
trivial direction. A proposed Cartan triplet must therefore reproduce
this \(1\oplus2\) stabilizer type, or explicitly explain a change of
group/action. A mere equality of dimensions is insufficient.
