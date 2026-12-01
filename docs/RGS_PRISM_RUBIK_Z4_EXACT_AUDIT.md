# Rubik-like permutation action on the 64 hexagrams: exact audit

## Scope and encoding

The six binary line bits are paired into three base-four coordinates:
\[
(b_0,\ldots,b_5)\mapsto
(2b_0+b_1,\;2b_2+b_3,\;2b_4+b_5).
\]
This is a bijection from the 64 bit strings to \(\mathbb Z_4^3\).

The audited abstract permutations are
\[
A(x,y,z)=(y,z,x),\quad
B(x,y,z)=(-x,y,z),\quad
C(x,y,z)=(x+1,y,z)\pmod4.
\]
They are not asserted to be legal face turns of a physical 3x3x3 Rubik cube.

## Exact results

1. \(\operatorname{ord}(A)=3\), \(\operatorname{ord}(B)=2\), \(\operatorname{ord}(C)=4\).
2. The generated group has order 1536 and is
   \[
   \mathbb Z_4^3\rtimes(\mathbb Z_2^3\rtimes C_3),
   \]
   where the signed cyclic coordinate permutations form a subgroup of order 24.
3. With \([A,B]=ABA^{-1}B^{-1}\),
   \[
   [A,B](x,y,z)=(-x,y,-z)\pmod4.
   \]
   It has order 2, fixes 16 states, moves 48 states, and has cycle type \(1^{16}2^{24}\).
4. The action of \(\langle A,B,C\rangle\) on the 64 states is transitive. Thus no nonempty proper subset of the 64 states is invariant under the full group. In particular, a seven-state operator cannot be obtained by simply restricting this 64-dimensional permutation representation to an invariant seven-element subset.
5. The graph of the 6-cube and the nearest-neighbour periodic graph on \(C_4^3\) each have 64 vertices and 192 undirected edges. Under the bit-pair bijection they share 96 edges; each has 96 edges absent from the other. Equal counts do not identify the graphs.
6. If \(D(i)=i-1\), \(I(i)=i+1\), and \(H(i)=i+32\pmod{64}\), then these are all translations of \(\mathbb Z/64\) and commute. Consequently
   \[
   D^7 H I^{31} H D^{23}=I.
   \]
   This index-word is just the unit shift under these definitions; it does not encode the noncommutativity of \(A,B,C\).

## Consequence for the seven-state / \(\kappa_7\) bridge

The Rubik-like action establishes a genuine noncommutative permutation dynamics on 64 states. It does **not** yet define a seven-state representation. A valid next construction must specify one of:

- a seven-point quotient action (a homomorphism to a permutation group on seven labels);
- an invariant seven-dimensional subspace of the 64-dimensional permutation module, with its basis and induced operators;
- an explicitly defined projection/intertwiner from the 64-state module to the six-dimensional centered simplex module.

The current audit does not select one arbitrarily and does not claim the characteristic polynomial of \(\kappa_7\) is realized. The seven non-reference states and the map from the 64-state action to them remain to be defined.

## Reproducibility

Run:
\[
\texttt{python audits/rgs_prism_rubik_z4_exact_audit.py}
\]
The script uses only the Python standard library and exact finite permutation enumeration.
