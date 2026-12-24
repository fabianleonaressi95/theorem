# Theorem — A genus-129 PL handlebody thickening of \(Q_6\) and its double

**Status:** combinatorial construction and finite PL audit PASS in GitHub Actions.  
**Scope:** this theorem certifies the handlebody, its boundary and its closed double. It does not assert the complete Adiprasito railway or Theorem 9.2 application.

## 1. Definitions

Let \(Q_6\) be the graph with vertex set \(\mathbb F_2^6\), with an edge between \(u,v\) precisely when their Hamming distance is one. Thus
\[
|V(Q_6)|=64,\qquad |E(Q_6)|=192,\qquad
\beta_1(Q_6)=192-64+1=129.
\]

For each \(w\in V(Q_6)\), introduce a block apex \(A_w\). For each oriented incidence \(w\sim q\), introduce a port vertex \(P_{wq}\). Define the core graph \(K\) by the paths
\[
A_w-P_{wq}-P_{qw}-A_q,\qquad \{w,q\}\in E(Q_6).
\]
Consequently \(K\) is the exact 3-subdivision of \(Q_6\), with 448 vertices and 576 edges.

## 2. Local port sphere

Start with the suspension of the alternating 12-cycle
\[
u_0,x_0,u_1,x_1,\ldots,u_5,x_5,
\]
with suspension vertices \(P,Q\). The six \(u_i\) are pairwise nonadjacent, and \(x_i\) is a common neighbour of \(u_i,u_{i+1}\) (indices modulo six).

For each \(i\), split the edge \(P-u_i\) in both adjacent top faces \((P,x_{i-1},u_i)\) and \((P,u_i,x_i)\), using a new edge vertex \(a_i\) and a face vertex \(c_i\). Replace the two faces by
\[
(P,x_{i-1},a_i),\ (x_{i-1},u_i,a_i),\
(u_i,a_i,c_i),\ (a_i,P,c_i),\
(P,x_i,c_i),\ (x_i,u_i,c_i).
\]
The corner triangle \(D_i=(u_i,a_i,c_i)\) is a port. These six port triangles are pairwise vertex-disjoint.

Subdivide each \(D_i\) by a new interior disk vertex \(b_i\), replacing it with
\[
(u_i,a_i,b_i),\quad(a_i,c_i,b_i),\quad(c_i,u_i,b_i).
\]
Denote the resulting triangulated surface by \(L\). The explicit incidence audit gives
\[
(f_0,f_1,f_2)(L)=(32,90,60),\qquad \chi(L)=2,
\]
and verifies connectedness, two incident triangles at every edge, and a circular link at every vertex. Thus \(L\) is a PL 2-sphere. The six subdivided port disks are pairwise disjoint.

## 3. Blocks and edge handles

For each \(w\in V(Q_6)\), take a copy \(L_w\) of \(L\) and its cone
\[
B_w=A_w*L_w.
\]
Assign the six ports of \(L_w\) bijectively to the six neighbours of \(w\), in the order of a deterministic st-numbering of \(K\).

