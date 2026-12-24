# Q6–C4 pairing transfer: exact source vectors and compatibility audit

Date: 2026-12-09

## Scope and epistemic rule

This note records what is already certified in the C4 Artinian model, what follows from barycentric subdivision of the cubical 2-skeleton, and what is still required for a genuine transfer theorem. It deliberately does not identify a square disk with the toroidal C4 triangulation used by the existing pairing computation.

## 1. The five exact vectors

Coordinates are in the ordered basis \((k_{01},\ldots,k_{14})\) of \(\mathbb Q^{14}\). The five vectors supplied to the audit are:

\[
\begin{aligned}
z_1&=(\tfrac35,\tfrac32,0,\tfrac45,\tfrac32,0,\tfrac35,1,0,0,0,0,0,0),\\
z_2&=(7,\tfrac{35}{6},0,4,\tfrac52,0,\tfrac53,0,1,0,0,0,0,0),\\
z_3&=(-\tfrac32,-\tfrac{25}{12},0,-1,-\tfrac54,0,-\tfrac16,0,0,1,0,0,0,0),\\
z_4&=(0,5,1,4,5,0,0,0,0,0,1,0,0,0),\\
z_5&=(-\tfrac{33}{13},-\tfrac{165}{26},0,-\tfrac{44}{13},-\tfrac{75}{26},\tfrac7{13},\tfrac7{13},0,0,0,0,0,1,0).
\end{aligned}
\]

The coordinate minor on rows \((8,9,10,11,13)\) in 1-based indexing is \(I_5\). Therefore \(\operatorname{rank}_{\mathbb Q} Z=5\). The exact C4 certificate verifies
\[
B_K z_i=0\quad(i=1,\ldots,5),\qquad
\operatorname{rank}_{\mathbb Q}(B_K)=9.
\]
Since \(B_K\) has 14 columns, its nullity is 5, so these five independent vectors form its entire kernel. The canonical RREF matrix is the unique row-space representative of this annihilator; it is not, by itself, a proof that an independently defined geometric pairing has those same rows. The existing source computation reconstructs the Artinian multiplication pairing, and its geometric-stress bridge must be cited separately.

## 2. Cubical 2-skeleton and barycentric subdivision

For the standard 6-cube 2-skeleton:
\[
(f_0,f_1,f_2)=(64,192,240),\quad
\operatorname{rank}D_0=63,\quad
\operatorname{rank}D_1=129,
\]
\[
D_1D_0=0,\qquad (b_0,b_1,b_2)=(1,0,111),\qquad \chi=112.
\]
Here a 2-cycle is a coefficient vector \(c\in\ker(D_1^T)\), with the convention that \(D_1\) has rows indexed by square faces and columns by edges.

The face-poset barycentric subdivision has:
- 496 vertices (original vertices, edge barycentres, square barycentres);
- 2304 edges (chains of comparable cells of dimensions 0 and 1, 0 and 2, 1 and 2);
- 1920 triangles (chains vertex < edge < square).

Thus \(f(\operatorname{sd}Q_6^{(2)})=(496,2304,1920)\) and \(\chi=112\). Each square contributes eight barycentric triangles, and the subdivision chain map sends a cubical cycle to a simplicial cycle.

For the Reisner check, the links must be classified by the type of barycentric vertex/edge, not summarized only as an unreferenced computational assertion. The link of an original vertex is the connected incidence graph between its six incident edges and its fifteen incident squares; the link of an edge barycentre is the incidence graph \(K_{2,5}\); the link of a square barycentre is an 8-cycle. Every vertex link is therefore connected. Every edge link is nonempty. Together with connectedness of the whole complex and \(H_1=0\), these are the Reisner conditions in dimension two. Consequently the barycentric subdivision is Cohen–Macaulay over \(\mathbb Q\).

The h-vector is
\[
h=(1,493,1315,111).
\]
It follows from Cohen–Macaulayness that the generic l.s.o.p. quotient has Hilbert function \((1,493,1315,111)\). In particular, its top degree has dimension 111, so this Artinian algebra is not Gorenstein.

