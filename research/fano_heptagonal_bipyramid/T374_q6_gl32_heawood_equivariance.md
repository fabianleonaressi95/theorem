# T374 — Full GL(3,2)-equivariance of the Q6–Heawood normalized-Laplacian lift

## The action

Let V=F_2^3\{0}, let the Fano lines be triples {a,b,a+b}, and write Q6 states as (x,y) in F_2^3 x F_2^3 with delta(x,y)=x+y. The group GL(3,2) acts diagonally:
- on points: p maps to g p;
- on lines: L maps to gL={gp:p in L};
- on Q6 states: (x,y) maps to (gx,gy).

Linearity gives the key identity
delta(gx,gy)=gx+gy=g(x+y)=g delta(x,y).
Thus g maps the eight-element fiber over p bijectively to the eight-element fiber over gp.

## Equivariance of J

Recall the isometric embedding from T373:
(Jf)(L)=f(L), and (Jf)(x,y)=f(delta(x,y))/sqrt(8) for delta(x,y) nonzero.

Let U_H(g) and U_X(g) be the permutation representations on functions on the Heawood graph and expanded graph, respectively (with the same convention for pullback). The line formula is immediate from gL. On state vertices:
J(U_H(g)f)(x,y)
= (U_H(g)f)(delta(x,y))/sqrt(8)
= f(g^{-1}delta(x,y))/sqrt(8)
= f(delta(g^{-1}x,g^{-1}y))/sqrt(8)
= (U_X(g)Jf)(x,y).
Hence
J U_H(g)=U_X(g) J for every g in GL(3,2).

## Equivariance of normalized operators

The action preserves incidence and vertex degrees (source degrees 24 on line vertices and 3 on state vertices; target degrees 3). Therefore the permutation actions commute with symmetric normalized adjacency:
U_X(g)N_X=N_XU_X(g), and U_H(g)N_H=N_HU_H(g).
Together with T373's N_XJ=JN_H, this gives a GL(3,2)-equivariant intertwiner. Subtracting from identity yields the same statement for normalized Laplacians:
Lnorm_X J=J Lnorm_H,
and J is an intertwiner of GL(3,2)-representations.

This is stronger than Singer C7-equivariance: Singer is a subgroup of GL(3,2), while the present proof covers all 168 elements.

## Exhaustive finite certificate

The audit enumerates all triples of nonzero binary column vectors and retains exactly those of binary rank three. This constructs all 168 invertible 3x3 matrices over F2. For every matrix it checks:
- permutation of the seven nonzero points and seven Fano lines;
- delta(gx,gy)=g delta(x,y) on all 56 nonzero states;
- preservation of every expanded incidence test (all 168 source edges per group element);
- point and line transitivity, with stabilizer size 24.

The test suite checks the group order, orbit sizes, stabilizers, 9,408 state/fiber identities, and 28,224 incidence-preservation checks.

## Scope

T374 upgrades the symmetry statement for the graph-normalized operator of T373 from the Singer subgroup C7 to the full Fano automorphism group GL(3,2)≅PSL(2,7). It does not assert an intertwiner for the ordinary cubical Hodge Laplacian on the 2-skeleton of the six-cube. The 49-dimensional fiber-fluctuation complement from T373 remains a separate graph-spectral sector, not cubical homology.
