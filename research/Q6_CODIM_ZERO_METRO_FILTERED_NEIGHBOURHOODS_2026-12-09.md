# Q6 codimension-zero métro: status of the PL construction

**Corrected status (2026-12-10): abstract existence is guaranteed by Adiprasito §9.3; no explicit finite métro witness is yet constructed in the repository.** The previous version described a nested regular-neighbourhood system as if the regular-neighbourhood theorem automatically supplied all the simultaneous star-union identities. That implication was not established, so it is withdrawn.

## 1. Ambient combinatorial sphere and republic

Let \(C=[0,1]^6\). Triangulate each square by coning its boundary 4-cycle to a square-centre. For every cube face of dimension 3, 4, or 5, cone its already triangulated boundary to a new face-centre. The resulting triangulation of \(\partial C\) is a combinatorial \(S^5\). Its suspension by two distinct vertices is a combinatorial \(S^6\), denoted \(M\).

The explicit ambient triangulation has 538 vertices and 46,080 six-simplices. Let \(\Gamma\) be the face-centre republic: the 64 cube vertices, 240 square-centres, and four triangles in every square. Its f-vector is
\[
f(\Gamma)=(304,1152,960).
\]
The ambient facet audit proves that every six-simplex of M meets \(V(\Gamma)\) in exactly one triangle of \(\Gamma\), and every republic triangle occurs. Hence \(\Gamma\) is a full (induced) subcomplex of M.

## 2. What is available for the candidate métro

The abstract existence gate is closed by the final statement of Adiprasito §9.3: hereditary octavian railways in combinatorial \((d-1)\)-manifolds exist for every subcomplex of dimension at most \(d/2-1\). Here \(M=S^6\), \(d=7\), and \(\dim\Gamma=2\le 5/2\). The resulting métro exists abstractly. The remaining items below concern an explicit finite triangulation and machine-checkable maps, not existence from scratch.

A closed regular neighbourhood of \(|\Gamma|\) in M exists by PL regular-neighbourhood theory. This gives a codimension-zero 6-manifold candidate \(U\). However, this existence statement alone does **not** show that one common triangulation of U realizes, for every initial segment W, the exact identity
\[
N_WU=\bigcup_{w\in W}\operatorname{st}_wU
       =\bigcup_{v\in (U[W])^{(0)}}\operatorname{st}_vU,
\]
nor that every \(N_WU\) is a manifold with boundary and strongly deformation retracts to \(U[W]\). Those are simultaneous filtration requirements, not automatic consequences of choosing a regular neighbourhood of \(\Gamma\).

Likewise, the standard barycentric-coordinate normalization
\[
R_W(x)=
\frac{\sum_{v\in X_W}\lambda_v(x)v}
     {\sum_{v\in X_W}\lambda_v(x)}
\]
does prove a strong deformation retraction
\[
|\Gamma|\setminus|\Gamma[W]|\searrow |\Gamma[X_W]|
\]
for the **abstract republic**, because \(\Gamma[W]\) is induced. It does not by itself identify the complement of an actual manifold neighbourhood \(N_WU\) with that abstract complement.

## 3. New ambient-link homology input

The companion audit [Q6 ambient-link prefix/suffix homology audit](Q6_AMBIENT_LINK_PREFIX_SUFFIX_H1_2026-12-09.md) constructs every external link intersection
\[
L_x=\operatorname{lk}_M(x)[V(\Gamma)],\qquad x\notin V(\Gamma),
\]
and checks every nonempty prefix and suffix induced by the global 304-vertex order.

All 111,990 checks pass: the local complexes are connected and have \(H_1(-;\mathbb F_2)=0\), hence also rational \(H_1=0\). Together with the 2,000 connected cuts in the 304 republic-vertex links, this closes the ambient/local homology screen for the proposed star filtration.

It is a necessary local input for the PL link repair. It does **not** prove that the unions of closed stars are PL manifolds, nor Conditions (1)–(3).

## 4. Exact remaining métro obligations

For the codimension-zero métro in the manifold version of §9.3, the remaining work is:

1. Construct one finite relative subdivision and an actual codimension-zero PL submanifold \(U\subset M\).
2. In that same triangulation, verify the star-union identity and strong deformation retractions of Condition (1) for all 304 prefixes.
3. Verify that each restriction to \(\partial U\) is a regular neighbourhood (Condition (2)).
4. For every terminal vertex, construct the local link neighbourhood \(U_w\) and its complementary regular-neighbourhood piece, and prove the required homotopy equivalence (Condition (3)).
5. Compute the inclusions of the actual manifold pieces into M and certify the injections through degree \(k-2=1\) in (5′)–(6′).

The ambient-link homology audit supports item 4 but is not a substitute for its PL realization. The core prefix/suffix H1 audit supports item 5 but does not calculate the homology of the actual manifold pieces.

## 5. Scope

**Established:** explicit combinatorial \(S^6\); full induced republic; one global republic order; exact global H1 gates; all 2,000 republic-link connectivity cuts; all 111,990 external ambient-link prefix/suffix H1 gates.

**Not established as repository data:** a concrete finite métro (U), its simultaneous Conditions (1)–(3) realizations, or the actual chain maps for (5′)–(6′). Abstract existence is supplied by §9.3, but the local homology screens alone are not an explicit witness. The Artinian/Lefschetz computations are separate.
