# T247 — Möbius monodromy, the Boolean order complex, and the type-A5 braid fan

**Classification:** EXACT_CERTIFICATE for the finite embedding, the explicit mod-2 filling, the flat-extension obstruction, and the determinant character. The proposed global geometric identification remains OPEN.

**Depends on:** T117 (six-square Möbius subcomplex of Q6); the Q6 Hodge-12 / Boolean-matroid / permutohedral identification in `Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md`.

**Audit:** `scripts/audits/q6_mobius_permutohedral_bridge.py`  
**Tests:** `tests/test_q6_mobius_permutohedral_bridge.py`

## 1. Objects and the question

T117 has six face labels with dual cycle
[
0-1-2-5-4-3-0
]
and orientation transition signs
[
(+1,+1,+1,+1,+1,-1).
]
Its orientation holonomy is therefore (-1).

The Q6 Hodge-12 construction identifies the simplification of its represented matroid with (U_{6,6}). Its lattice of flats is the Boolean lattice (B_6), and the fine Bergman fan is the type-(A_5) braid fan, the normal fan of the five-dimensional permutohedron.

The question is whether the T117 orientation cocycle can be carried into this permutohedral structure, and whether the sixfold cyclic symmetry has the correct orientation character.

## 2. Explicit embedding of the T117 dual cycle

Let (Delta(B_6^circ)) be the order complex of the proper nonempty part of (B_6). Its vertices are the 62 nonempty proper subsets of ([6]), and its simplices are strict inclusion chains. It is the barycentric subdivision of the boundary of a 5-simplex, hence a triangulated (S^4). It is also the simplicial complex of cones of the type-(A_5) braid fan.

Map the six T117 faces, in their dual-cycle order, to the six singleton atoms:
[
0mapsto{0},quad
1mapsto{1},quad
2mapsto{2},quad
5mapsto{3},quad
4mapsto{4},quad
3mapsto{5}.
]
For each consecutive pair of faces whose assigned axes are (i,j), replace the dual edge by the two-edge path
[
{i}subset{i,j}supset{j}.
]
This gives a 12-edge subdivided cycle in the 1-skeleton of (Delta(B_6^circ)). For the sign cocycle, assign the corresponding T117 transition sign to the first edge of each two-edge path and (+1) to the second. The product around the embedded cycle remains (-1).

## 3. Explicit filling and obstruction to a flat extension

The embedded 12-edge cycle bounds the following 2-chain over (mathbb F_2), consisting of 24 flags (Asubset Bsubset C). Here each set is written by its elements:

```text
{0}<{0,1}<{0,1,2}     {0}<{0,2}<{0,1,2}
{0}<{0,2}<{0,2,3}     {0}<{0,3}<{0,2,3}
{0}<{0,3}<{0,3,4}     {0}<{0,4}<{0,3,4}
{0}<{0,4}<{0,4,5}     {0}<{0,5}<{0,4,5}
{1}<{0,1}<{0,1,2}     {1}<{1,2}<{0,1,2}
{2}<{0,2}<{0,1,2}     {2}<{0,2}<{0,2,3}
{2}<{1,2}<{0,1,2}     {2}<{2,3}<{0,2,3}
{3}<{0,3}<{0,2,3}     {3}<{0,3}<{0,3,4}
{3}<{2,3}<{0,2,3}     {3}<{3,4}<{0,3,4}
{4}<{0,4}<{0,3,4}     {4}<{0,4}<{0,4,5}
{4}<{3,4}<{0,3,4}     {4}<{4,5}<{0,4,5}
{5}<{0,5}<{0,4,5}     {5}<{4,5}<{0,4,5}
```

The audit constructs the order complex (62 vertices, 540 edges, 1,560 triangles), solves the boundary equation over (mathbb F_2) by bit-vector Gaussian elimination, and independently verifies that the boundary of this 24-triangle chain is exactly the embedded cycle.

Now suppose the T117 sign data extended to a flat (mathbb Z_2) connection on the full order complex. Flatness would make the holonomy around every triangular 2-simplex equal to (+1). Multiplying these triangle holonomies over the displayed filling cancels every interior edge twice and leaves the boundary-cycle holonomy. It would therefore give
[
+1=operatorname{Hol}(partialmathcal F)=-1,
]
a contradiction.

Thus:

