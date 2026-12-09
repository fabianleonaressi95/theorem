# Exact obstruction to an equivariant seven-state quotient

## Scope

This audit continues the abstract action on the 64 states encoded by
\(\mathbb Z_4^3\). It does not identify the generators with legal moves of a
physical 3x3x3 Rubik cube.

The generators are
\[
A(x,y,z)=(y,z,x),\quad
B(x,y,z)=(-x,y,z),\quad
C(x,y,z)=(x+1,y,z)\pmod 4.
\]
Exact closure gives
\[
|G|=|\langle A,B,C\rangle|=1536=2^9\cdot3,
\]
and the action on the 64 states is transitive.

## No equivariant map onto seven points

Suppose there were a surjective equivariant map
\[
\pi:\mathbb Z_4^3\longrightarrow X,\qquad |X|=7,
\]
where \(X\) is a \(G\)-set. Since the source action is transitive, its
equivariant image must also be transitive. Orbit-stabilizer would then imply
\[
7=|X|=|G|/|G_x|,
\]
so \(7\mid |G|\). But \(|G|=1536\) and \(7\nmid1536\), a contradiction.

Therefore there is **no equivariant seven-point quotient** of this particular
64-state action. This is stronger than merely observing that no invariant
seven-element subset exists: it rules out every transitive seven-point
equivariant image, including quotients defined by a seven-block invariant
partition.

## Exact commutator spectrum

With the convention \([A,B]=ABA^{-1}B^{-1}\),
\[
[A,B](x,y,z)=(-x,y,-z)\pmod4.
\]
It has cycle type \(1^{16}2^{24}\), hence
\[
\chi_{[A,B]}(s)=(s-1)^{40}(s+1)^{24}
\]
on the 64-dimensional permutation module. On the centered subspace
\(\mathbf1^\perp\), remove the constant +1 eigenvector:
\[
\chi_{[A,B]|_{\mathbf1^\perp}}(s)
=(s-1)^{39}(s+1)^{24}.
\]

## What this does and does not settle

This no-go result excludes a canonical **equivariant seven-point quotient**
from the full group action. It does **not** exclude:
- a six-dimensional invariant subspace of the centered 63-dimensional
  permutation module;
- a seven-dimensional invariant subspace containing the constant vector;
- a non-equivariant compression defined by additional, independently
  justified structure;
- a different subgroup or a different action derived from the two
  opposite orderings.

No map \(\Pi: \mathbb R^{64}\to\mathbb R^7\), no 6D intertwiner, and no
operator with characteristic polynomial
\[
x^6-249x^4+171x^2-27
\]
is claimed here. The next valid task is to construct and certify an actual
invariant subspace/intertwiner, or to recover the independent second
ordering and derive its action before defining a compression. The target
polynomial must remain an output of that construction, not an imposed
constraint.
