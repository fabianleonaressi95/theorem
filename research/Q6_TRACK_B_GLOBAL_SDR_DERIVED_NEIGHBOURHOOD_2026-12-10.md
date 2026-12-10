# Track B: one global derived-neighbourhood construction gives all prefix SDRs

**Date:** 2026-12-10  
**Status:** exact auxiliary PL SDR lemma for the derived star-union (N_r); **not yet a proof of railway Condition (1)**. The railway-compatible induced subcomplex (U[W_r]), the tabula trace (N_{W_r}\Delta), and their simultaneous identifications remain OPEN. Conditions (2)–(3), (5′)–(6′), and Theorem 9.2 remain OPEN.

## 1. Fixed input

Let \(M\) be the combinatorial \(6\)-sphere triangulation used for Track B, and let \(\Gamma\subset M\) be the 304-vertex face-centred republic. The existing ambient construction/audit records that \(\Gamma\) is a **full (induced) subcomplex** of \(M\): every ambient simplex whose vertices all lie in \(V(\Gamma)\) is a simplex of \(\Gamma\). The global order
\[
v_1,\ldots,v_{304}
\]
is the face-centre order already fixed in the existing hereditary-republic audit script.

For \(0\le r\le304\), put
\[
W_r=\{v_1,\ldots,v_r\},\qquad
\Gamma_r=M[W_r]=\Gamma[W_r].
\]
The equality is exactly where fullness of \(\Gamma\subset M\) is used. It prevents extra ambient simplices on \(W_r\) from appearing in the target.

## 2. Simultaneous construction in one subdivision

Take the barycentric subdivision \(\operatorname{sd}M\). A vertex of \(\operatorname{sd}M\) is denoted \(b_\sigma\), where \(\varnothing\ne\sigma\in M\) is an original simplex.

For each prefix define
\[
N_r=\bigcup_{w\in W_r}\overline{\operatorname{st}}_{\operatorname{sd}M}(b_{\{w\}}),
\qquad
U=N_{304}.
\tag{2.1}
\]
Thus every \(N_r\) is a subcomplex of the **same** \(U\), in the **same** triangulation, and \(N_r\subseteq N_{r+1}\). Each selected closed star is already contained in \(U\), so
\[
\overline{\operatorname{st}}_{\operatorname{sd}M}(b_{\{w\}})
=
\overline{\operatorname{st}}_{U}(b_{\{w\}}).
\]
Hence (2.1) is literally the required star union inside \(U\), not merely an ambient substitute. No separate regular-neighbourhood choices are made at different prefixes.

A simplex of \(\operatorname{sd}M\) is a chain
\[
\sigma_0\subsetneq\sigma_1\subsetneq\cdots\subsetneq\sigma_q
\]
of nonempty simplices of \(M\). Such a chain belongs to \(N_r\) exactly when its smallest face meets \(W_r\):
\[
\sigma_0\cap W_r\ne\varnothing.
\tag{2.2}
\]
Indeed, if \(w\in\sigma_0\cap W_r\), the chain can be augmented by the singleton face \(\{w\}\), so it lies in the closed star of \(b_{\{w\}}\). The converse follows from the definition of a closed star.

Equivalently, (2.1) is the closed derived neighbourhood of the full subcomplex \(\Gamma_r\). A chain in the closed star of the barycentric vertex \(b_\tau\), for \(\tau\in\Gamma_r\), is comparable with \(\tau\). If its faces lie below \(\tau\), its smallest face is a nonempty subface of \(\tau\), hence meets \(W_r\); if they lie above \(\tau\), they all contain \(\tau\), hence also meet \(W_r\). Conversely, (2.2) places the chain in the star of \(b_{\{w\}}\) for any \(w\in\sigma_0\cap W_r\). Thus the union of stars of the vertices of \(\operatorname{sd}\Gamma_r\) equals (2.1).

The standard PL derived-neighbourhood theorem therefore gives that every \(N_r\) is a codimension-zero PL regular neighbourhood of \(|\Gamma_r|\) in \(M\). Since \(N_r\subset U\), this supplies the required nested prefix neighbourhoods inside one \(U\).

### 2.1 Exact star-separation property

