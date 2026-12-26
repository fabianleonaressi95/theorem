# Quotient chain complex of the antipodal cube triangulation

**Status: EXACT_COMBINATORIAL.** This computes the quotient cell structure; it does not identify it with the Fano plane.

## 1. Quotient vertices

Write cube vertices as bit triples. Antipodality is bitwise complement. Choose representatives
\[
A=[000],\quad B=[001],\quad C=[010],\quad D=[011].
\]
There are four vertex-orbits.

## 2. Quotient edges

The twelve cube edges form six antipodal orbits. Their quotient edges are
\[
e_1=AB,\ e_2=AC,\ e_3=AD,\ 
e_4=BC,\ e_5=BD,\ e_6=CD.
\]
The six chosen face diagonals form three further antipodal orbits:
\[
d_1=AD,\qquad d_2=AC,\qquad d_3=AB.
\]
These are distinct 1-cells even though their endpoint pairs repeat edges among the \(e_i\). The quotient is therefore a \(\Delta\)-complex with parallel 1-cells, not an abstract simplicial complex.

Thus there are 4 vertices, 9 edges, and 6 triangular 2-cells.

## 3. Six quotient triangles

With the equivariant diagonal choices specified in cube_sphere_antipodal_cellulation.md, label the six triangle orbits by:
\[
\begin{array}{lll}
T_1=(A,B,D),&T_2=(A,D,C),\\
T_3=(A,B,C),&T_4=(A,C,D),\\
T_5=(A,C,B),&T_6=(A,B,D).
\end{array}
\]
Repeated vertex triples are intentional: the parallel quotient edges distinguish the cells.

Their boundaries are:
\[
\begin{aligned}
\partial T_1&=e_1+e_5+d_1, &
\partial T_2&=d_1+e_6+e_2,\\
\partial T_3&=e_1+e_4+d_2, &
\partial T_4&=d_2+e_6+e_3,\\
\partial T_5&=e_2+e_4+d_3, &
\partial T_6&=d_3+e_5+e_3.
\end{aligned}
\]
All chain groups and boundary coefficients below are over \(\mathbb F_2\).

## 4. Boundary matrices

Order vertices (A,B,C,D), edges (e1,...,e6,d1,d2,d3), and faces (T1,...,T6).

The vertex-edge boundary matrix is
\[
D_1=
\begin{pmatrix}
1&1&1&0&0&0&1&1&1\\
1&0&0&1&1&0&0&0&1\\
0&1&0&1&0&1&0&1&0\\
0&0&1&0&1&1&1&0&0
\end{pmatrix}.
\]
The edge-face boundary matrix is
\[
D_2=
\begin{pmatrix}
1&0&1&0&0&0\\
0&1&0&0&1&0\\
0&0&0&1&0&1\\
0&0&1&0&1&0\\
1&0&0&0&0&1\\
0&1&0&1&0&0\\
1&1&0&0&0&0\\
0&0&1&1&0&0\\
0&0&0&0&1&1
\end{pmatrix}.
\]
Direct multiplication over \(\mathbb F_2\) gives
\[
D_1D_2=0.
\]
The ranks are
\[
\operatorname{rank}D_1=3,\qquad
\operatorname{rank}D_2=5.
\]
Consequently
\[
\dim H_0=4-3=1,\quad
\dim H_1=(9-3)-5=1,\quad
\dim H_2=6-5=1.
\]
This is the expected mod-2 homology of \(\mathbb{RP}^2\). The Euler characteristic is \(4-9+6=1\).

## 5. Interpretation and Fano boundary

This calculation establishes a concrete antipodally invariant six-square/twelve-triangle spherical cellulation and its quotient chain complex. It also exposes an important distinction:

- the quotient is a cellulation of the real projective plane \(\mathbb{RP}^2\);
- the Fano plane is the finite projective plane \(PG(2,\mathbb F_2)\).

The six quotient 2-cells, four quotient vertices, and nine quotient edges do not themselves form the seven-point/seven-line incidence structure of Fano. In particular, the chain complex alone does not supply a canonical seven-element point set.

The next legitimate question is whether a separately defined, geometrically natural construction (for example a kernel, cokernel, or incidence-dual object of these boundary maps, possibly augmented by the original Vesica distinguished circles/poles) produces a seven-point set with the seven XOR lines. No such identification is claimed here.
