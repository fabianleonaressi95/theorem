# T316 — factor exchange in characteristic two

## Result

For each of the relative homology groups H3 and H5 of
\[
(X,K)=(\partial I^6,\partial I^3_L\times\partial I^3_R),
\]
the factor exchange has matrix
\[
S=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
in the established integral basis (z_A,z_B). Reducing modulo 2 gives the same matrix, but characteristic two changes its structure.

Put N=S-I. Over F2,
\[
N=\begin{pmatrix}1&1\\1&1\end{pmatrix},
\qquad N^2=0,\qquad \operatorname{rank}N=1.
\]
Consequently
\[
\ker N=\operatorname{im}N
=\langle(1,1)\rangle,
\]
and the two-dimensional module is a single unipotent Jordan block of size 2. Its invariant subspace and coinvariant quotient both have dimension 1. In particular, the order-two action is not semisimple over F2.

The reductions of z_A+z_B and z_A-z_B coincide, because minus equals plus in F2. This is the mod-2 manifestation of the determinant -2 of the integral eigenbasis.

## Integral caution

The index-two sum of the integral plus and minus eigensublattices is a lattice-index statement. It does **not** imply that H3 or H5 has 2-torsion: the groups established in the relative integral homology calculation are free of rank two.

## Exactness and scope

The matrix reduction, nilpotence, rank, kernel/image, and Jordan-block assertions are EXACT_COMBINATORIAL. They concern only the induced factor-swap representation on H3 and H5 of this specified relative pair. They do not prove a global Q6 chain equivalence or continuous mechanical kinematics.
