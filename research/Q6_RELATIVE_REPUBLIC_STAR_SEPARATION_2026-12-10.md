# Q6: relative stellar subdivision of the hypersurface, fixing the 304-vertex republic

**Status: EXACT_CERTIFICATE — relative stellar schedule and star-separation theorem.**  
**Scope:** the initial fine-subdivision step in Adiprasito §7.1. This is not yet a codimension-zero métro.

## 1. Geometric setting

Let (S\cong S^5) be the equatorial hypersurface in the explicit suspension (M\cong S^6). The 23,040 facets of (S) are obtained by removing the north suspension vertex from the corresponding facets of (M). The 304-vertex republic (\Gamma\subset S) is full and has
[
(f_0,f_1,f_2)(\Gamma)=(304,1152,960).
]
Its existing global order (v_1,\ldots,v_{304}) is retained verbatim.

## 2. Relative stellar schedule

For every nonempty face (\sigma\in S\setminus\Gamma) of positive dimension, perform a stellar subdivision at (\sigma), processing faces in **decreasing dimension** (all 5-faces first, then 4-faces, down to edges). Do not subdivide any face of (\Gamma), and do not replace any vertex of (\Gamma).

This is the relative barycentric subdivision of (S) with respect to (\Gamma). It is a finite deterministic construction. The audit enumerates all faces from the 23,040 equatorial facets, records the number of operations in each dimension and hashes the complete ordered schedule. The resulting triangulation is a PL subdivision of (S), and (\Gamma) remains literally the same subcomplex with the same 304 vertices and order.

## 3. Star-separation theorem

In the relative barycentric subdivision, every new vertex (b_\sigma), for (\sigma\notin\Gamma), is adjacent to original republic vertices only when they belong to (\sigma). Hence its republic-neighbour set is
[
V(\sigma)\cap V(\Gamma),
]
which spans a face of (\Gamma), since (\Gamma\) is a subcomplex. Every old vertex outside (\Gamma) loses all direct edges to (\Gamma), because every cross-edge is among the subdivided 1-faces.

Therefore every vertex outside (\Gamma) has a republic-neighbour set spanning a simplex of (\Gamma). If (v,w\in V(\Gamma)) are nonadjacent, no vertex outside (\Gamma) can be adjacent to both. A simplex in
[
\overline{\operatorname{st}}(v)\cap
\overline{\operatorname{st}}(w)
]
that is not contained in (\Gamma) would contain an outside vertex adjacent to both, a contradiction. Thus
[
oxed{\quad
\overline{\operatorname{st}}_{S'}(v)\cap
\overline{\operatorname{st}}_{S'}(w)
\subseteq\Gamma
\quad\text{whenever }\{v,w\}\notin\Gamma.
\quad}
]
This is exactly the star-separation property required in the preliminary hypersurface subdivision step of Adiprasito §7.1. It holds simultaneously for every prefix of the unchanged order.

## 4. What this closes—and what it does not

**Closed:** the finite relative stellar subdivision of the equatorial hypersurface, relative to the 304-vertex republic, and the proof that stars of nonadjacent republic vertices intersect only inside the republic.

**Still open:** extending the republic to the required tabula (\Delta\supset\Gamma) while preserving the needed acyclicity/envelope properties; constructing the hypersurface railway (U\) by the link-disk repairs; realizing all prefix star unions as regular-neighbourhood manifolds; and verifying boundary and terminal-link conditions (1)–(3), plus the homology injections (5′)–(6′).

In particular, this construction is **not** presented as a repair of the old boundary trace (T_W=(N_WU)\cap\partial U). It solves the separate, earlier star-separation step on the hypersurface (S), which is a necessary input to the inductive railway construction.

## 5. Reproducibility

- `scripts/audits/q6_relative_republic_star_separation.py`
- `tests/test_q6_relative_republic_star_separation.py`

The audit reconstructs the equatorial facets, enumerates every non-republic face of positive dimension, fixes the descending-dimensional stellar schedule, checks that every new barycentre has a republic-neighbour set that is a face of (\Gamma), and records the exact schedule hash.
