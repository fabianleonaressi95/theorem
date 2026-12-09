# Q6–PSU operator intertwiner: reducing-subspace and joint-spectrum test

**Status:** exact obstruction for the natural scalar graph models. The six-state D6 correspondence remains a representation-level result only.

## 1. The six-state orbit is not Q6-Laplacian invariant

Consider
\[
\mathcal O=\{000111,001110,011100,111000,110001,100011\}.
\]
The six words form an orbit under cyclic permutation of the six coordinate positions. However, no two distinct words in this set have Hamming distance one. Consequently, every Q6 graph neighbor of every orbit vertex lies outside \(\mathcal O\).

For the Q6 adjacency matrix \(A\), the orthogonal projection \(P_{\mathcal O}\) therefore satisfies
\[
(I-P_{\mathcal O})A P_{\mathcal O}\ne0.
\]
The same is true for the graph Laplacian \(L=6I-A\). Thus the six-dimensional coordinate-orbit span is not invariant, hence not reducing, for the Q6 graph Laplacian. Its D6 half-turn representation cannot by itself be promoted to a Q6 graph-operator intertwiner.

## 2. Natural 128-dimensional scalar comparison

To remove the elementary dimension mismatch, compare two 128-dimensional spaces.

**Q6 doubled space**
\[
\mathcal H_Q=\ell^2(V(Q_6))\oplus\ell^2(V(Q_6)),
\quad L_Q=L_{Q_6}\oplus L_{Q_6},
\]
with antipodal involution \(J_Q=J\oplus J\), acting on the base vertices in each copy.

**PSU scalar double cover**
\[
\mathcal H_P=\ell^2(V(Q_6)\times\{+,-\}),
\quad L_P=L_{Q_6}\oplus L_{Q_6},
\]
with deck exchange \(\tau_P(f_+,f_-)=(f_-,f_+)\).

Both spaces have dimension 128 and both involutions commute with their Laplacians. Equal dimensions alone, however, do not imply simultaneous unitary equivalence.

## 3. Joint spectral multiplicities

For the six-cube,
\[
\operatorname{spec}(L_{Q_6})=\{2k:k=0,\ldots,6\},
\qquad m_k=\binom6k.
\]
On a Walsh character indexed by \(S\subseteq\{1,\ldots,6\}\), the antipodal complement acts by \((-1)^{|S|}\). Therefore on the doubled Q6 space, at eigenvalue \(2k\), only the parity \((-1)^k\) occurs, with multiplicity \(2\binom6k\).

On the PSU double cover, the deck exchange acts on the independent sheet factor. At every eigenvalue \(2k\), both deck parities occur, each with multiplicity \(\binom6k\).

| k | Q6 doubled: J-even | Q6 doubled: J-odd | PSU: τ-even | PSU: τ-odd |
|---:|---:|---:|---:|---:|
| 0 | 2 | 0 | 1 | 1 |
| 1 | 0 | 12 | 6 | 6 |
| 2 | 30 | 0 | 15 | 15 |
| 3 | 0 | 40 | 20 | 20 |
| 4 | 30 | 0 | 15 | 15 |
| 5 | 0 | 12 | 6 | 6 |
| 6 | 2 | 0 | 1 | 1 |

A unitary \(U\) satisfying both
\[
UL_QU^{-1}=L_P,
\qquad UJ_QU^{-1}=\tau_P
\]
would preserve every joint eigenspace multiplicity. The table contradicts this. Hence **no such simultaneous unitary intertwiner exists for these natural scalar models**.

## 4. What remains possible

This obstruction does not rule out:
- a different Q6 involution acting on an additional internal factor;
- a different PSU operator whose joint spectral data match;
- a carefully selected pair of equal-dimensional reducing subspaces with matching joint spectra;
- a non-unitary or quotient/intertwining construction, provided its mathematical category and kernel are specified.

Any proposed replacement must state its Hilbert spaces, inner products, operators, involutions, and domains before testing an intertwiner. A similarity based only on the six-state permutation is insufficient.

## 5. Reproducible audit

Run:
\[
\texttt{python audits/rgs\_ideal\_q6\_joint\_spectrum\_obstruction.py}
\]
and
\[
\texttt{python -m pytest tests/test\_rgs\_ideal\_q6\_joint\_spectrum\_obstruction.py -q}.
\]

The script checks the orbit leakage and joint multiplicities using exact integer combinatorics. No numerical diagonalization is required.