## 3. What the cycle-to-degree construction does establish

A cubical 2-cycle \(c\in\ker(D_1^T)\) has a simplicial subdivision cycle \(\operatorname{sd}_*(c)\). Since the subdivided complex is 2-dimensional, this is a top-dimensional simplicial cycle. The cycle can be used as the input to the cycle-degree/Gorenstein quotient construction, subject to the precise hypotheses and conventions of APP Theorem 1.1.

This gives a family of cycle-dependent degree functionals/quotients. It does **not** by itself prove that the 111-dimensional homology space is a basis of independent degree functionals: that requires proving that the map from homology cycles to functionals is injective (or computing its kernel) for the chosen l.s.o.p. Nor does it prove that a global pairing is the weighted sum of the 240 local pairings.

## 4. The missing compatibility square

The proposed identity
\[
\deg_\mu(uv)=\sum_{j=1}^{240}c_j(\mu)\,
\langle u|_{F_j},v|_{F_j}\rangle_{C_4}
\]
is not yet a theorem. To make it one, the project must define and verify all of the following:

1. A precise simplicial/cellular chain map and its orientation convention.
2. A face-ring or Chow-ring map from the global barycentric complex to each local face model, including the image of the chosen global l.s.o.p. and proof that it descends to the Artinian quotients.
3. A definition of the local degree pairing on the square disk. The existing \(B_K\) computation is for a particular **toroidal triangulated C4 model**, not automatically for a single square disk or its eight-triangle barycentric subdivision.
4. A commutative diagram showing that the global degree functional factors through these local maps with the coefficients \(c_j(\mu)\).
5. A separate proof that restriction of global classes lands in the local 14-coordinate space and that the five vectors are exactly the local radical/socle directions under this restriction.

Without these maps and commutativities, the “cycle-superposition pairing lemma” and the claimed identification of the 111 cycles with 240 local pairings remain **OPEN**. A weighted sum is plausible as a chain-level degree formula only after the local functionals are defined compatibly; it cannot be inferred merely from the subdivision map.

## 5. Exact distinction: the C4 kernel and the five vectors

The five vectors are local coordinates in \(\mathbb Q^{14}\), in the ordered basis \((k_{01},\ldots,k_{14})\). They are not 111 global cycle coefficients and they are not themselves a basis of \(H_2(Q_6^{(2)};\mathbb Q)\). A proposed transfer must supply an explicit linear map from global classes to the local coordinate space, or a family of maps indexed by square faces, and prove its compatibility with the Artinian pairing.

## 6. Required next computational/theoretical task

Implement a *map-first* audit, not a pairing-first guess:

- construct the barycentric face poset and its oriented chain subdivision matrix exactly over \(\mathbb Z\);
- construct the Stanley–Reisner face ring of the 496-vertex complex and a fixed rational l.s.o.p.;
- compute the cycle-degree functional for a basis of \(\ker(D_1^T)\), checking its rank and kernel;
- define the local disk algebra for the eight-triangle subdivision of one square, and independently document the toroidal C4 algebra already in the repository;
- search for an explicit restriction/transfer morphism that preserves the l.s.o.p. and degree maps;
- only then test whether the local radical vectors \(z_1,\ldots,z_5\) map to the global socle/annihilator.

No global Lefschetz conclusion for \(Q_6^{(2)}\), and no verification of Adiprasito's manifold hypotheses (5')–(6'), is claimed here.

## 7. Existing source of the C4 certificate

The existing exact source files are:
- `scripts/audits/adiprasito_torus_c4_degree3_pairing.py`;
- `scripts/audits/adiprasito_torus_c4_geometric_stress_bridge.py`;
- `scripts/audits/adiprasito_torus_c4_generic_lefschetz.py`.

They are the source for the toroidal C4 Artinian pairing and stress comparison. The five vectors above must be checked against the exact kernel emitted by that source in CI; this document does not replace that computation.
