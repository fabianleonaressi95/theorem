# Explicit C2 symmetry and Kristall orientation exchange

**Project:** 12 Tree Grid–Kristall  
**Related PR:** #1967  
**Status:** exact algebraic result for the specified involution; geometric realization is CONDITIONAL; canonical edge action remains OPEN.

## 1. The known combinatorial involution

The available canonical datum is the involution on twelve labels
\[
\sigma(i)=13-i,\qquad i=1,\ldots,12.
\]
Its six pairs are
\[
(1,12),(2,11),(3,10),(4,9),(5,8),(6,7).
\]

Let \(E_{ij}\) denote the standard matrix units. Its permutation matrix is
\[
P_\sigma=\sum_{i=1}^{12}E_{i,13-i}.
\]
Equivalently, it is the 12-by-12 anti-identity matrix. Directly,
\[
P_\sigma^2=I_{12},\qquad \det(P_\sigma)=(-1)^{12\cdot11/2}=1.
\]
Thus \(1\mapsto I_{12},\ \sigma\mapsto P_\sigma\) is a representation of \(C_2\) on \(\mathbb R^{12}\).

The eigenspaces are
\[
V_+=\operatorname{span}\{e_i+e_{13-i}:1\leq i\leq6\},
\]
\[
V_-=\operatorname{span}\{e_i-e_{13-i}:1\leq i\leq6\},
\]
and
\[
\mathbb R^{12}=V_+\oplus V_-,\qquad
\dim V_+=\dim V_-=6.
\]
These statements use only the label involution; no geometric coordinates or adjacency assumptions are involved.

## 2. A two-dimensional geometric representation

A natural candidate for the geometric action that reverses spiral orientation is reflection in the horizontal axis:
\[
S=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
It satisfies \(S^2=I_2\), so \(\rho(\sigma)=S\) defines a representation of the same group \(C_2\) on \(\mathbb R^2\).

For
\[
K_+=\sqrt2 R_{\pi/4},\qquad
K_-=\sqrt2 R_{-\pi/4},
\]
the reflection identity \(S R_\theta S=R_{-\theta}\) gives
\[
\boxed{S K_+ S^{-1}=K_-,\qquad S K_- S^{-1}=K_+.}
\]
This is an exact algebraic exchange of the two Kristall orientations.

In coordinates,
\[
K_+=\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad
K_-=\begin{pmatrix}1&1\\-1&1\end{pmatrix}.
\]
Consequently,
\[
K_+K_-=K_-K_+=2I_2,
\]
\[
K_+^2=2R_{\pi/2},\quad K_-^2=2R_{-\pi/2},\quad
K_+^8=K_-^8=16I_2.
\]

## 3. Equivariance condition on oriented edges

Suppose the still-to-be-specified directed edge set has an involution \(e\mapsto\sigma e\). Assign
\[
K_e\in\{K_+,K_-\}
\]
to each oriented edge. With the candidate geometric representation \(S\), equivariance is exactly
\[
K_{\sigma e}=S K_e S^{-1}.
\]
Since conjugation by \(S\) exchanges \(K_+\) and \(K_-\), this condition is equivalent to:
- if \(K_e=K_+\), then \(K_{\sigma e}=K_-\);
- if \(K_e=K_-\), then \(K_{\sigma e}=K_+\).

In particular, an edge fixed by \(\sigma\) cannot carry either \(K_+\) or \(K_-\) under this two-operator assignment: equivariance would require \(K_e=K_-\) and \(K_e=K_+\) simultaneously, which is impossible. A fixed edge would need an operator commuting with \(S\), such as a positive scalar multiple of the identity, or a different edge-operator model.

This is the stabilizer obstruction specialized to the proposed orientation exchange.

## 4. What is proved and what is conditional

**PROVED from the stated label involution**
- \(P_\sigma^2=I_{12}\) and \(\det P_\sigma=1\).
- The label space splits into six symmetric and six antisymmetric directions.
- The displayed matrices \(K_\pm\) obey the exact products and powers above.

**PROVED for the candidate representation \(\rho(\sigma)=S\)**
- Conjugation by \(S\) exchanges \(K_+\) and \(K_-\).
- Equivariance on an edge orbit is equivalent to the orientation-exchange rule above.
- A fixed edge cannot be assigned either of the two distinct operators \(K_\pm\) while preserving this equivariance.

**CONDITIONAL / OPEN**
- The reflection \(S\) is a candidate geometric realization of the combinatorial involution, not yet derived from canonical center coordinates.
- The exact directed edge set and induced permutation of edges have not been supplied.
- Therefore the edgewise equivariance test and the cycle holonomy test cannot yet be evaluated for the canonical 12 Tree Grid.
- No identification of the Lotus geometry with this graph is claimed.

## 5. Exact data needed to close the canonical test

The remaining input is the canonical directed adjacency list (or an incidence diagram with an unambiguous labeling), together with the intended geometric coordinates of the twelve centers. From these one can derive rather than guess the induced edge permutation, test the fixed-edge obstruction, and compute holonomy on a cycle basis.
