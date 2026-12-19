# Q6 Track B: exact prefix retraction lemma and the remaining PL gap

**Date:** 2026-12-10  
**Status:** `EXACT_CERTIFICATE` for the abstract republic-complement SDR below; `OPEN` for the actual codimension-zero métro Condition (1). This note does not claim Theorem 9.2 or a completed métro.

## 1. Frozen Track B data

Let \(M\cong S^6\) be the fixed combinatorial 6-sphere and let \(\Gamma\subset M\) be the full induced face-centre republic with
\[
f(\Gamma)=(304,1152,960).
\]
Its 304 vertices are ordered by the frozen global order. For a prefix \(W=W_r\), write
\[
X_W=V(\Gamma)\setminus W,\qquad
\Gamma[W]=\{\sigma\in\Gamma:V(\sigma)\subseteq W\}.
\]
Fullness means that a simplex of \(M\) whose vertices all lie in \(V(\Gamma)\) is a simplex of \(\Gamma\). It is important not to confuse \(\Gamma[W]\) with a union of ambient vertex stars.

## 2. Exact strong deformation retraction of the abstract complement

For \(x\in|\Gamma|\), let \(\lambda_v(x)\) be its barycentric coordinate at \(v\in V(\Gamma)\). Put
\[
s_W(x)=\sum_{w\in W}\lambda_w(x),\qquad
s_X(x)=\sum_{v\in X_W}\lambda_v(x).
\]
Then
\[
x\in|\Gamma|\setminus|\Gamma[W]|
\quad\Longleftrightarrow\quad s_X(x)>0.
\]
Define
\[
R_W(x)=
\sum_{v\in X_W}\frac{\lambda_v(x)}{s_X(x)}\,v
\in|\Gamma[X_W]|.
\]
For \(0\le t\le1\), define the homotopy
\[
H_W(x,t)=
\sum_{w\in W}(1-t)\lambda_w(x)\,w
+
\sum_{v\in X_W}
\left(1+t\frac{s_W(x)}{s_X(x)}\right)\lambda_v(x)\,v.
\]
The coefficients are nonnegative and sum to
\[
(1-t)s_W+s_X+t s_W=1.
\]
The support remains inside the smallest simplex of \(\Gamma\) containing \(x\), so the formula is well-defined and continuous. At \(t=0\), \(H_W(x,0)=x\); at \(t=1\), \(H_W(x,1)=R_W(x)\). If \(x\in|\Gamma[X_W]|\), then \(s_W(x)=0\), hence \(H_W(x,t)=x\) for every \(t\). Therefore
\[
|\Gamma|\setminus|\Gamma[W]|
\ \searrow_{\mathrm{SDR}}\
|\Gamma[X_W]|.
\tag{2.1}
\]
This holds for every subset \(W\), hence simultaneously for all 304 frozen prefixes. It is an exact formula, not a numerical homology screen.

## 3. Derived-neighbourhood fact in the ambient sphere