For distinct \(v,w\in V(\Gamma)\), in \(\operatorname{sd}M\),
\[
\overline{\operatorname{st}}(b_{\{v\}})
\cap
\overline{\operatorname{st}}(b_{\{w\}})
=
\begin{cases}
\varnothing,&\{v,w\}\notin\Gamma,\\[2mm]
\Delta\!\left(\{\sigma\in M:\{v,w\}\subseteq\sigma\}\right),
&\{v,w\}\in\Gamma,
\end{cases}
\tag{2.3}
\]
where the second line is the order complex of the upper interval of ambient faces containing the edge \(\{v,w\}\). Indeed, a chain lies in both closed stars exactly when every face in it contains both \(v\) and \(w\). If the edge is absent, fullness of \(\Gamma\subset M\) rules out any ambient face containing both vertices, so the intersection is empty. If the edge is present, the intersection is generally **not** contained in \(\operatorname{sd}\Gamma\): ambient cofaces of the edge may extend outside the tabula.

Thus every pair of non-adjacent tabula vertices has disjoint closed stars in the derived triangulation. This is the star-separation feature emphasized in Adiprasito's §7.1. The finite audit checks all
\[
\binom{304}{2}=46\,056
\]
pairs: 1,152 adjacent and 44,904 non-adjacent. The assertion for adjacent pairs is the exact upper-interval description (2.3), not a claim that their intersection lies in the tabula.

## 3. Explicit strong deformation retraction

Let \(P_r\) be the face poset
\[
P_r=\{\sigma\in M:\ \sigma\ne\varnothing,\ \sigma\cap W_r\ne\varnothing\}.
\]
By (2.2), \(N_r\) is exactly the order complex \(\Delta(P_r)\).

Define
\[
\rho_r:P_r\longrightarrow F(\Gamma_r),\qquad
\rho_r(\sigma)=\sigma\cap W_r,
\tag{3.1}
\]
where \(F(\Gamma_r)\) is the poset of nonempty faces of \(\Gamma_r\), ordered by inclusion.

This is well-defined: \(\sigma\cap W_r\ne\varnothing\), and fullness gives
\[
\sigma\cap W_r\in\Gamma_r.
\]
It is order-preserving, since \(\sigma\subseteq\tau\) implies
\(\sigma\cap W_r\subseteq\tau\cap W_r\). It is a retraction because
\[
\rho_r(\tau)=\tau\quad\text{for every }\tau\in F(\Gamma_r).
\]
Finally,
\[
\rho_r(\sigma)\subseteq\sigma
\]
for every \(\sigma\in P_r\). Thus the two order maps
\[
\operatorname{id}_{P_r},\qquad
\iota_r\circ\rho_r
\]
are related by the order homotopy \(\iota_r\rho_r\le\operatorname{id}_{P_r}\). The induced simplicial homotopy on order complexes is relative to \(\Delta(F(\Gamma_r))=\operatorname{sd}\Gamma_r\), because the two maps agree on that subposet. Consequently it is a **strong deformation retraction**
\[
\boxed{\quad N_r\searrow\operatorname{sd}\Gamma_r.\quad}
\tag{3.2}
\]
Identifying \(|\operatorname{sd}\Gamma_r|=|\Gamma_r|\), this is the required SDR onto the prescribed induced prefix subcomplex. Formula (3.1) is the finite combinatorial retraction map; the order homotopy gives its canonical relative PL homotopy.

The construction is natural in \(r\): if \(r\le s\), the inclusions \(P_r\subseteq P_s\) and the maps \(\rho_r,\rho_s\) commute on every face in \(P_r\):
\[
\rho_s(\sigma)\cap W_r
=\sigma\cap W_s\cap W_r
=\sigma\cap W_r
=\rho_r(\sigma).
\]
So the prefix retractions are compatible under restriction, not merely independently existent.

### 3.1 A second, relative retraction: ambient derived neighbourhood to tabula trace

Let \(P_r(M)\) be as above and let
\[
P_r(\Gamma)=\{\tau\in\Gamma:\tau\ne\varnothing,\ \tau\cap W_r\ne\varnothing\}.
\]
Because \(\Gamma\) is full in \(M\), the map
\[
\pi_r:P_r(M)\longrightarrow P_r(\Gamma),\qquad
\pi_r(\sigma)=\sigma\cap V(\Gamma)
\tag{3.3}
\]
is well-defined: \(\sigma\) meets \(W_r\subseteq V(\Gamma)\), so the intersection is nonempty; fullness makes it a face of \(\Gamma\). It is order-preserving, satisfies \(\pi_r(\sigma)\subseteq\sigma\), and fixes \(P_r(\Gamma)\). Hence it induces a strong deformation retraction
\[
N_r(M)\searrow N_r(\Gamma),
\tag{3.4}
\]
where \(N_r(\Gamma)\) is the same derived star-union formed inside the tabula \(\Gamma\).

