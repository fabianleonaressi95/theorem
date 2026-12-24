# T370 — Explicit integral basis of the 98-dimensional Q6–Heawood kernel

## Why Heawood?

The Heawood graph is the Levi (incidence) graph of the Fano plane. Its two
vertex classes are the seven Fano points and seven Fano lines; an edge joins
a point to a line exactly when the point lies on that line. It has 14 vertices,
21 edges, is 3-regular and bipartite, has girth 6 and diameter 3. Its cycle
rank is
[
\beta_1=|E|-|V|+1=21-14+1=8.
]
There are no 4-cycles because two distinct Fano points determine exactly one
line. A 6-cycle corresponds to three non-collinear points and the three lines
joining them. The graph is the smallest cubic graph of girth 6 (the
degree-3, girth-6 Moore graph).

## The 98 kernel cycles

In T369 the Q6-state incidence graph has 63 vertices and 168 edges. The
Heawood graph has 14 vertices and 21 edges. The Singer-equivariant graph
projection has the strict section (p\mapsto(p,0)), so its induced map on
(H_1) is split-surjective. The cycle ranks are 106 and 8; the kernel rank is
98.

T370 makes the kernel basis explicit and integral:

1. Choose a deterministic spanning tree (T_H) of Heawood (13 edges).
2. Lift its 13 edges through the section (p\mapsto(p,0)).
3. Attach each of the other 49 Q6-state vertices by one incident edge. This
   gives a source spanning tree with 62 edges.
4. The 106 non-tree edges give the integral fundamental-cycle basis of the
   source. Exactly 8 are lifts of Heawood non-tree edges; the other 98 are
   extra chords.
5. For each extra chord (e), let (z_e) be its fundamental cycle. Define
   [
   k_e=z_e-G_*(F_*z_e).
   ]
   Then (F_*k_e=0). Its coefficient on its own extra chord is 1 and on
   every other extra chord is 0. Thus the 98 vectors are independent and
   form a full (mathbb Z)-basis of the kernel.

This identity block is an integral certificate: no rational denominator
clearing or unverified saturation claim is involved.

## Singer matrix

The code applies the order-seven Singer permutation to each of the 98 cycles.
Because the kernel is invariant, the moved cycle is rewritten in the kernel
basis by reading its 98 extra-chord coefficients. The resulting integer
matrix (S_{98}\in GL(98,\mathbb Z)) is checked by exact arithmetic:
[
S_{98}^{7}=I_{98}.
]
The character is expected to be
[
\chi=(98,0,0,0,0,0,0),
]
i.e. fourteen copies of the regular rational representation
(mathbb Q[C_7]). The tests compare the computed traces with this character.

## Scope

All groups here are graph homology groups of the Q6-state incidence graph and
the Heawood graph. This is not a map from the cubical 2-skeleton of Q6 and
does not identify the 98 cycles with 2-cycles of the cube. It does not imply
ordinary cubical Hodge-Laplacian intertwining.