For every edge \(\{u,v\}\in E(Q_6)\), attach one triangulated 1-handle between the corresponding port disks. Write the two disks as
\[
D_u=(p,a,c),\qquad D_v=(q,a',c'),
\]
with disk-centre vertices \(b,b'\), respectively; thus each disk is subdivided into three triangles. Introduce two new vertices \(r,s\), and set
\[
\gamma=(a,b,c,r,s,a',b',c').
\]
Include the seven tetrahedra
\[
(p,q,\gamma_j,\gamma_{j+1}),\qquad j=0,\ldots,6,
\]
and the two cap tetrahedra
\[
(q,a,b,c),\qquad(p,a',b',c').
\]
The three middle tetrahedra (those indexed \(j=2,3,4\)) are stellarly subdivided. Before those stellar subdivisions, the nine-tetrahedron block is a shellable PL 3-ball: the seven consecutive join tetrahedra form a chain, and each cap attaches along a two-triangle boundary disk. Its two distinguished boundary disks are exactly \(D_u,D_v\). Hence it is a PL 1-handle \(D^2\times[0,1]\). Stellar subdivision preserves this PL type.

The union of the 64 cone blocks and 192 handles is the compact 3-dimensional block-and-handle complex \(H_0\). To make the double an honest simplicial complex, stellarly subdivide each interior triangular face of \(H_0\) whose vertices all lie on its boundary. The construction has 768 such faces. These are interior stellar subdivisions, so they preserve the PL homeomorphism type and the boundary triangulation. Call the resulting triangulated manifold \(H\).

## 4. Theorem

**Theorem 4.1 (Q6 handlebody and double).**  
The construction above yields a compact, connected, orientable PL 3-manifold \(H\) with connected boundary. It is a handlebody of genus \(129\). Its boundary is a closed orientable surface of genus \(129\), and its double
\[
D(H)=H\cup_{\partial H}H
\]
is a closed, connected, orientable PL 3-manifold homeomorphic to
\[
\boxed{D(H)\cong\#^{129}(S^1\times S^2).}
\]
Moreover, \(K\) is an induced subcomplex of \(H\) and of \(D(H)\), and is exactly the 3-subdivision of \(Q_6\): it has 448 vertices, 576 edges, no 2-simplices, and cycle rank 129.

The verified simplex counts are
\[
\begin{array}{c|rrrr|r}
 & f_0&f_1&f_2&f_3&\chi\\ \hline
H&3840&16640&23040&10368&-128\\
\partial H&2048&6912&4608&-&-256\\
D(H)&5632&26368&41472&20736&0.
\end{array}
\]

### Proof

**(a) Local pieces.** The link construction in §2 is a triangulated 2-sphere: the finite audit checks every edge incidence, every vertex link, connectedness and Euler characteristic. Hence each cone \(B_w=A_w*L_w\) is a PL 3-ball. Its six attaching disks are pairwise disjoint.

**(b) Handles.** Each edge block is the explicit nine-tetrahedron ball in §3 before the indicated stellar subdivisions. The consecutive join tetrahedra form a shellable ball; each cap is shelled along a two-triangle boundary disk. The two port disks are disjoint boundary disks. Stellar subdivision preserves the PL type. Thus every edge block is a PL 1-handle attached along the two prescribed port disks.

**(c) Global handlebody.** The incidence graph of the 0-handles and 1-handles is \(Q_6\), which is connected. A regular thickening of a connected graph with 64 vertex-balls and 192 1-handles is a handlebody. Its genus is the first Betti number of the graph:
\[
g=|E(Q_6)|-|V(Q_6)|+1=192-64+1=129.
\]
The attaching orientations are consistent; the tetrahedron-orientation propagation audit has no conflict. The 768 further stellar subdivisions are interior PL subdivisions and do not change the manifold or its boundary. Therefore \(H\) is an orientable genus-129 handlebody.

The tetrahedron count is also transparent from the construction: the 64 cone blocks contribute \(64\cdot60=3,840\) tetrahedra; each of the 192 handles starts with 9 tetrahedra, and stellar subdivision of its three middle tetrahedra adds 9, giving 18 per handle; finally, each of the 768 boundary-vertex interior faces is incident to two tetrahedra and its stellar subdivision replaces those two tetrahedra by six, adding 4. Thus
\[
f_3(H)=64\cdot60+192\cdot18+768\cdot4=10,368.
\]
The remaining entries of the f-vector are obtained by exact enumeration of the distinct simplices in the explicit tetrahedron list.

**(d) Boundary and double.** The explicit boundary audit verifies that \(\partial H\) is connected, every boundary edge has two incident boundary triangles, every boundary vertex link is a circle, and
\[
\chi(\partial H)=2048-6912+4608=-256=2-2(129).
\]
Thus \(\partial H\) is the closed orientable genus-129 surface. The interior-face subdivisions ensure that every simplex of \(H\) supported entirely on boundary vertices is already in \(\partial H\). Hence two copies of \(H\) glued along their common boundary form an abstract simplicial complex, not merely a \(\Delta\)-complex. The double audit verifies two tetrahedra at every triangle, spherical vertex links, circular edge links, connectedness and orientability. Since the two copies are glued exactly along \(\partial H\), its f-vector follows by inclusion-exclusion:
\[
f_i(D(H))=2f_i(H)-f_i(\partial H)\quad(i=0,1,2),\qquad
f_3(D(H))=2f_3(H).
\]
This gives \((5632,26368,41472,20736)\). The standard double-of-a-handlebody identity gives
\[
D(H)\cong\#^{129}(S^1\times S^2).
\]

**(e) Induced core.** By construction, each original Q6 vertex is replaced by one apex and each original edge by the path \(A_w-P_{wq}-P_{qw}-A_q\). The exhaustive simplex scan verifies that the induced core edge set is exactly these 576 edges and that no triangle has all its vertices in the core. Therefore \(K\) is precisely the 3-subdivision of \(Q_6\), and
\[
\beta_1(K)=576-448+1=129.
\]
This proves the theorem. \(\square\)

## 5. Relative star subdivision and the degree-zero prefix gate

The closed double is further subjected to a relative subdivision. For every pair of consecutive core neighbours in each ambient vertex link, the common band triangle and its two incident tetrahedra are protected. All remaining edges, faces and tetrahedra are subdivided relatively. The CI certificate records 704 protected band triangles and 1,408 protected tetrahedra.

For the resulting subdivision, the exact finite audit reports:
- \(83\,136\) vertices, \(505\,664\) edges, \(845\,056\) triangles and \(422\,528\) tetrahedra;
- the same induced core \(K\);
- all 447 proper prefixes of the st-numbering have connected star neighbourhood and connected complementary tetrahedron-dual subcomplex;
- 121,600 local link cuts pass (neighbourhood and complement links are empty, disks or spheres);
- the Euler characteristic of each prefix star-neighbourhood agrees with that of the corresponding graph neighbourhood in \(K\), for all 447 prefixes.

Thus the two degree-zero maps required for the §9.3 injection screen are injective for this candidate. This is only an \(H_0\) and local-link certificate. Equality of Euler characteristics and connectedness do **not** prove the strong deformation retractions in Condition (1), nor the full homotopy equivalences in Condition (3). Those remain separate proof obligations.

## 6. Reproducibility

- Construction and exact audit: scripts/audits/q6_global_split_port_handlebody_double.py
- Workflow: .github/workflows/q6-global-split-port-double.yml
- Passing run: [GitHub Actions 48192494957](https://github.com/fabianleonaressi95/theorem/actions/runs/48192494957)
- Uploaded certificate: q6-global-split-port-double (artifact ID 16232415450)

The executable audit checks the full face-incidence tables, the boundary surface, edge and vertex links, orientability, connectedness, the double, the exact induced core, and the relative prefix/link screens.

## 7. Logical boundary

This theorem establishes a PL handlebody thickening of \(Q_6\) and its double. It does **not** yet establish:
1. the full hereditary railway/métro Conditions (1)–(3);
2. the exact strong deformation retractions and complementary homotopy equivalences;
3. the degree-two envelope identity \(\mathcal A^2(U)=\mathcal A^2(\Delta)\);
4. the dimension-four Artinian/socle and generic Lefschetz certificate;
5. the full conclusion of Adiprasito Theorem 9.2 for this Q6 candidate.

These statements remain OPEN until proved independently.


## 8. Frozen simplicial input for the Adiprasito Track A railway

The construction script now emits a machine-readable `frozen_input_manifest` inside `q6_global_split_port_double_certificate.json`. This manifest is the canonical input contract for the Track A railway and for any later Stanley–Reisner computation.

It records:
- the binary-reflected Gray order used to choose the st-numbering endpoints;
- the full deterministic 448-vertex st-numbering of the subdivided Q6 core;
- the exact 576 core edges and a canonical SHA-256 digest;
- the unrefined doubled triangulation digest;
- the relative ambient triangulation f-vector and the SHA-256 digest of its canonical tetrahedron set;
- the prefix convention and the exact star-union membership rule;
- the coefficient field and simplicial boundary orientation convention.

The relative triangulation is reconstructed by the deterministic generator in `scripts/audits/q6_global_split_port_handlebody_double.py`. Its tetrahedra, sorted by vertex labels, are the canonical finite representation; all lower-dimensional simplices are recovered by downward closure. Hashes use unique sorted simplices, length-prefixed little-endian uint32 vertex labels. The ordered core filtration has a separate order-sensitive hash.

**Important distinction:** the 64-vertex Gray order is used only to choose the two endpoints of the deterministic Even–Tarjan st-numbering. The actual Track A filtration is the resulting 448-vertex st-numbering of the subdivided core, not the 64-vertex Gray order and not the midpoint-product filtration in `Q6_CUBICAL_RAILWAY_NEIGHBOURHOODS.md`. These filtrations must not be conflated.

The workflow runs the full construction first, then regression tests the manifest schema, simplex-hash invariance, order sensitivity, core sizes, and relative triangulation f-vector. The generated JSON is uploaded as the `q6-global-split-port-double` Actions artifact.

This freezes the **combinatorial input and filtration**, not the métro proof. In particular, the relative subdivision is not claimed to be a simplicial subdivision relative to every star-union neighbourhood, and the manifest does not prove Conditions (1)–(3). The SDR, boundary-trace and terminal complementary-link homotopy obligations remain OPEN.
