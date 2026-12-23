# T316 — the integral factor-swap lattice as a nonsplit C2 extension

## Structural identification

In each of H3 and H5, the ordered integral basis (z_A,z_B) carries the factor-swap matrix
\[
S=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
This is the rank-two permutation lattice \(\mathbb Z[C_2]\).

There is an exact sequence of integral C2-modules
\[
0\longrightarrow\mathbb Z_{\rm sign}
\xrightarrow{\;1\mapsto(1,-1)\;}
\mathbb Z[C_2]
\xrightarrow{\;(a,b)\mapsto a+b\;}
\mathbb Z_{\rm triv}
\longrightarrow0.
\]
The kernel is the anti-invariant lattice and the quotient is trivial.

## Nonsplitting and extension class

An equivariant section would have to send 1 in the trivial quotient to an invariant vector (n,n) with augmentation 1. But every such augmentation is 2n. Therefore the sequence does not split over Z.

Equivalently,
\[
H^1(C_2,\mathbb Z_{\rm sign})
=\ker(1+g)/\operatorname{im}(g-1)
=\mathbb Z/2\mathbb Z,
\]
and the displayed extension represents its nonzero class.

This explains the determinant-two eigenbasis and the mod-2 Jordan block in one integral module statement: the rational trivial/sign decomposition exists, but it is obstructed integrally by a nonzero 2-torsion extension class. This cohomological 2-torsion is in the extension-class group, **not** torsion in H3 or H5 themselves.

## Status and scope

The matrix, exact sequence, nonsplitting obstruction, and cyclic-group cohomology calculation are EXACT_COMBINATORIAL. The statement concerns the induced C2 action on H3 and H5 of the relative pair
\[
(\partial I^6,\partial I^3_L\times\partial I^3_R).
\]
It does not establish a global Q6 chain equivalence or continuous mechanical kinematics.