The map \(\rho_r\) of (3.1), restricted to \(P_r(\Gamma)\), then gives
\[
N_r(\Gamma)\searrow \operatorname{sd}\Gamma_r.
\tag{3.5}
\]
Thus there is an explicit two-stage relative diagram
\[
N_r(M)\searrow N_r(\Gamma)\searrow\operatorname{sd}\Gamma_r.
\tag{3.6}
\]
Both order homotopies fix the final target pointwise. This supplies more than an abstract homotopy equivalence: the first retraction is relative to the tabula trace, and the second is relative to the induced prefix.

**Railway caveat.** Diagram (3.6) is in the barycentric derived triangulation. It does not by itself provide the railway's prescribed single vertex order on the vertices of an unsplit tabula, nor prove that every initial segment in a triangulation preserving that tabula has exactly this trace. The identification of the target in (3.6) with the precise \(U[W_r]\) in the chosen railway triangulation must still be made explicitly. No Condition (1) status is upgraded on this basis.

## 4. Exact scope: auxiliary derived-neighbourhood theorem

For the Track B 304-vertex order, the argument applies to **every** nonempty prefix, including the full prefix. It establishes, in one common barycentric derived triangulation:

1. the star-union identity (2.1);
2. nestedness \(N_r\subseteq U\);
3. regular-neighbourhood status of every derived \(N_r\) around \(\Gamma_r\);
4. the explicit relative order retraction \(N_r(M)\searrow N_r(\Gamma)\);
5. the second retraction \(N_r(\Gamma)\searrow\operatorname{sd}\Gamma_r\);
6. naturality of these maps for the 304-prefix filtration;
7. disjointness of closed stars for all non-adjacent tabula-vertex pairs.

This is an exact auxiliary PL theorem, conditional on the ambient-fullness assertion from the facet audit. It is **not yet a proof of railway Condition (1)**: the identification of the final target with the precise \(U[W_r]\), in a triangulation preserving the railway's ordered tabula vertices, has not been supplied. Nor has the complete railway diagram been checked for every prefix. The finite audit checks all 46,056 tabula-vertex pairs and the actual 304-vertex order with all 303 proper prefix subcomplexes; the universal poset proof handles all ambient simplices using the imported fullness premise.

## 5. Boundary trace: exact SDR and the remaining manifold test

Write \(X=V(M)\setminus V(\Gamma)\). The boundary of the derived regular neighbourhood \(U\) has the face-poset description
\[
\partial U=\Delta(P_\partial),\qquad
P_\partial=\{\sigma\in M:\sigma\cap V(\Gamma)\ne\varnothing,\
\sigma\cap X\ne\varnothing\}.
\tag{5.1}
\]
Indeed, for a chain in \(P_\Gamma\), the link in \(U=\Delta(P_\Gamma)\) is a join of ordinary face-poset intervals with the lower interval
\[
\Delta\{\rho:\varnothing\ne\rho\subsetneq\sigma_0,\
\rho\cap V(\Gamma)\ne\varnothing\},
\]
where \(\sigma_0\) is the smallest face in the chain. If \(\sigma_0\) lies in \(\Gamma\), this lower interval is \(\operatorname{sd}(\partial\sigma_0)\), a sphere. If \(\sigma_0\) is mixed, it is the derived neighbourhood in \(\partial\sigma_0\) of the nonempty proper face \(\sigma_0\cap V(\Gamma)\), hence a PL ball. Thus the boundary simplices are exactly the chains whose smallest face is mixed, giving (5.1).

The trace \(T_r=N_r\cap\partial U\) is
\[
T_r=\Delta(P_{\partial,r}),\qquad
P_{\partial,r}=\{\sigma\in P_\partial:\sigma\cap W_r\ne\varnothing\}.
\tag{5.2}
\]
Define
\[
Q_r=\{\sigma\in M:
\varnothing\ne\sigma\cap W_r,\quad
\sigma\cap X\ne\varnothing,\quad
\sigma\cap(V(\Gamma)\setminus W_r)=\varnothing\}.
\tag{5.3}
\]
For every \(\sigma\in P_{\partial,r}\), the face
\[
q_r(\sigma)=\sigma\cap(W_r\cup X)
\tag{5.4}
\]
is mixed, meets \(W_r\), belongs to \(Q_r\), and is contained in \(\sigma\). Conversely, every face containing a member of \(Q_r\) belongs to \(P_{\partial,r}\). Hence \(P_{\partial,r}\) is the upper closure of \(Q_r\) in \(P_\partial\). The order map \(q_r:P_{\partial,r}\to Q_r\) is order-preserving, fixes \(Q_r\), and satisfies \(q_r(\sigma)\subseteq\sigma\). It gives the exact relative SDR
\[
\boxed{\quad T_r=N_r\cap\partial U\searrow K_r^\partial:=\Delta(Q_r).\quad}
\tag{5.5}
\]
This determines the homotopy type of every boundary trace by an explicit finite poset map.

