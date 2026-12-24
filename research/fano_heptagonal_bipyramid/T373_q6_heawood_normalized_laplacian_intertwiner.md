# T373 — Exact normalized-Laplacian intertwiner: Q6 expansion to Heawood

## 1. Graphs

Let V=F_2^3 minus {0} be the seven Fano points and let the seven lines be {a,b,a+b}. Write a Q6 state as (x,y) in F_2^3 x F_2^3 and set delta(x,y)=x+y.

The expanded incidence graph X has seven line vertices and 56 state vertices with delta(x,y) nonzero. Join a line L to (x,y) exactly when delta(x,y) belongs to L. Every nonzero point has eight state lifts. Thus X has 63 vertices, 168 edges, line degree 24 and state degree 3. The Heawood graph H has 14 vertices, 21 edges and is 3-regular.

## 2. Isometric embedding

On counting-measure Euclidean spaces define J from functions on H to functions on X by
- (Jf)(L)=f(L) on line vertices;
- (Jf)(x,y)=f(delta(x,y))/sqrt(8) on state vertices.

The seven fibers are disjoint and each has size eight. Therefore
||Jf||^2 = sum_L |f(L)|^2 + sum_p 8 |f(p)|^2/8 = ||f||^2,
so J*J=I_14.

## 3. Exact normalized-operator intertwining

For a graph G, let A_G be adjacency, D_G the degree matrix,
N_G=D_G^(-1/2) A_G D_G^(-1/2), and Lnorm_G=I-N_G.

Every source incidence edge joins degrees 24 and 3, hence has normalized weight 1/sqrt(72). Every Heawood edge has normalized weight 1/3.

At a line vertex, each of its three incident Fano points has eight lifts. The coefficient is
8/(sqrt(72)*sqrt(8)) = 1/3.
At a state vertex over p, the three incident line coordinates contribute
(1/sqrt(72)) sum_{L contains p} f(L)
= (1/(3 sqrt(8))) sum_{L contains p} f(L),
which is exactly the value of J N_H f at that state.

Consequently
N_X J = J N_H,
and therefore
Lnorm_X J = J Lnorm_H.

The radical equalities are exact: their positive squares reduce to rational identities 64/(72*8)=1/9 and 1/72=1/(9*8).

## 4. The 49-dimensional orthogonal complement

The image of J consists of all seven line-coordinate directions and the seven fiber-constant state directions. Its orthogonal complement consists of functions zero on line vertices and with sum zero on each eight-state fiber. Each fiber contributes seven dimensions, so the complement has dimension 7*7=49.

For such a function, N_X reads only fiber sums at line vertices, hence gives zero there; at state vertices it reads only line values, also zero. Thus N_X is zero and Lnorm_X is the identity on this 49-dimensional complement. These are fiber-fluctuation modes, not homology classes.

## 5. Spectrum

The Heawood adjacency eigenvalues are 3,-3,sqrt(2) (multiplicity 6), and -sqrt(2) (multiplicity 6). It follows that
spec(N_X) = {1,-1,(sqrt(2)/3)^6,(-sqrt(2)/3)^6,0^49},
spec(Lnorm_X) = {0,2,(1-sqrt(2)/3)^6,(1+sqrt(2)/3)^6,1^49}.
The multiplicities sum to 63.

## 6. Scope and relation to earlier audits

T369 supplies the expanded graph and its eight-element fibers. T370 studies the integral H1 kernel of the graph map. T371 distinguishes this incidence graph from the cubical 2-skeleton, whose H1 vanishes and whose ordinary Hodge Laplacian is a different operator. T372 constructs a separate 14x14 positive-definite coupled operator by full-GL(3,2) averaging.

T373 proves an exact intertwining for symmetric normalized graph Laplacians on the expanded incidence graph and Heawood. It does not claim an intertwiner for the ordinary cubical Hodge Laplacian, nor does it identify the 49 fiber modes with homology.

The implementation certifies graph counts, degrees, fiber sizes, and rational identities obtained by squaring positive radicals. Floating-point checks are secondary diagnostics only.
