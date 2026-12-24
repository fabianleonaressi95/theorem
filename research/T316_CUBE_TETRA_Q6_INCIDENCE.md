# T316 — Cube tetrahedra and the 49 mixed Q6 states

## Exact construction

Write the six-dimensional binary cube as
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3.
\]
Choose in each three-dimensional factor the nonzero covector
\[
p(x_1,x_2,x_3)=x_1+x_2+x_3.
\]
For a single factor, the seven nonzero vectors split into
\[
E=\ker(p)\setminus\{0\},\qquad |E|=3,
\]
and
\[
O=p^{-1}(1),\qquad |O|=4.
\]
The four vertices \(\{0\}\cup E\) are one regular tetrahedron among the cube's vertices; the four vertices \(O\) are its complementary regular tetrahedron. The three points of \(E\) are the nonzero points of a Fano line, while \(O\) is the complementary affine plane.

The parity split is **not invariant under all of** \(GL(3,2)\): it depends on the selected nonzero covector. Its stabilizer
\[
P=\{A\in GL(3,2):p\circ A=p\}
\]
has order 24. Its action on the four points of \(O\) is faithful, so \(P\cong S_4\). It preserves both \(E\) and \(O\), acting transitively on each.

## The 49 mixed states

The mixed part of Q6 is
\[
M=(\mathbb F_2^3\setminus\{0\})\times
  (\mathbb F_2^3\setminus\{0\}),
\qquad |M|=7\cdot7=49.
\]
The selected covector in each factor gives four product blocks:
\[
\begin{array}{c|cc}
 & E_R & O_R\\ \hline
E_L & 3\cdot3=9 & 3\cdot4=12\\
O_L & 4\cdot3=12 & 4\cdot4=16
\end{array}
\]
Thus \(49=9+12+12+16\). The group \(P_L\times P_R\cong S_4\times S_4\), of order 576, acts transitively on each of these four blocks; the exact orbit sizes are 9, 12, 12, and 16.

## Incidence graph and its factorization

Make four tetrahedron labels \(L_E,L_O,R_E,R_O\). Each mixed state \((a,b)\) is an edge joining the unique left tetrahedron selected by \(p(a)\) to the unique right tetrahedron selected by \(p(b)\). This is a bipartite multigraph on four tetrahedron labels. Its multiplicity matrix is
\[
N=\begin{pmatrix}9&12\\12&16\end{pmatrix}
 =\begin{pmatrix}3\\4\end{pmatrix}
  \begin{pmatrix}3&4\end{pmatrix}.
\]
In particular \(\det N=0\) and \(\operatorname{rank}_{\mathbb Q}N=1\). The left and right tetrahedron degrees are respectively 21 and 28 (for the 3-point and 4-point classes). Every one of the 49 mixed states has exactly one left and one right incidence.

## Euclidean volume check

For a cube of side \(a\), either regular tetrahedron has edge length \(a\sqrt2\) and volume \(a^3/3\). The script checks this exactly on the cube \(\{-1,1\}^3\): the determinant of three edge vectors has absolute value 16, giving tetrahedron volume \(16/6=8/3\) in a cube of volume 8.

## What this establishes — and what it does not

- **EXACT_CERTIFICATE:** the 3+4 Fano split, the order-24 covector stabilizer, its faithful four-point \(S_4\) action, the four product orbits, the incidence matrix, its rank-one factorization, and the 1/3 volume ratio.
- The construction recovers a natural \(S_4\times S_4\) subgroup of the existing \(GL(3,2)\times GL(3,2)\) action. It also explains why 576 appears: it is the order of the product of the two covector stabilizers.
- The parity split is selected by a covector and is not canonical under the full \(GL(3,2)\) factor. A different nonzero covector gives a conjugate Fano line/complement split.
- The 49 objects are ordered pairs of nonzero vectors, not 49 Euclidean points inside the original cube. This is a product incidence construction, not a spatial embedding of all mixed states.
- This does not identify the central octahedral intersection as a subset of Q6, nor does it identify this incidence structure with the standard Q6 Hamming adjacency or with the previously audited cubical chain complex.

## Reproducibility

Run the following commands:

    python scripts/audits/t316_cube_tetra_q6_incidence.py
    python -m unittest discover -s tests -p 'test_t316_cube_tetra_q6_incidence.py' -v

The audit uses only the Python standard library and exact arithmetic.
