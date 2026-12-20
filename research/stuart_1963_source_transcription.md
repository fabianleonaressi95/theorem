# Stuart 1963: source-grounded transformation transcription

**Purpose:** record the specific Stuart transformations that can currently be recovered from Robert E. Williams's 1972/1979 sourcebook, which explicitly cites Stuart (1963). This is a secondary-source transcription, not a substitute for inspecting Stuart's original 28-page article.

## 1. Provenance correction

The searchable excerpt used here is Robert E. Williams, *The Geometrical Foundation of Natural Structure: A Source Book of Design* (original edition 1972; Dover edition 1979), Chapter 6, section 6-5, pp. 216–220. It is **not** Arthur Loeb's *Space Structures*. The earlier repository note attributed this particular excerpt to Loeb; that attribution was incorrect and is corrected here.

Williams explicitly footnotes Duncan Stuart, “Polyhedral and Mosaic Transformations,” *Student Publications of the School of Design* 12(1) (1963), pp. 2–28, at the passage on pp. 217–218. Clinton's 2004 Bridges paper also lists Stuart's article and cites unpublished notes of Stuart held in Clinton's private collection.

## 2. Two-dimensional incidence-changing example

Williams describes a two-dimensional rotation-translation operation in which some vertices remain connected while others detach and reconnect later. Figure 6-15 is captioned as a transformation from the regular hexagonal tessellation \(\{6,3\}\) to the semiregular \(3.6.3.6\) tessellation.

This gives a concrete source-grounded *type* of incidence transition:

- initial stratum: hexagonal tiling, vertex figure \(6.6.6\);
- final stratum: trihexagonal tiling, vertex figure \(3.6.3.6\);
- transition: a subset of vertex incidences is released and later re-established.

The text does **not** provide a machine-readable list of which individual vertices/edges are retained or reconnected, nor coordinates or a time law for the transition. Therefore no finite incidence matrix for Figure 6-15 is claimed here.

Williams also reports further examples of the same kind, including \(\{4,4\}\to 3^2.4.3.4\) and \(\{3,6\}\to 3.6.3.6\), but the OCR of the notation and diagrams is imperfect. These should be checked against the page images before using their precise labels.

## 3. Three-dimensional rotation-translation rules

Williams states the following four construction rules for generating polyhedra:

1. Rotate each polyhedron face about an axis radiating from the polyhedron centre and passing through the face centre.
2. Translate each face along its axis while keeping the face perpendicular to that axis.
3. Maintain one connection between each pair of faces, either a vertex connection or a newly created edge.
4. Create new faces from the voids that appear as faces rotate and translate.

These rules make the construction more specific than the generic phrase “a Jitterbug-like motion”. They distinguish the moving face geometry from the incidence constraint that must remain active.

## 4. Explicit polyhedral sequence reported by Williams

The source gives the sequence

\[
\boxed{
\{3,4\}\longrightarrow\{3,5\}
\longrightarrow(3.4)^2
\longrightarrow\{4,3\}
}
\]

with the following interpretation:

- \(\{3,4\}\): octahedron;
- \(\{3,5\}\): icosahedron, appearing as an intermediate phase;
- \((3.4)^2\): cuboctahedral vertex figure / cuboctahedron;
- \(\{4,3\}\): cube.

At the \((3.4)^2\) stage, the triangular faces are removed; square faces are then positioned to obtain the cube. This is a face/edge transformation sequence, not merely a list of solids with similar symmetry.

Williams further describes a second sequence beginning at the cube:
\[
\{4,3\}\longrightarrow 3.4.3.4\longrightarrow 4.6^2,
\]
with the vertices of six square faces connected by edges that themselves rotate and translate along their axes. Because the OCR is imperfect, the endpoint notation and diagrams should be checked visually before this second sequence is promoted to a formal test case.

## 4a. Combinatorial stage inventory for Figure 6-18

The figure labels and Williams's prose support the following standard stage inventories. These are exact combinatorial invariants of the named solids, not a reconstruction of the moving face correspondences:

| Stage | Panels identified in text/caption | \\(V,E,F\\) | Face inventory | Vertex degree | \\(V-E+F\\) |
|---|---|---:|---|---:|---:|
| Octahedron \\(\\{3,4\\}\\) | a | (6,12,8) | 8 triangles | 4 | 2 |
| Icosahedron \\(\\{3,5\\}\\) | d,e | (12,30,20) | 20 triangles | 5 | 2 |
| Cuboctahedron \\((3.4)^2\\) | g,h | (12,24,14) | 8 triangles, 6 squares | 4 | 2 |
| Cube \\(\\{4,3\\}\\) | l | (8,12,6) | 6 squares | 3 | 2 |

For every stage, the face-edge incidence count equals \\(2E\\): respectively 24, 60, 48, and 24. This is a consistency check on the standard closed polyhedral surfaces. The machine-readable inventory and its regression checks are in data/stuart_figure_6_18_stage_inventory.json, scripts/audit_stuart_figure_6_18.py, and tests/test_stuart_figure_6_18.py.

