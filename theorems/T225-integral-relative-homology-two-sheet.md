# T225 — Integral relative homology of the two-sheet Q6 target

**Status:** EXACT INTEGRAL CERTIFICATE  
**Depends on:** T223, T224  
**Audit:** \`audits/q6_t225_relative_homology.py\`  
**Scope:** the cellular pair \((D,A_0)\), equivalently the original relative pair \((K,A)\) under the T224 subdivision equivalence. No sphere, torus, or continuum throat is asserted.

## 1. Statement

Let \(K\) be the two-skeleton of the six-dimensional cube and let \(A\subset K\) be the lower induced subcomplex consisting of cells all of whose vertices have Hamming weight at most \(3\). Let \((D,A_0)\) be the T224 two-sheet subdivision pair. Then, with integer coefficients,
\[
H_k(D,A_0;\mathbb Z)\cong
\begin{cases}
\mathbb Z^{91},&k=2,\\
0,&k\ne2.
\end{cases}
\]
In particular, \(H_1(D,A_0;\mathbb Z)=0\), including absence of torsion.

## 2. Relative chain dimensions

The relative 0-cells are precisely the vertices of weight \(4,5,6\):
\[
\binom64+\binom65+\binom66=15+6+1=22.
\]
A relative edge is a cube edge not contained in \(A\). There are \(60\) edges from weight \(3\) to \(4\), \(30\) from \(4\) to \(5\), and \(6\) from \(5\) to \(6\), hence \(96\).

There are \(240\) square faces in \(K\), of which \(75\) lie entirely in \(A\). Thus there are \(165\) relative 2-cells. Therefore
\[
(C_2,C_1,C_0)\cong
(\mathbb Z^{165},\mathbb Z^{96},\mathbb Z^{22}).
\]

## 3. Exact boundary certificate

Enumerate vertices lexicographically, orient each cube edge from its 0-endpoint to its 1-endpoint, and orient each square by
\([v_{00},v_{10},v_{11},v_{01}]\). Quotient out cells belonging to \(A\). This gives integer matrices
\[
\partial_1\in M_{22\times96}(\mathbb Z),\qquad
\partial_2\in M_{96\times165}(\mathbb Z),
\]
and direct enumeration verifies
\[
\partial_1\partial_2=0.
\]

The audit exhibits:
- a \(22\times22\) minor of \(\partial_1\), using columns
  \[
  (0,1,2,3,4,6,7,9,10,12,13,14,17,20,23,25,28,31,33,36,38,40),
  \]
  with determinant \(-1\);
- a \(74\times74\) minor of \(\partial_2\), using the row and column indices encoded in the audit, with determinant \(+1\).

Consequently \(\operatorname{rank}\partial_1=22\). Since \(\partial_1\partial_2=0\), the rank of \(\partial_2\) is at most \(96-22=74\); the displayed unimodular minor gives the reverse inequality. Hence
\[
\operatorname{rank}\partial_1=22,\qquad
\operatorname{rank}\partial_2=74.
\]

## 4. Why \(H_1\) vanishes over the integers

The determinant-one maximal minor of \(\partial_2\) implies that \(\operatorname{im}\partial_2\) is a primitive sublattice of \(\mathbb Z^{96}\): the gcd of its maximal minors is \(1\). Also \(\ker\partial_1\) is primitive in \(\mathbb Z^{96}\), since it is the kernel of a homomorphism to the torsion-free group \(\mathbb Z^{22}\).

We have
\[
\operatorname{im}\partial_2\subseteq\ker\partial_1
\]
and both subgroups have rank \(74\). Since both are primitive, the inclusion is equality. Therefore
\[
H_1=\ker\partial_1/\operatorname{im}\partial_2=0
\]
integrally. This is stronger than a rational-rank calculation and excludes hidden finite torsion.

Finally, \(\ker\partial_2\) is a subgroup of a free abelian group, hence free, of rank \(165-74=91\). Thus \(H_2\cong\mathbb Z^{91}\), and \(H_0=0\).

## 5. Transport to the two-sheet target

T224 establishes that the subdivision map is a chain-homotopy equivalence of pairs
\[
(K,A)\simeq(D,A_0).
\]
The above integral homology calculation therefore transfers unchanged to \((D,A_0)\). The 90 shared equatorial diagonals remain present in \(D\); they are not collapsed in this relative calculation.

## 6. Reproducibility and limits

The audit builds the relative boundary matrices from the finite cube, checks the chain identity entrywise, and computes the two stated determinants by fraction-free Bareiss elimination over \(\mathbb Z\). It uses no floating-point rank tolerance.

The rank \(91\) is the rank of the relative 2-homology group of this pair. It is not the homology of the interface graph \(J(6,3)\), does not make that graph a 2-sphere, and does not by itself identify a PSU continuum throat or a toroidal quotient.