There is also a standard derived-neighbourhood construction for each individual induced subcomplex. In the barycentric subdivision \(\operatorname{sd}M\), let
\[
N^{\mathrm{der}}_W
=
\overline{\operatorname{st}}_{\operatorname{sd}M}
\bigl(\operatorname{sd}\Gamma[W]\bigr).
\]
This is a PL regular neighbourhood of \(|\Gamma[W]|\) in \(M\), and the regular-neighbourhood collapse gives
\[
|N^{\mathrm{der}}_W|
\searrow_{\mathrm{SDR}}
|\Gamma[W]|.
\tag{3.1}
\]
The construction is exact for each \(W\). It is nested when \(W\subseteq W'\).

However, (3.1) is not by itself the railway Condition (1): the theorem requires one common triangulation of the chosen codimension-zero \(U\) in which the prescribed pieces are exactly
\[
N_WU=\bigcup_{w\in W}\operatorname{st}_{w}U
\]
and the target is the required induced subcomplex \(U[W]\). A barycentric subdivision changes the induced subcomplex on the original 304 vertices: those vertices alone no longer span the edges and triangles of \(\Gamma[W]\). Thus one may not identify \(N_W^{\mathrm{der}}\) with the required \(N_WU\) merely by notation. A relative triangulation preserving the republic and realizing all 304 star-union identities is still needed.

## 4. Why the earlier intersection formula is not a complete certificate

The poset formula
\[
\rho(F)=F\cap W
\]
is defined only on faces \(F\) for which \(F\cap W\ne\varnothing\), and its image is a face of \(\Gamma[W]\) because \(\Gamma\) is induced in \(M\). On the order complex of this face poset it is an order-preserving retraction and gives the abstract homotopy. It does not prove that the original, un-subdivided union of closed vertex stars is a regular-neighbourhood manifold. For example, in the path \(a-b-c\), the union of the closed stars of \(a\) and \(c\) is the connected path, whereas the induced subcomplex on \(\{a,c\}\) is two points. They cannot be related by a deformation retraction.

This is the precise reason the earlier proposal \(\rho(\sigma)=\sigma\cap W\), without a verified common derived triangulation and star identity, was insufficient.

## 5. What this closes and what remains open

**Closed exactly here**
- The barycentric-coordinate SDR (2.1) for every abstract republic prefix and its complementary induced subcomplex.
- The individual ambient derived-neighbourhood regular-neighbourhood/SDR fact (3.1).

**Still OPEN for the actual Track B métro**
1. Construct one relative PL triangulation of a codimension-zero \(U\subset M\) preserving the 304-vertex republic as the required induced subcomplex.
2. Prove in that same triangulation, for every one of the 304 prefixes, the exact star-union identity \(N_WU=\bigcup_{w\in W}\operatorname{st}_wU\), regular-neighbourhood manifold property, and SDR onto \(U[W]\).
3. Prove the boundary-trace regular-neighbourhood condition and all terminal complementary-link homotopy equivalences.
4. Compute the actual inclusion maps for the neighbourhood and complementary manifold pieces through \(H_1\). Since \(H_1(S^6;\mathbb Q)=0\), this requires \(H_1(N_WU;\mathbb Q)=H_1(C_W;\mathbb Q)=0\) for every required prefix.
5. Keep the 6-dimensional Track B evidence separate from the genus-129 3-dimensional Track A handlebody certificates.

The local ambient-link and prefix/suffix homology screens are necessary input for the link-repair construction, but they do not supply items 1–4. The global SDR/métro obligation is therefore **not** marked proved by this note.


## 6. Explicit meaning of the 304 vertices and the ambient 538

The word “republic” here denotes the following specific simplicial complex, not the cubical (2)-skeleton by itself and not the ambient sphere.

Let (Q_6=[0,1]^6) be the cubical (6)-cube. Its (64) original vertices and (192) cube edges are retained. For each of its
[
\binom 62 2^{6-2}=15\cdot16=240
]
square faces (F), introduce one distinct centre vertex (c_F) and cone the boundary (4)-cycle of (F) to (c_F). The resulting fan contributes four radial edges and four triangles per square. Thus
[
f_0(\Gamma)=64+240=304,
\]
[
f_1(\Gamma)=192+4\cdot240=1152,
\qquad
f_2(\Gamma)=4\cdot240=960.
]
No edge is added between two original cube vertices. Consequently the induced subcomplex on those (64) original vertices is exactly the (Q_6) graph.

The ambient combinatorial sphere (M\cong S^6) is a different object. It is obtained by recursively coning the already triangulated boundary of every cubical face of dimensions (3,4,5) to a new face-centre, triangulating the boundary (S^5=\partial[0,1]^6), and taking its suspension by two distinct apex vertices. Its vertex count is
[
f_0(M)=64+240+160+60+12+2=538.
]
The ambient triangulation has (46{,}080) six-simplices. The exact facet-incidence audit records that every ambient six-simplex meets (V(\Gamma)) in exactly one triangle of \(\Gamma\), and every one of the (960) triangles occurs; this is the certificate that \(\Gamma\) is a full (induced) subcomplex of (M).

**Prefix-count convention.** The frozen order has (304) vertices. It defines (305) nested sets (W_r=\{v_1,\ldots,v_r\}), for (r=0,\ldots,304), including the empty and full sets. There are (303) proper nonempty cuts (r=1,\ldots,303). Therefore “304 vertices”, “305 prefix stages”, and “303 proper nonempty cuts” must not be interchanged in slides or audit summaries.