**Limit:** the f-vectors and face-size inventories do not encode which face is connected to which vertex or edge. They therefore do not determine the transition maps.


## 4b. Panel-level event ledger and incidence surgery

A closer reading of the Figure 6-18 caption and the following paragraph gives a finer event sequence:

| Panel | Source-supported interpretation | What is not inferred |
|---|---|---|
| a | octahedron \\(\\{3,4\\}\\) | moving-face coordinates |
| d | icosahedral mid-phase pose, grouped with e in the prose | no separate geometric meaning assigned to the d/e distinction |
| e | icosahedron \\(\\{3,5\\}\\), mid-phase | no vertex/face bijection to the octahedron |
| g | cuboctahedral phase \\((3.4)^2\\); triangular faces are removed | no identities for the eight individual triangles |
| h | square faces are positioned in the polyhedron | no face-by-face correspondence is claimed |
| l | cube \\(\\{4,3\\}\\) | no vertex/edge map from the preceding panel |

The caption identifies the named configurations, while the prose specifically says that the triangular faces are removed at g and the square faces are positioned at h. Since the cuboctahedron has eight triangular and six square faces, the event ledger records eight triangle deletions and six square-face placements as **counts inferred from the standard solid inventories**, not as face identities.

This changes the appropriate formal target. A single cellular chain map across the whole g-to-h operation is not justified by the source: the operation explicitly includes deletion and repositioning. A better candidate is a stratified incidence-surgery model, represented by a span/correspondence or a relative chain-complex construction. Which one is correct depends on the missing face identifications and boundary orientations.

The panel/event ledger is machine-readable in `data/stuart_figure_6_18_stage_inventory.json`. The status is **SOURCE_SUPPORTED_EVENT_ORDER / INCIDENCE_SURGERY_OPEN**. No exact transition matrix is claimed.

## 5. What can and cannot be formalised now

For each fixed stage \(X_j\), define its incidence complex
\[
C_2(X_j)\xrightarrow{\partial_2^{(j)}}C_1(X_j)
\xrightarrow{\partial_1^{(j)}}C_0(X_j).
\]

A proposed stage transition needs explicit maps
\[
F_k^{(j)}:C_k(X_j)\to C_k(X_{j+1})
\]
satisfying
\[
\partial_k^{(j+1)}F_k^{(j)}
=F_{k-1}^{(j)}\partial_k^{(j)}.
\]

The source gives enough information to identify the changing-incidence phenomenon and the four geometric rules, but not enough to populate the matrices \(F_k^{(j)}\) uniquely. In particular:

- the face-axis directions and face trajectories are not tabulated;
- the exact retained/released/reconnected vertex pairs are not listed;
- the intermediate cell boundaries are not enumerated;
- no symmetry-equivariant map to C60 or Q6 is specified.

Thus the valid status is **SOURCE_SUPPORTED_MECHANISM / MATRIX_OPEN**, not an exact chain-map certificate.

## 6. Consequence for the Q6 programme

This is the right conceptual bridge: Stuart's construction moves between incidence strata, while Q6 supplies a fixed finite state space and its own cubical boundary operators. A legitimate comparison must be a *diagram of chain complexes and transition maps*, not a numerical identification of vertices.

The C60 → Kathara → Q6 obstruction already established in the separate transition audit remains unchanged: any chain map C60 → Kathara kills \(H_2\). The Stuart example is not asserted to factor through Kathara, nor is it identified with the C60 surface.

The next exact task is to digitise one source figure and recover its local before/after incidence lists. Only then can we solve the finite linear equations for \(F_0,F_1,F_2\) and check whether a cellular chain map exists.

## 7. References

- Robert E. Williams, *The Geometrical Foundation of Natural Structure: A Source Book of Design*, Dover, 1979, Chapter 6, §6-5, pp. 216–220. Searchable excerpt: https://www.scribd.com/document/486455209/The-Geometrical-Foundation-of-Natural-Structure-a-Source-Book-o-pdf
- Duncan R. Stuart, “Polyhedral and Mosaic Transformations,” *Student Publications of the School of Design* 12(1) (1963), pp. 2–28. NC State catalogue: https://d.lib.ncsu.edu/collections/catalog/ua110_200-003-cn0027-v12n1
- Joseph D. Clinton, “Intersecting Cylinders and the Jitterbug,” *Bridges* (2004), pp. 345–346: https://archive.bridgesmathart.org/2004/bridges2004-345.pdf

## Epistemic labels

- **SOURCE_SUPPORTED:** Williams's description of the two-dimensional reconnection example, the four three-dimensional rules, and the octahedron–icosahedron–cuboctahedron–cube sequence.
- **SECONDARY_SOURCE:** the transcription is from Williams, who cites Stuart; it is not direct inspection of Stuart's original.
- **OPEN:** original Stuart scan transcription; coordinates and constraints; complete stage incidence lists; explicit transition matrices; Q6 equivariance.
