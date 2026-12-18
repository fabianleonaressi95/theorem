# Balanced relative-boundary family on Q6 (v0.1)

## Construction

Write \(Q_6=\mathbb F_2^3\oplus\mathbb F_2^3\), with coordinates
\(T_L=(x_0,x_1,x_2)\) and \(T_R=(x_3,x_4,x_5)\).
For \(s\in\{2,4,6\}\), select \(s/2\) coordinates from each factor:
\[
S_s=\{0,\ldots,s/2-1\}\cup
\{3,\ldots,3+s/2-1\}.
\]
Define two disjoint subcubes
\[
A_0(s)=\{x:x_i=0\text{ for all }i\in S_s\},\qquad
A_1(s)=\{x:x_i=1\text{ for all }i\in S_s\},
\]
and \(A_s=A_0(s)\sqcup A_1(s)\). The pair is invariant under the
factor exchange \(T_L\leftrightarrow T_R\).

Use qubits on relative edges of \(C_*(Q_6,A_s;\mathbb F_2)\), with
\[
H_X=\partial_1,\qquad H_Z=\partial_2^{\mathsf T}.
\]
The CSS commutation relation follows from \(\partial_1\partial_2=0\).

## Family formula

Each component \(A_i(s)\) is a \((6-s)\)-cube. Its number of edges is
\((6-s)2^{5-s}\). Removing the edges contained in both boundary components
therefore gives
\[
n(s)=192-2(6-s)2^{5-s}
=192-(6-s)2^{6-s}.
\]

Since \(Q_6\) is contractible and \(A_s\) has exactly two connected
components, the long exact sequence of the pair gives
\[
H_1(Q_6,A_s;\mathbb F_2)\cong
\widetilde H_0(A_s;\mathbb F_2)\cong\mathbb F_2.
\]
Thus every member encodes one logical qubit.

A relative logical Z representative is a path joining the two boundary
components. It must change all s selected coordinates, and a path changing
only those coordinates exists. Hence
\[
d_Z(s)=s.
]

For the Z distance, fix an assignment of the \(6-s\) free coordinates.
The vertices with that assignment form a copy of \(Q_s\), containing one
vertex of each boundary component. These \(2^{6-s}\) fibers are vertex-
disjoint and their selected-coordinate edges are pairwise disjoint. Every
edge cut separating \(A_0(s)\) from \(A_1(s)\) must cut each fiber at
least s edges, because the edge connectivity of \(Q_s\) is s. Conversely,
removing the s selected-coordinate edges incident to the A0 endpoint in
each fiber separates the two boundary sets. Therefore
\[
d_X(s)=s2^{6-s}.
\]
For the three balanced values s=2,4,6, this gives
\[
d(s)=\min(d_X,d_Z)=s.
\]

The resulting parameter family is
\[
\boxed{
[[128,1,2]],\quad [[184,1,4]],\quad [[192,1,6]].
}
\]

## Exact audit output

The script independently computes the relative cell counts, all relative
boundary ranks over \(\mathbb F_2\), and the integral min-cut for each case.

| s | Relative cell counts C0,...,C6 | Boundary ranks rank(∂1),...,rank(∂6) | CSS parameters |
|---:|---|---|---|
| 2 | (32,128,192,144,58,12,1) | (32,95,97,47,11,1) | [[128,1,2]] |
| 4 | (56,184,238,160,60,12,1) | (56,127,111,49,11,1) | [[184,1,4]] |
| 6 | (62,192,240,160,60,12,1) | (62,129,111,49,11,1) | [[192,1,6]] |

## Interpretation and limitations

This gives a controlled family of L/R-exchange-invariant relative CSS
boundary conditions. Increasing s increases the distance in this six-cube
family, at the cost of increasing the number of edge qubits. The s=4 member
is the previously audited balanced four-coordinate construction; s=6 is
the antipodal-vertex construction. With H_X=∂1 and H_Z=∂2^T, logical-X
representatives are relative cuts and logical-Z representatives are relative
paths. With the convention H_X=∂1 and
H_Z=∂2^T, logical-X representatives are relative cuts and logical-Z
representatives are relative paths.

These are relative codes on edge qubits, not a construction of an encoding
isometry from the 64-dimensional vertex Hilbert space \(\mathbb C[Q_6]\).
No physical implementation, noise threshold, or fault-tolerant protocol is
established.

## Epistemic status

- Family formulas for n, dX, and dZ: **PROVED** by subcube counting and
  disjoint-fiber edge-connectivity.
- Relative boundary ranks and integral min-cuts: **EXACT_CERTIFICATE** when
  the committed regression workflow passes.
- One encoded logical qubit: **PROVED** by the long exact sequence of the pair.
- Encoding map from \(\mathbb C[Q_6]\): **OPEN**.
- Physical implementation and fault tolerance: **OPEN**.
