# T235 — Two-sheet Kathara–Q6 throat collar and relative interval class

**Status:** CONDITIONAL THEOREM with an exact finite integral certificate in the companion RGS repository.  
**Dependencies:** T062 and T224. T062 supplies the explicit Kathara coordinate chart; Gate D is its non-degenerate face-lift successor. T224 supplies the genuine two-sheet pushout and its equatorial-diagonal-preserving subdivision map.  
**Companion implementation:** \`src/kathara_q6_two_sheet_throat_cylinder.py\`, PR #260 in \`rgs-qlg-quaternion-bridge\`.

## 1. Input maps and the T224 pushout

Let \(K\) be the filled planar Kathara complex, with
\[
(\operatorname{rank}C_0,\operatorname{rank}C_1,\operatorname{rank}C_2)=(12,21,10),
\]
and let \(Q_6^{(2)}\) be the square 2-skeleton of the six-cube, with ranks \((64,192,240)\).

Use the non-degenerate Gate-D integral chain map
\[
R=(R_0,R_1,R_2):C_*(K;\mathbb Z)\to C_*(Q_6^{(2)};\mathbb Z)
\]
satisfying
\[
B_1^{Q_6}R_1=R_0B_1^K,\qquad
B_2^{Q_6}R_2=R_1B_2^K.
\]
Gate D sends each source edge to its shortest Q6 path in the declared axis order \((1,2,0,3,4,5)\) and fills each face by exact oriented square swaps. Its ten face images are nonzero and \(R_2\) has full column rank 10, certified modulo \(1{,}000{,}003\). The path convention is deterministic but not RGS-metric canonical.

Let
\[
D=D_-\cup_{J(6,3)}D_+
\]
be the T224 two-sheet pushout. T224 splits each of the 90 crossing Q6 squares into one lower and one upper triangle with a common weight-three diagonal. The shared interface is the Johnson graph \(J(6,3)\), with 20 vertices, 90 edges and degree nine at every interface vertex. The target has chain ranks
\[
(\operatorname{rank}C_0(D),\operatorname{rank}C_1(D),\operatorname{rank}C_2(D))=(64,282,330).
\]
All 64 Q6 vertices remain present.

Let \(S:Q_6^{(2)}\to D\) be the T224 subdivision chain map: it is the identity on vertices, includes every original Q6 edge, sends an unsplit square to itself, and sends a crossing square to the sum of its two oriented sheet triangles. Its 90 new diagonals are shared 1-cell generators, not duplicated sheet edges. The subdivision audit checks
\[
B_1^D S_1=S_0B_1^{Q_6},\qquad B_2^D S_2=S_1B_2^{Q_6}.
\]
Each original square has a distinct one-cell or two-triangle image, so \(S_2\) is injective.

Define the composite
\[
\widetilde R=S\circ R:C_*(K;\mathbb Z)\longrightarrow C_*(D;\mathbb Z).
\]
Then \(\widetilde R\) is an integral chain map, and its face map has rank 10. The shared equatorial diagonals remain present in the target.

## 2. Product collar over the actual two-sheet target

Let \(I=[0,1]\) with its standard orientation and define
\[
X=K\times I,\qquad Y=D\times I,\qquad
F=\widetilde R\times\operatorname{id}_I:X\to Y.
\]
The two ends \(K\times\{0\}\) and \(K\times\{1\}\) are the collar ends. The T224 lower and upper sheets and their common \(J(6,3)\) interface remain present in \(D\) at every interval level. Each shared equatorial diagonal gives one prism 2-cell in \(D\times I\).

In degree \(n\), order product cells as bottom \(C_n\), top \(C_n\), prism \(C_{n-1}\). The product differential is
\[
\partial(c\times I)=\partial c\times I+(-1)^{\deg c}(c\times1-c\times0).
\]
The source product ranks are
\[
(\operatorname{rank}C_0(X),\ldots,\operatorname{rank}C_3(X))=(24,54,41,10),
\]
and the target ranks are
\[
(\operatorname{rank}C_0(Y),\ldots,\operatorname{rank}C_3(Y))=(128,628,942,330).
\]
The product chain map matrices are
\[
F_0=\operatorname{diag}(\widetilde R_0,\widetilde R_0),\quad
F_1=\operatorname{diag}(\widetilde R_1,\widetilde R_1,\widetilde R_0),
\]
\[
F_2=\operatorname{diag}(\widetilde R_2,\widetilde R_2,\widetilde R_1),\quad
F_3=\operatorname{diag}(0,0,\widetilde R_2).
\]
The product differential and the two composite chain identities imply
\[
\partial^Y_nF_n=F_{n-1}\partial^X_n
\quad(n=1,2,3).
\]
The companion audit constructs the integer product boundary matrices and checks \(\partial^2=0\) in source and target and all three chain-map identities.

## 3. Relative interval class at the two collar ends

Put
\[
A=K\times\partial I,\qquad B=D\times\partial I.
\]
After quotienting by the two ends, only prism cells remain. The relative complexes are the degree shifts of the base complexes:
\[
C_n(X,A;\mathbb Z)\cong C_{n-1}(K;\mathbb Z),\qquad
C_n(Y,B;\mathbb Z)\cong C_{n-1}(D;\mathbb Z).
\]
Both \(K\) and \(D\) are connected. The composite \(\widetilde R_0\) is a one-hot map on vertices and therefore induces the identity on \(H_0\cong\mathbb Z\). Thus
\[
F_*:H_1(X,A;\mathbb Z)\xrightarrow{\;\cong\;}H_1(Y,B;\mathbb Z)
\]
is an isomorphism. With the product orientation on \(I\), the relative interval generator maps with degree \(+1\).

**Proof.** The product differential formula gives the displayed relative chain groups; its endpoint terms vanish in the quotient. The relative product map restricts on the prism summands to \(\widetilde R_{n-1}\). The degree-one relative homology map is therefore exactly \(H_0(\widetilde R)\). Since both base complexes are connected and \(\widetilde R_0\) sends each source vertex to one target vertex with coefficient \(+1\), this map sends the canonical generator to the canonical generator. \(\square\)

## 4. Classification and scope

- **EXACT FINITE CERTIFICATE (companion implementation):** T224 interface counts and degree-nine condition, subdivision chain identities, composite Kathara-to-T224 chain identities, product boundary matrices, \(\partial^2=0\), all product chain-map identities, relative prism identities, rank 10 of the composite face map, and the relative \(H_1\) isomorphism.
- **CONDITIONAL THEOREM:** the two-ended collar carries a relative interval generator of degree \(+1\), under the declared Gate-D source chart and axis-order convention.
- **OPEN:** a Q6-derived 4D manifold-like refinement, complete throat gluing of 4-cells, nondegenerate Lorentzian coframe, independent \(SO^+(1,3)\) connection, spin lift, and field equations.
- **Not claimed:** a Lorentzian 4-manifold, a traversable wormhole solution, physical identification of the T224 sheets with PSU and Anti-Twin, or a continuum limit.

The full Q6 carrier remains intact with the established \(64=1+7+7+49\) labeling; no homology rank is assigned to the 49 mixed combinatorial sector. The T224 equatorial diagonals are preserved as shared generators throughout the construction. The axis-order convention is not RGS-canonical. A further WQ6-01/WQ6-02 construction is required for a 4D refinement and geometric throat gluing.