[
oxed{	ext{The T117 orientation cocycle has no flat extension over the full }A_5	ext{ braid fan.}}
]

More precisely, for any extension of the edge signs to the 1-skeleton, an odd number of the 24 displayed triangles must carry negative curvature. This is a finite obstruction, not a numerical observation.

## 4. Matching orientation character from the Weyl-group action

Let
[
c=(0 1 2 3 4 5)in S_6
]
act by cyclically permuting the six coordinates. This is an automorphism of (B_6), hence of its order complex and the braid fan. On the five-dimensional augmentation representation
[
V_5={(x_0,ldots,x_5)inmathbb R^6:sum_i x_i=0},
]
use the basis (v_i=e_i-e_5), (i=0,ldots,4). The matrix of (c) is
[
M_c=
egin{pmatrix}
-1&-1&-1&-1&-1\
1&0&0&0&0\
0&1&0&0&0\
0&0&1&0&0\
0&0&0&1&0
end{pmatrix}.
]
Exact integer arithmetic gives
[
M_c^6=I_5,qquad det(M_c)=-1.
]
The determinant is also the sign of the six-cycle as a permutation. Consequently the T117 orientation holonomy and the ambient orientation character of this Weyl-group element agree:
[
oxed{operatorname{Hol}_{T117}=-1=det(c|_{V_5}).}
]

The action on maximal braid chambers is different data: the 720 chambers are indexed by (S_6); left multiplication by (c) has 120 free orbits of length six, so its permutation sign on the 720-element chamber basis is (+1). The (-1) above is the orientation character on the five-dimensional ambient representation, not the parity of the chamber permutation.

The coordinate permutation also preserves:
- subset inclusion and therefore every cone of the braid fan;
- the incomparability and linear ideals in the Boolean-matroid AHK Chow presentation;
- the standard permutohedral ample coefficients (|S|(6-|S|)/2).

It therefore induces a graded automorphism of the AHK ring and fixes the standard ample class.

## 5. Boolean-lattice Möbius inversion is a separate, exact layer

The full Boolean lattice \(B_6\) also has its own incidence-algebra Möbius function:
\[
\mu_{B_6}(A,B)=(-1)^{|B\setminus A|},\qquad A\subseteq B.
\]
For every interval \(A\subseteq B\), the audit checks the exact convolution identity
\[
\sum_{A\subseteq C\subseteq B}\mu_{B_6}(C,B)=\delta_{A,B}.
\]
There are \(3^6=729\) intervals, all checked using integer arithmetic. This inversion acts on subset-indexed data on the same Boolean poset whose proper part defines the braid fan.

Keep three notions separate:
- T117 Möbius strip: a topological orientation cocycle with holonomy \(-1\);
- Boolean-lattice Möbius function: \(\mu_{B_6}(A,B)=(-1)^{|B\setminus A|}\);
- arithmetic Möbius function \(\mu(n)\): the divisibility-poset function in the separate cubical-refinement audit.

The shared word “Möbius” does not identify these structures. The Boolean incidence inversion is canonical for \(B_6\); an identification with the arithmetic refinement function requires an explicit order map, and an identification with the T117 orientation cocycle is not claimed.

## 6. Interpretation and exact scope

**Established (EXACT_CERTIFICATE):**
1. the T117 dual six-cycle embeds as a subdivided cycle in the Boolean order complex;
2. the embedded cycle bounds the explicit 24-triangle chain;
3. the T117 (-1) orientation holonomy cannot extend as a flat (mathbb Z_2) cocycle over the full braid fan;
4. the six-cycle Weyl element has determinant (-1) on (V_5), matching the T117 holonomy;
5. the Weyl action preserves the braid fan, AHK presentation, and standard ample class.

**Not established (OPEN):**
- a flat global extension of the T117 orientation local system;
- an embedding of the entire T117 Möbius surface into the permutohedral toric variety;
- an identification of the T117 cocycle with a canonical toric line bundle or a global Pin structure;
- a physical, PSU, or continuum coupling.

The correct synthesis is therefore not “the Möbius strip is the permutohedron.” It is: the Möbius monodromy matches the orientation character of a natural order-six Weyl symmetry, while the explicit filling proves that this monodromy cannot be extended flatly over the whole permutohedral fan. A future model must localize the curvature defect or change the base space if it is to preserve the nontrivial holonomy.
