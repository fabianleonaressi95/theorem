# Q6 square-boundary matroid is the cographic matroid

**Status:** exact identification from the canonical integer boundary matrices; exact low-rank-flat counts; full AHK Chow rings and Lefschetz matrices remain OPEN.

## 1. Conventions

Let (G=Q_6^{(1)}) be the six-cube graph, with (V=64) vertices and (E=192) edges. The repository generator uses
[
D_0inmathbb Z^{192	imes64},qquad D_1inmathbb Z^{240	imes192},
]
with (D_0) the transpose of the oriented graph incidence matrix and (D_1) the transpose of the square-boundary map. In particular (D_1D_0=0).

Let (M_{m gr}(G)) be the graphic matroid represented by (B=D_0^T), and let (M_square(G)) be the column matroid of (D_1) over (mathbb Q).

## 2. Exact cographic identification

The row space of (D_1) is contained in (ker(D_0^T)), since (D_1D_0=0). The exact generator certifies
[
operatorname{rank}_{mathbb Q}(D_0)=63,qquad
operatorname{rank}_{mathbb Q}(D_1)=129.
]
Thus
[
dimker(D_0^T)=192-63=129
=dimoperatorname{row}(D_1).
]
The inclusion is therefore equality:
[
operatorname{row}(D_1)=ker(D_0^T).
]
The right-hand side is the cycle space of (G). A matrix whose row space is the cycle space represents the dual of the graphic matroid. Consequently
[
oxed{M_square(G)=M_{m gr}(G)^*.}
]
This is an equality of represented matroids on the same labelled 192-edge ground set, not merely an equality of ranks. It also explains why the rank of (M_square) is (192-63=129).

## 3. Girth, simplicity, and rank-two flats

The six-cube is a simple bipartite graph with girth four. Hence its graphic matroid is simple and has no 3-element circuit. Its rank-one flats are the 192 singleton edges. Every pair of distinct edges is independent and spans a rank-two flat containing no third element, so the rank-two flats are exactly the two-element subsets:
[
f_1(M_{m gr})=192,qquad
f_2(M_{m gr})={192choose2}=18,336.
]

The circuits of the cographic matroid are the bonds (minimal nonempty edge cuts) of (G). The edge-connectivity of the (n)-cube is (n); in particular every nontrivial cut of (Q_6) has at least six edges, with equality for the six edges incident to a vertex. Thus (M_square=M_{m gr}^*) has girth six. It is simple and has no 3-element circuit. Therefore
[
f_1(M_square)=192,qquad
f_2(M_square)={192choose2}=18,336.
]
These are exact counts of rank-one and rank-two flats, not estimates.

## 4. Consequence for the degree-one Chow dimensions

For a connected matroid (M) on (n) elements, the degree-one part of the AHK Chow ring has dimension
[
dim A^1(M) = #{	ext{nonempty proper flats of }M}-(n-1),
]
because the linear-relation space has rank (n-1). Both (M_{m gr}(Q_6)) and its dual are connected. The rank-one and rank-two flats alone already give 18,528 distinct nonempty proper flats. Hence
[
oxed{dim A^1(M_{m gr})ge18,337,qquad
dim A^1(M_square)ge18,337.}
]
The inequalities are lower bounds: flats of rank at least three have not been enumerated here. They show why a complete explicit Chow basis is substantially larger than the rank-six Hodge-12 permutohedral case.

## 5. AHK status and scope

The AHK presentation applies to both matroids:
[
A^ast(M)_mathbb Q=
rac{mathbb Q[x_F:arnothing
e Fsubsetneq E, F	ext{ a flat}]}
{I_{m inc}+J_{m lin}}.
]
The ample cone is described by strictly submodular functions on the lattice of flats, and AHK hard Lefschetz/Hodge--Riemann applies to an ample class. This theorem records the correct matroids and exact initial flat data; it does not pretend that all flats, a complete Chow basis, or multiplication matrices have been computed. Those full computations remain **OPEN**.

The square-boundary matroid is not a new independent matroid: it is the cographic dual of the graph matroid. Its AHK ring is still a different ring from the graphic matroid's ring, and neither is the rank-six Hodge-12 ring. Duality does not identify their Chow rings or transfer a chosen ample class.

## 6. Reproducibility

The exact matrix identities and ranks are checked by `scripts/generate_matrices.py`. Regression tests in `tests/test_q6_three_matroid_ranks.py` verify the chain identity, exact ranks, cographic row-space dimension argument, and rank-one/rank-two flat counts. The cube edge-connectivity/girth statement is the standard edge-isoperimetric property of hypercubes; the computational tests do not replace that combinatorial theorem.
