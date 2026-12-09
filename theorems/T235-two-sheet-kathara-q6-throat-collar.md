# T235 — Two-sheet Kathara–Q6 throat collar and relative interval class

**Status:** CONDITIONAL THEOREM with an exact finite integral certificate in the companion RGS repository.  
**Dependencies:** T062, T234. The non-degenerate face lift is implemented as Kathara–Q6 Gate D in the companion repository.  
**Companion implementation:** \`src/kathara_q6_two_sheet_throat_cylinder.py\`, PR #260 in \`rgs-qlg-quaternion-bridge\`.  

## 1. Input chain map

Let \(K\) be the filled planar Kathara complex, with
\[
(\operatorname{rank}C_0,\operatorname{rank}C_1,\operatorname{rank}C_2)=(12,21,10),
\]
and let \(Q_6^{(2)}\) be the square 2-skeleton of the six-cube, with ranks \((64,192,240)\). The bounded planar regions are declared 2-cells; this is part of the combinatorial model.

Use the existing Gate-D integral chain map
\[
R=(R_0,R_1,R_2):C_*(K;\mathbb Z)\to C_*(Q_6^{(2)};\mathbb Z)
\]
satisfying
\[
B_1^{Q_6}R_1=R_0B_1^K,\qquad
B_2^{Q_6}R_2=R_1B_2^K.
\]
Gate D sends each source edge to its shortest Q6 path in the declared axis order \((1,2,0,3,4,5)\) and fills each face by exact oriented square swaps. Its ten face images are nonzero and \(R_2\) has full column rank 10, certified modulo \(1{,}000{,}003\). The path convention is deterministic but not RGS-metric canonical.

## 2. Product collar

Let \(I=[0,1]\) with its standard orientation and define
\[
X=K\times I,\qquad Y=Q_6^{(2)}\times I.
\]
The two boundary copies \(K\times\{0\}\) and \(K\times\{1\}\) are the two sheet ends; the prism cells \(K\times(0,1)\) are the finite collar between them. The map
\[
F=R\times\operatorname{id}_I:X\to Y
\]
is the product chain map.

In degree \(n\), order product cells as bottom \(C_n\), top \(C_n\), prism \(C_{n-1}\). The product differential is
\[
\partial(c\times I)=\partial c\times I+(-1)^{\deg c}(c\times1-c\times0).
\]
Consequently the source ranks are
\[
(\operatorname{rank}C_0(X),\ldots,\operatorname{rank}C_3(X))=(24,54,41,10),
\]
and the target ranks are
\[
(\operatorname{rank}C_0(Y),\ldots,\operatorname{rank}C_3(Y))=(128,448,672,240).
\]
The product chain map matrices are
\[
F_0=\operatorname{diag}(R_0,R_0),\quad
F_1=\operatorname{diag}(R_1,R_1,R_0),
\]
\[
F_2=\operatorname{diag}(R_2,R_2,R_1),\quad
F_3=\operatorname{diag}(0,0,R_2).
\]
The tensor-product differential and the two Gate-D chain identities imply
\[
\partial^Y_nF_n=F_{n-1}\partial^X_n
\quad(n=1,2,3).
\]
The companion audit constructs these matrices over \(\mathbb Z\) and checks all three identities as exact integer equalities, as well as \(\partial^2=0\) in source and target.

## 3. Relative theorem: the interval class at the two sheet ends

Put
\[
A=K\times\partial I,\qquad B=Q_6^{(2)}\times\partial I.
\]
After quotienting by the two ends, only prism cells remain. The relative complex is the degree shift of the base complex:
\[
C_n(X,A;\mathbb Z)\cong C_{n-1}(K;\mathbb Z),\qquad
C_n(Y,B;\mathbb Z)\cong C_{n-1}(Q_6^{(2)};\mathbb Z),
\]
with the standard product sign in the differential. Hence
\[
H_n(X,A;\mathbb Z)\cong H_{n-1}(K;\mathbb Z),\qquad
H_n(Y,B;\mathbb Z)\cong H_{n-1}(Q_6^{(2)};\mathbb Z).
\]

Both base complexes are connected. Gate-D \(R_0\) is a one-hot map on vertices and therefore sends the generator of \(H_0(K;\mathbb Z)\cong\mathbb Z\) to the generator of \(H_0(Q_6^{(2)};\mathbb Z)\cong\mathbb Z\). Thus the induced relative map is an isomorphism:
\[
F_*:H_1(X,A;\mathbb Z)\xrightarrow{\;\cong\;}H_1(Y,B;\mathbb Z).
\]
With the product orientation on \(I\), the relative interval generator maps with degree \(+1\).

**Proof.** The product differential formula gives the displayed chain groups and their degree-shifted relative differential. The product map restricts on the relative prism summands to \(R_{n-1}\). The relative homology map in degree one is therefore exactly the map \(H_0(R)\). Since both bases are connected and \(R_0\) sends each source vertex to one target vertex with coefficient \(+1\), this map is the identity on the canonical \(\mathbb Z\) generator. The result follows. \(\square\)

## 4. Classification and scope

- **EXACT FINITE CERTIFICATE (companion implementation):** source and target product boundary matrices, \(\partial^2=0\), all product chain-map identities, relative prism identities, and the relative \(H_1\) isomorphism.
- **CONDITIONAL THEOREM:** the two-ended collar carries a relative fundamental class of degree \(+1\), under the declared Gate-D source chart and axis-order convention.
- **OPEN:** a Q6-derived 4D manifold-like refinement, complete throat gluing of 4-cells, nondegenerate Lorentzian coframe, independent \(SO^+(1,3)\) connection, spin lift, and field equations.
- **Not claimed:** a Lorentzian 4-manifold, a traversable wormhole solution, physical identification of the endpoints with PSU and Anti-Twin, or a continuum limit.

The target is the full Q6 square 2-skeleton: all 64 Q6 vertices remain present, with the established (64=1+7+7+49) labeling retained. No homology rank is assigned to the 49-dimensional mixed combinatorial sector.

This construction advances the discrete two-sheet throat from a collapsed face map to a non-degenerate finite collar. It does not replace WQ6-01/WQ6-02: the next geometric gate is to refine the collar to a 4D complex and construct the actual throat interface/gluing with local-link and orientation checks.
