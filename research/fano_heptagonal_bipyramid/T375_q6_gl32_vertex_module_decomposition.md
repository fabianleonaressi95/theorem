# T375 — Rational representation decomposition of the 63-vertex Q6–Fano graph

## 1. The invariant splitting from T373

Let X be the expanded incidence graph: seven Fano-line vertices and 56 Q6 states (x,y) with x+y nonzero. The map J from the 14 Heawood vertices into functions on X is the isometric, fiber-constant lift of T373.

The full group G=GL(3,2) acts on lines and diagonally on Q6 states. T374 proves J is G-equivariant. Thus the vertex permutation module splits as a G-module:
Q[V(X)] = im(J) ⊕ W,
where im(J) is the 14-dimensional Heawood vertex module and W is the 49-dimensional orthogonal complement of zero-sum fluctuations in the seven eight-state fibers.

## 2. Character of the 49-dimensional complement

Identify a fiber over p with x in F_2^3 by (x,y)=(x,x+p). The stabilizer action is x maps to gx. For g in G, let k=dim ker(g-I).

A fiber contributes to the trace of W only when its base point p is fixed by g. There are 2^k-1 fixed nonzero points. On the augmentation subspace of the eight-element fiber, the trace is the number of fixed x minus one, namely 2^k-1. Therefore
chi_W(g)=(2^k-1)^2.

The conjugacy classes of PSL(2,7) have sizes 1,21,56,42,24,24 and element orders 1,2,3,4,7,7. The corresponding fixed-space dimensions k are 3,2,1,1,0,0. Hence
chi_W = (49,9,1,1,0,0).

## 3. Irreducible decomposition

Use the rational-valued irreducible characters of degrees 1,6,7,8, whose values on the six classes are:

| Degree | 1A | 2A | 3A | 4A | 7A | 7B |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 6 | 6 | 2 | 0 | 0 | -1 | -1 |
| 7 | 7 | -1 | 1 | -1 | 0 | 0 |
| 8 | 8 | 0 | -1 | 0 | 1 | 1 |

The remaining two irreducible characters have degree 3 and are complex conjugates; their inner products with chi_W vanish (the order-7 values of chi_W are zero, and the contributions from the first four classes cancel).

Character inner products give:
- multiplicity of degree 1: (49+21·9+56+42)/168 = 2;
- degree 6: (6·49+21·2·9)/168 = 4;
- degree 7: (7·49−21·9+56−42)/168 = 1;
- degree 8: (8·49−56)/168 = 2.

Thus, over the splitting field and also over Q for these rational constituents,
W ≅ 2·1 ⊕ 4·6 ⊕ 1·7 ⊕ 2·8,
with dimension 2+24+7+16=49.

## 4. Heawood and full 63-vertex modules

The seven-point permutation module has character (7,3,1,1,0,0)=1+6. The seven-line permutation module is isomorphic to it (Fano point-line duality), so
Q[V(H)] ≅ 2·1 ⊕ 2·6.

Combining with W:
Q[V(X)] ≅ 4·1 ⊕ 6·6 ⊕ 1·7 ⊕ 2·8,
whose dimension is 4+36+7+16=63.

This also gives the multiplicity of the trivial representation as four: one constant mode on the connected Heawood component's two vertex types (line/point modules each contribute one), plus two invariant directions in the fiber-fluctuation complement.

## 5. Spectral meaning and limits

The decomposition is G-equivariant and refines the T373 invariant splitting. Since the normalized adjacency and normalized Laplacian commute with G, they preserve the isotypic components. Schur's lemma constrains their action on multiplicity spaces; it does not by itself make the operator scalar on a repeated isotypic component.

The 49-dimensional W is not homology and is not the harmonic sector of the cubical 2-skeleton. It is the orthogonal complement to the fiber-constant Heawood lift in the expanded incidence-graph vertex representation. No identification with the ordinary cubical Hodge Laplacian is claimed.
