# T-Q6-SHEAF-003 — Exact S6 character decomposition

**Parent:** PR #1880 (S6-equivariant rank-five flat coefficient complex).

## Result

The rank-five coefficient fiber is the standard Specht module \([5,1]\).
This audit computes the exact decomposition of all cochain spaces and
cohomology as representations of the coordinate-permutation group \(S_6\).

The conjugacy classes are indexed by the eleven partitions of 6. For a
permutation of cycle type \(\mu\), let \(c(\mu)\) be its number of cycles,
and let \(m_i(\mu)\) count cycles of length \(i\). The cell-action traces
are computed combinatorially:

\[
\operatorname{tr}_{C^0}(g)=2^{c},\quad
\operatorname{tr}_{C^1}(g)=m_1 2^{c-1},\quad
\operatorname{tr}_{C^2}(g)=\binom{m_1}{2}2^{c-2}-m_2 2^{c-1},
\]
with the first term interpreted as zero when \(m_1<2\). The last negative
term is the orientation reversal of a square whose two coordinate axes
are exchanged. The fiber character is \(m_1-1\).

Irreducible characters are evaluated by the Murnaghan–Nakayama rule, and
inner products are exact integer calculations over all eleven conjugacy
classes. No floating-point linear algebra is used.

## Exact cochain decompositions

Notation: each entry is multiplicity times irreducible dimension.

- \(C^0\) (dimension 320): \(5[6]+15[5,1]+9[4,2]+8[4,1,1]+3[3,3]+4[3,2,1]\).
- \(C^1\) (dimension 960): \(10[6]+26[5,1]+24[4,2]+22[4,1,1]+8[3,3]+16[3,2,1]+6[3,1,1,1]+2[2,2,2]+2[2,2,1,1]\).
- \(C^2\) (dimension 1200): \(5[6]+16[5,1]+21[4,2]+23[4,1,1]+7[3,3]+24[3,2,1]+16[3,1,1,1]+5[2,2,2]+8[2,2,1,1]+4[2,1,1,1,1]\).

## Cohomology decomposition

The 2-skeleton of the 6-cube has \(H^0\cong\mathbb R\),
\(H^1=0\), and \(\dim H^2=111\). With the standard 5D coefficient
fiber this gives dimensions 5, 0, and 555. The equivariant Euler-character
identity gives the exact representation class of \(H^2\):

\[
\begin{aligned}
H^2\cong{}&4[5,1]\oplus6[4,2]\oplus9[4,1,1]\oplus2[3,3]\
&\oplus12[3,2,1]\oplus10[3,1,1,1]\oplus3[2,2,2]\
&\oplus6[2,2,1,1]\oplus4[2,1,1,1,1].
\end{aligned}
\]

The dimensions sum to 555. The decomposition is exact, conditional only on
the standard cubical-topology input \(H^1=0\), \(\dim H^2=111\), and the
equivariant cochain action already defined in T-Q6-SHEAF-002. It is not a
spectral decomposition of a curved connection Laplacian.

## Epistemic status

- **EXACT_REPRESENTATION_THEORETIC_CERTIFICATE:** Murnaghan–Nakayama values,
  class sizes, cochain characters, multiplicities and dimension checks.
- **INPUT_THEOREM:** cubical cohomology of the 2-skeleton, with rank 111 in
  degree two and no degree-one cohomology.
- **OPEN:** decomposition of spectra of the curved covariant Laplacians;
  classification of equivariant gauge classes for non-flat transports.
