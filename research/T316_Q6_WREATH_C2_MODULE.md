# T316 — Q6 factor exchange and the 60-dimensional quotient as a C2-module

## 1. The extended finite-state symmetry

Let
\[
H=GL(3,2),\qquad G=H\times H,\qquad
X=\mathbb F_2^3\times\mathbb F_2^3.
\]
The direct product acts coordinatewise on the 64 states. The coordinate exchange
\[
S(x,y)=(y,x)
\]
normalizes this action and satisfies
\[
S(g,h)S=(h,g).
\]
It is not in the direct product, since it exchanges the two distinct 7-point orbits. Therefore the generated faithful permutation group is
\[
(H\times H)\rtimes C_2=H\wr C_2
\]
of order
\[
2\cdot168^2=56,448.
\]

This is an action on the finite state set, not a claim that arbitrary GL(3,2) transformations are cubical automorphisms of the relative pair used in T316.

## 2. The 60-dimensional quotient under the exchange

Over \(\mathbb F_2\), let \(R=\mathbb F_2[X]\), and let \(Inv\) be the four-dimensional subspace spanned by the indicators of the four \(G\)-orbits of sizes \(1,7,7,49\). The quotient is
\[
Q=R/Inv,\qquad \dim Q=60.
\]
The exchange preserves \(Inv\), so it induces an involution on \(Q\).

In characteristic two put \(N=S-I=S+I\). The exact rank calculation gives
\[
\operatorname{rank}(N|_R)=28,\qquad
\operatorname{rank}(N|_{Inv})=1,
\]
and, using
\[
\operatorname{rank}(N|_Q)
=\dim((NR+Inv)/Inv)
=\dim(NR+Inv)-4,
\]
we obtain
\[
\operatorname{rank}(N|_Q)=27.
\]
The quotient dimension is 60 and \(N^2=0\). Thus its Jordan type is
\[
\boxed{J_2^{\oplus27}\oplus J_1^{\oplus6}.}
\]
Equivalently, as an \(\mathbb F_2[C_2]\)-module,
\[
Q\cong \mathbb F_2^{\oplus6}
\oplus \mathbb F_2[C_2]^{\oplus27},
\]
where \(J_1\) is the trivial module and \(J_2\) is the regular indecomposable module.

## 3. Connection to the T316 relative homology modules

For each of \(H_3\) and \(H_5\) of the relative pair
\[
(\partial I^6,\partial I^3_L\times\partial I^3_R),
\]
T316 establishes the integral swap lattice
\[
\mathbb Z[C_2]
\]
with basis \((z_A,z_B)\). Its reduction modulo two is one size-two Jordan block:
\[
N=\begin{pmatrix}1&1\\1&1\end{pmatrix},
\qquad N^2=0,\quad\operatorname{rank}N=1.
\]
Hence each reduced T316 module is isomorphic, **as an abstract \(\mathbb F_2[C_2]\)-module**, to one of the 27 regular summands occurring in \(Q\).

This is a genuine common module type and a precise bridge between the two calculations. It is not a canonical inclusion of T316 homology into Q. Nor does it give the relative cubical chain complex an action of \(GL(3,2)\times GL(3,2)\): that would require a separate chain-level construction preserving its cells and boundaries.

## 4. Exactness and scope

The normalizing relation, group order, orbit sizes, induced quotient action, rank 27, and Jordan type are checked by an exhaustive finite-state audit using exact bit arithmetic over \(\mathbb F_2\). Status: **EXACT_COMBINATORIAL**.

The T316 comparison uses the already established exact integral factor-swap matrix on \(H_3,H_5\). The conclusion is only an isomorphism of abstract modules for the common subgroup \(C_2\), not a natural geometric or \(G\)-equivariant identification.