**What (5.5) does not prove.** An SDR does not imply that \(T_r\) is a PL manifold with boundary, so it does not yet prove railway Condition (2). The obvious star-neighbourhood argument around \(K_r^\partial\) has a concrete obstruction: take an ambient 6-simplex whose republic triangle is \(\{a,b,c\}\), with external vertex \(x\), and a prefix containing \(a,b\) but not \(c\). The boundary vertices \(b_{\{a,x\}}\) and \(b_{\{b,x\}}\) are non-adjacent in \(K_r^\partial\), but their closed stars in \(\partial U\) meet at \(b_{\{a,b,c,x\}}\), which is outside \(K_r^\partial\). Thus the non-adjacent-star separation needed to infer a regular neighbourhood is not automatic for this boundary core. A compatible relative subdivision or a different boundary core is still required.

Accordingly, Condition (2) remains **OPEN** for the current derived model. The exact trace SDR (5.5) is retained as a useful input for the boundary repair; it is not promoted to a manifold certificate.

## 6. Exact limits — not silently promoted

This construction does **not** by itself certify:

- the full railway Condition (1), including the exact (U[W_r]) and tabula-trace identifications in the railway triangulation;
- Condition (2): that \(N_r\cap\partial U\) is the required regular neighbourhood in \(\partial U\);
- Conditions (5′)–(6′): the actual \(H_0\) and \(H_1\) maps of these exact \(N_r\) and complementary manifold pieces;
- the degree-three envelope identity \(\mathcal A^3(U)=\mathcal A^3(\Gamma)\);
- the Artinian/socle algebra, Lefschetz maps, biased Poincaré pairings, or Theorem 9.2.

In particular, the core \(H_1\) calculation is not substituted for \(H_1(N_r)\) or for the complement. The six-dimensional ambient target still requires the degree-one injections.

## 7. Relative stellar subdivision of the equatorial hypersurface

The initial star-separation prerequisite in Adiprasito §7.1 is now constructed independently of the boundary-core issue. Let \(S\cong S^5\) be the equatorial hypersurface in the suspension \(M\cong S^6\), containing the full republic \(\Gamma\). Stellar-subdivide every positive-dimensional face \(\sigma\in S\setminus\Gamma\), in decreasing dimension, applying the same moves in \(M\). No face of \(\Gamma\) is subdivided, so the 304 republic vertices and their order remain unchanged.

This is the relative barycentric subdivision of \(S\) with respect to \(\Gamma\). When \(\sigma\) is processed, all its proper cofaces outside \(\Gamma\) have already been subdivided; no coface in \(\Gamma\) can contain \(\sigma\), since \(\Gamma\) is a subcomplex. Thus the new barycentre \(b_\sigma\) is adjacent to original republic vertices exactly in \(\sigma\cap V(\Gamma)\). Fullness makes this set a face of \(\Gamma\). Every old external vertex loses all direct republic edges because all cross-edges are subdivided. Consequently, in the resulting hypersurface \(S'\),
\[
\overline{\operatorname{st}}_{S'}(v)\cap
\overline{\operatorname{st}}_{S'}(w)\subseteq\Gamma
\quad\text{for every nonedge }\{v,w\}\text{ of }\Gamma.
\]
The complete finite stellar schedule, by dimension and with SHA-256 digest, is audited in \`research/Q6_RELATIVE_REPUBLIC_STAR_SEPARATION_2026-12-10.md\`.

**Scope distinction.** This closes the preliminary star-separation step for the 304-vertex republic on the hypersurface. It does not repair the separate boundary-core intersection in §5, and it does not yet extend \(\Gamma\) to the required tabula \(\Delta\supset\Gamma\). The local link-disk repairs and the actual métro \(U\) remain open.

## 8. Reproducibility

- Input/order: the existing hereditary-republic audit script.
- New finite prefix audit: the new Track B global-SDR audit script.
- Regression test: the new Track B global-SDR test.
- Ambient fullness premise: the codimension-zero filtered-neighbourhood note, §1 (ambient facet audit: every 6-simplex meets the republic vertices in exactly one republic triangle, and every republic triangle occurs).
- This note proves only the auxiliary order-poset SDR theorem; the test checks the finite republic-prefix input, not the ambient PL regular-neighbourhood or railway axioms. CI status and mathematical status are recorded separately.
