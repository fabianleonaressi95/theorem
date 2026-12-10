# Q6 Track B: relative derived boundary cores

**Status: exact auxiliary PL construction; not yet the boundary-trace condition of a métro.**

## 1. Boundary face poset

Let (M) be the ambient combinatorial (S^6), (Gammasubset M) the full 304-vertex republic, (X=V(M)\setminus V(\Gamma)), and (P_\partial) the poset of nonempty mixed faces:
[
P_\partial=\{\sigma\in M: \sigma\cap V(\Gamma)\ne\varnothing,\sigma\cap X\ne\varnothing\}.
]
The derived boundary is (L=\Delta(P_\partial)). For a prefix (W) define
[
Q_W=\{\sigma\in P_\partial:
\varnothing\ne\sigma\cap V(\Gamma)\subseteq W\},
\qquad K_W=\Delta(Q_W).
]
Then (Q_W\subseteq Q_{W'}) for (W\subseteq W'), hence (K_W\subseteq K_{W'}). Moreover (K_W) is the full induced subcomplex of (L) on the vertex set (Q_W): a simplex of (L) is a chain in (P_\partial), and a chain all of whose elements lie in (Q_W) is exactly a simplex of (\Delta(Q_W)).

## 2. Relative barycentric repair of the star-intersection defect

Subdivide the boundary once, replacing (L) by (\operatorname{sd}L). For every nonempty simplex (F\in K_W), let (b_F) be its barycentre and put
[
D_W=\bigcup_{F\in K_W,,F\ne\varnothing}
\overline{\operatorname{st}}_{\operatorname{sd}L}(b_F).
]
This is the closed derived neighbourhood of (K_W) in (L). By the PL derived-neighbourhood theorem, (D_W) is a regular neighbourhood of (K_W) in the boundary manifold. Since (K_W\subseteq K_{W'}), the same subdivision gives a nested family (D_W\subseteq D_{W'}) for every prefix.

### Star-separation lemma

Let (K\) be a full subcomplex of a simplicial complex (L). In (\operatorname{sd}L), the closed stars of any two nonadjacent vertices of (\operatorname{sd}K) intersect only inside (\operatorname{sd}K).

**Proof.** Vertices of (\operatorname{sd}L) are nonempty faces of (L). Let (F,G\in K) be incomparable faces, so their barycentric vertices are nonadjacent in (\operatorname{sd}K). A vertex (H) in the intersection of their closed stars must be comparable with both (F) and (G). If (H\subseteq F,G), then (H\in K) because (K) is a subcomplex. If (F,G\subseteq H), then (H) contains (F\cup G); fullness of (K) forces (H\in K). The mixed comparability cases would make (F,G) comparable, contrary to assumption. Thus every vertex in the intersection belongs to (\operatorname{sd}K), and the entire intersection does. (\square)

This is the exact local separation property that failed for the original boundary core. In particular, the common upper face (\{a,b,c,x\}\) in the previous counterexample cannot remain a common star point after the boundary barycentric subdivision unless it belongs to the core.

## 3. What is and is not repaired

The construction gives, for all 304 prefixes, a common boundary subdivision and a nested family of genuine PL regular neighbourhoods (D_W) of the explicit boundary cores (K_W). It repairs the *star-intersection criterion* at the level of these derived cores without moving, deleting, or reordering any of the 304 tabula vertices: the subdivision is confined to the boundary, and can be extended over a collar relative to the tabula.

It does **not** prove
[
D_W=(N_WU)\cap\partial U.
]
The old trace (T_W=(N_WU)\cap\partial U) is a different subcomplex; merely subdividing it does not change its underlying polyhedron. A further relative collar/surgery construction is needed to replace the old trace by (D_W) while preserving the interior star-union identities in Condition (1), the terminal-link condition (3), and all prefix compatibilities. This realization is the remaining OPEN step; no métro or Theorem 9.2 status is upgraded.

## 4. Reproducibility

- `scripts/audits/q6_boundary_core_derived_subdivision.py`
- `tests/test_q6_boundary_core_derived_subdivision.py`

The finite test reproduces the four-vertex local obstruction and verifies the star-separation lemma after barycentric subdivision for the three nonempty prefixes in that model. The general statement above is proved at the poset level; the test is a regression test, not a computation over the full ambient (S^6).
