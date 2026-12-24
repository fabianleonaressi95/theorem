# T369 — Singer-equivariant Q6-state expansion of the Fano Levi graph

## Construction from the 64 Q6 states

Write a Q6 state as `(x,y) in F_2^3 x F_2^3), and use the diagonal quotient
[
\delta(x,y)=x+y.
]
Its kernel is the eight-state diagonal `x=y`. The remaining 56 states split into
seven fibers
[
F_p=\{(x,y):x+y=p\},\qquad p\in\mathbb F_2^3\setminus\{0\},
]
each of cardinality 8. The seven nonzero vectors are the points of
(PG(2,2)).

Let (mathcal L) be the seven Fano lines. Define a bipartite graph (X_{Q6,F}):
- one vertex for each Fano line (L\in\mathcal L);
- one vertex for each nonkernel Q6 state ((x,y));
- an edge (L\sim(x,y)) exactly when (x+y\in L).

There are 7+56=63 vertices and (7\cdot3\cdot8=168) edges. The target is the
Fano Levi (Heawood) graph with 14 vertices and 21 edges.

## Projection and an explicit section

Define (F_0(L)=L), (F_0(x,y)=x+y), and on edges
[
F_1(L,(x,y))=(L,x+y).
]
With all incidence edges oriented line-to-point/state, the exact identity
[
d_{\rm Levi}F_1=F_0d_{\rm expanded}
]
holds. Every target incidence has exactly eight preimages.

There is also a strict graph section:
[
G_0(L)=L,\qquad G_0(p)=(p,0),\
G_1(L,p)=(L,(p,0)).
]
It satisfies (F_0G_0=I) and (F_1G_1=I), and is equivariant for the same Singer action. Thus the chain map is split-surjective already at graph-chain level, and the induced map
[
H_1(X_{Q6,F};\mathbb Z)\longrightarrow H_1(\mathrm{Heawood};\mathbb Z)
]
is split-surjective. The cycle ranks are 106 and 8, respectively, so its kernel is free of rank 98.

## Singer representation

Use the order-seven Singer matrix (M_A) on (mathbb F_2^3), acting diagonally on ((x,y)), and on each Fano line by its image. The section (p\mapsto(p,0)) commutes with this action.

For a connected graph, the character on (H_1) satisfies
[
\operatorname{tr}(H_1(g))=
\operatorname{tr}(C_1(g))-\operatorname{tr}(C_0(g))+1.
]
Every nonidentity Singer power acts freely on vertices and edges of both graphs. Hence
[
\chi_{H_1(X)}=(106,1,1,1,1,1,1),\qquad
\chi_{H_1(\mathrm{Heawood})}=(8,1,1,1,1,1,1).
]
By the equivariant splitting, the kernel character is
[
(98,0,0,0,0,0,0)=14\,\chi_{\mathbb Q[C_7]}.
]
Consequently
[
H_1(X_{Q6,F};\mathbb Q)\cong
\mathbf1\oplus15\,\mathbb Q[C_7],\quad
H_1(\mathrm{Heawood};\mathbb Q)\cong
\mathbf1\oplus\mathbb Q[C_7],\quad
\ker H_1(F)\cong14\,\mathbb Q[C_7].
]

## Comparison with the bipyramid map (T366–T368)

The bipyramid incidence-graph map of T366–T368 has (H_1)-rank 8 on each side but induced rank 1. The Q6-state expansion map instead has induced rank 8 and an explicit Singer-equivariant section. Thus the Q6-state incidence expansion retains all eight Heawood cycle directions; the bipyramid map retains only its invariant line.

## Scope

This is an exact graph-level construction from the 56 nonkernel Q6 states to the Fano Levi graph. It is **not** a cellular map from the cubical 2-skeleton of Q6 to the bipyramid or to a 2-complex structure on the Fano plane. It does not imply intertwining of the ordinary cubical Hodge Laplacians. The separate Q6 cubical audit shows that ordinary pushforward Hodge intertwining fails; a split-Hodge transfer requires the explicitly adapted metric already audited in `q6_split_hodge_transfer.py`.

Status: exact finite graph construction, chain maps, equivariant section, cycle-rank computation, and rational Singer-character calculation.
