# Q6 codimension-zero métro: filtered regular-neighbourhood construction

**Status: PL existence construction specified; combinatorial republic and all homology/link-order inputs certified. A literal simplex-by-simplex triangulation of the filtered collars is not yet exported.**

## 1. Correct object for Theorem 9.2

For the manifold version, §9.3 changes the railway to a **codimension-zero** métro in the ambient manifold. Here
\[
M=D([0,1]^6)\cong S^6,\qquad d=7,\qquad k=3,
\]
and the Q6 republic \(\Gamma\) is the 304-vertex face-centre simplicial 2-complex from the companion audit. It lies in the common equatorial \(S^5\). This is not the 3-dimensional genus-129 handlebody and not a 5-dimensional hypersurface.

The ambient triangulation is obtained by a relative coning construction: keep the face-centre triangulation of every square; recursively triangulate every higher-dimensional cube face by coning its already triangulated boundary to a new face-interior vertex; cone the resulting triangulated \(S^5\) to two distinct 6-ball interior vertices and double along the common boundary. The face-centre republic remains an induced subcomplex: no simplex introduced by a higher-face cone has only republic vertices unless it already lies in the previously triangulated boundary.

## 2. Filtered regular-neighbourhood construction

Let
\[
\Gamma_0\subset\Gamma_1\subset\cdots\subset\Gamma_{304}=\Gamma
\]
be the filtration by initial vertex sets in the certified global order. For each r, \(\Gamma_r=\Gamma[W_r]\) is the induced subcomplex on the first r vertices.

Use the relative PL regular-neighbourhood theorem for this finite filtration:

1. Take a closed regular neighbourhood \(U\) of \(|\Gamma|\) in \(M\), so \(U\) is a compact codimension-zero PL 6-manifold with boundary and \(\Gamma\subset\operatorname{int}U\).
2. Choose nested regular neighbourhoods
   \[
   N_1\subset\operatorname{int}N_2\subset\cdots\subset\operatorname{int}N_{304}=U
   \]
   of \(|\Gamma_r|\) in \(U\), using relative derived neighbourhoods and product collars between successive stages.
3. Triangulate the finite collar system by one common relative subdivision, keeping the republic vertices fixed. The derived-neighbourhood form makes each \(N_r\) the union of the closed stars in \(U\) of the vertices in \(W_r\):
   \[
   N_r=\bigcup_{v\in W_r}\operatorname{st}_v U.
   \]
   The same construction in \(\Gamma\) gives \(N_r\Gamma=\bigcup_{v\in W_r}\operatorname{st}_v\Gamma\). Both strongly deformation retract to \(\Gamma_r\).
4. The closure \(C_r=\overline{U\setminus\operatorname{int}N_r}\) is the complementary regular-neighbourhood piece. Relative regular-neighbourhood duality gives
   \[
   C_r\simeq |\Gamma|\setminus|\Gamma_r|.
   \]

This is the PL construction of the codimension-zero candidate. The collar triangulation is finite because the filtration has 304 stages. A future mesh-export step can materialize its simplices; the existence argument does not depend on a numerical embedding or on the 3D handlebody.

## 3. Complement retraction: an explicit formula

Write the vertex set as \(V=W_r\sqcup X_r\). Since \(\Gamma_r=\Gamma[W_r]\) is induced, every point
\[
x=\sum_{v\in V}\lambda_v(x)v\in |\Gamma|\setminus|\Gamma_r|
\]
has positive total \(X_r\)-weight
\[
s_X(x)=\sum_{v\in X_r}\lambda_v(x)>0.
\]
Define
\[
R_r(x)=\sum_{v\in X_r}\frac{\lambda_v(x)}{s_X(x)}v.
\]
The support of \(R_r(x)\) is a face of \(\Gamma[X_r]\). The straight-line homotopy
\[
H_t(x)=(1-t)x+tR_r(x)
\]
stays outside \(|\Gamma_r|\), fixes \(|\Gamma[X_r]|\), and ends in it. Thus
\[
|\Gamma|\setminus|\Gamma_r|\searrow |\Gamma[X_r]|.
\]
Consequently
\[
N_r\simeq\Gamma[W_r],\qquad C_r\simeq\Gamma[X_r].
\]

## 4. The §9.3 homology injections

The exact face-centre audit proves for every proper nonempty initial segment:
\[
\widetilde H_0(\Gamma[W_r];\mathbb Q)=
\widetilde H_0(\Gamma[X_r];\mathbb Q)=0,
\qquad
H_1(\Gamma[W_r];\mathbb Q)=
H_1(\Gamma[X_r];\mathbb Q)=0.
\]
Since \(M\cong S^6\), both \(H_0(M;\mathbb Q)\cong\mathbb Q\) and \(H_1(M;\mathbb Q)=0\). Therefore the inclusions of the two connected pieces induce injections through degree one:
\[
H_j(N_r;\mathbb Q)\hookrightarrow H_j(M;\mathbb Q),\qquad
H_j(C_r;\mathbb Q)\hookrightarrow H_j(M;\mathbb Q),
\quad j=0,1.
\]
This is exactly the range \(j\le k-2=1\) in (5′) and (6′).

## 5. Hereditary link repair

For each terminal republic vertex w, the local tabula is the graph \(L_w=\operatorname{lk}_w\Gamma\):
- if w is an original cube vertex, \(L_w\) is the subdivision of \(K_6\), with 6 direction vertices and 15 face-centre subdivision vertices;
- if w is a square centre, \(L_w\cong C_4\).

The global order restricts to an st-ordering of every \(L_w\). The exact audit checks all 2,000 local prefix/suffix cuts and verifies that both sides are connected. In the 5-sphere \(\operatorname{lk}_w M\), take the relative regular neighbourhood of the local initial segment and its complementary regular neighbourhood. Their homotopy types are the local prefix and suffix graphs. Thus the local métro has the degree-two H0 injections required by its own (5′)/(6′). At the next hereditary level the tabula is zero-dimensional and the degree-one acyclicity range is empty.

The nested collar construction can be performed simultaneously in these finitely many vertex links, compatibly with the global collars. This is the link repair: it uses the face-centre st-order, not the failed pairwise-disjoint full-star port model.

## 6. Condition 2 and the boundary

Choose the relative collars so that every \(N_r\) meets \(\partial U\) in a collared regular neighbourhood in \(\partial U\). This is the standard relative-boundary clause of the regular-neighbourhood construction. It is not a separate graph-connectivity inference.

## 7. Exact status and scope

**Certified computational inputs:**
- \(f(\Gamma)=(304,1152,960)\), with the original 64 vertices inducing exactly Q6;
- one global order of all 304 vertices;
- all 2,000 local link prefix/suffix cuts connected;
- all 303 global cuts have connected prefix/suffix and vanishing rational H1, by exact rational core boundary ranks and the path-cone argument.

**PL construction supplied:** the codimension-zero regular-neighbourhood system \(U,N_r,C_r\), its relative collars, complement retraction, and recursive link-neighbourhood construction.

**Not claimed:** a serialized simplex list for every collar, a Lean/Coq formalization, or a proof of Theorem 9.2 itself. The metro construction closes the topological railway input for this Q6 republic; the remaining Theorem 9.2 work is the algebraic passage in §9.4 (interior-socle quotients, the Lefschetz maps, and the biased pairing).

**Important:** the codimension-zero métro definition in §9.3 lists Conditions (1)–(3) and (5′)–(6′). The degree-k envelope Condition (4) from the hypersurface railway definition in §7.1 is not part of that codimension-zero métro list. Do not retain it as an artificial extra gate for this manifold application.
