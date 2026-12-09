# Haramein 64-TG: source constraints and exact arithmetic audit

**Date:** 2026-12-04  
**Status:** source-derived constraints audited exactly; full coordinate reconstruction remains open.

## 1. Why this audit is separate from the Q6 chain

The connected Q6 construction in the companion dossier is a valid, exact 64-tetrahedron PL 3-ball with a rational, non-overlapping Euclidean realization. It is not automatically the Haramein 64-Tetrahedron Grid (64-TG). The published descriptions impose additional invariants that the Q6 chain does not satisfy.

This audit deliberately separates:
- exact consequences of reported counts and volume formulas;
- source descriptions that still lack explicit coordinates/incidence;
- the invariants of our constructed Q6 chain.

## 2. Source statements to be reconciled

### 2.1 The 40+24 account

Jerry Gin's 2016 article *Fundamental Pattern and Consciousness* describes an IVM built in layers of $10+6+3+1=20$ tetrahedra. It describes two IVMs merged into a star-tetrahedron structure, giving 40 tetrahedra, then 24 additional tetrahedra (three associated with each of the eight star vertices), giving 64. The same passage also says the resulting structure can be viewed as eight star tetrahedra coming together.

Source: https://www.academia.edu/80760246/Fundamental_Pattern_and_Consciousness (section “The Fundamental Pattern of the Isotropic Vector Matrix”).

This is a textual construction recipe, not yet a complete combinatorial specification: it does not provide a vertex list, oriented tetrahedron list, or face-incidence table from which the 40+24 decomposition can be independently rebuilt.

### 2.2 The eight-star account

Harlan Emil Gruber's 2022 book *Portal to the New Earth*, Chapter 2, describes the star tetrahedron as eight tetrahedra around a central octahedron. It then describes a cube twice as large, divided into eight smaller cubes, each replaced by a star-tetrahedron unit; the eight units touch at the centre and along edges. The book reports a 64-tetrahedron grid, a nested cuboctahedron, and 144 triangular faces.

Source: https://www.academia.edu/114908509/Portal_to_the_New_Earth_Sound_Sacred_Geometry_and_Grid_Energies_for_Personal_and_Planetary_Transfromation (printed pages 60–62).

This account is not yet a coordinate-level construction either. In particular, the exact placement/orientation of the eight star units and the meaning of “144 triangular faces” (exposed faces versus all cell-face incidences) must be made explicit. Its local incidence is also not the same as the Q6 chain in PR #872: the source unit has tetrahedra surrounding a central octahedron, whereas the Q6 chain cones the octahedron's facets to one centre point.

### 2.3 The 14-cavity account

Bruno R. Galeffi's preprint *On the 14-Octahedron Backbone of the Bimetric 64-Tetrahedron Grid Universe* reports:
- 64 adjacent tetrahedral cells, each with edge $a/2$;
- 63 nodes and 240 segments;
- 14 octahedral cavities of edge $a/2$: eight nested in eight stellated-octahedron units and six in the central octahedron;
- 24 square-pyramidal cavities of edge $a/2$;
- 112 tetrahedral faces corresponding to the 14 octahedral cavity boundaries, leaving 144 bare triangular faces.

The preprint explicitly notes that the structure is “without formal mathematical corroboration”; we therefore treat its data as reported constraints to audit, not as independently established geometry.

Source: https://rxiv.org/pdf/2412.0104v1.pdf (Sections 1 and 4–7, especially Figures 5–11 and Tables 1–3).

## 3. Exact arithmetic consequences

Use the coefficient field $\mathbb{Q}\sqrt{2}\,a^3$. For regular cells with edge $a/2$:
$$
V_{T_{a/2}}=\frac{\sqrt{2}}{96}a^3,\qquad
V_{O_{a/2}}=\frac{\sqrt{2}}{24}a^3,\qquad
V_{P_{a/2}}=\frac{\sqrt{2}}{48}a^3,
$$
where $T$, $O$, and $P$ denote a regular tetrahedron, regular octahedron, and the reported square pyramid, respectively.

The cuboctahedron of edge $a$ has volume $5\sqrt{2}a^3/3$. The reported decomposition is exactly:
$$
\frac{5\sqrt{2}}{3}a^3
=56V_{T_{a/2}}+24V_{P_{a/2}}+14V_{O_{a/2}}.
$$
In coefficients of $\sqrt{2}a^3$, this is
$$
\frac{5}{3}=\frac{7}{12}+\frac{1}{2}+\frac{7}{12}.
$$

The reported 64-TG volume has two matching decompositions:
$$
V_{64TG}=64V_{T_{a/2}}+14V_{O_{a/2}}
=\frac{5\sqrt{2}}{4}a^3,
$$
and, in the alternative nested-solid account,
$$
V_{64TG}=V_{8\,\mathrm{stellated\ octahedra}}+6V_{O_{a/2}}
=\sqrt{2}a^3+\frac{\sqrt{2}}{4}a^3.
$$
The corresponding tetrahedral packing fractions are $8/15$ in the reported 64-TG volume and $7/20$ within the cuboctahedron. These fractions are below 1: the source object is a tetrahedral framework with substantial octahedral/pyramidal voids, not a tetrahedralization of a filled 3-ball.

The face-incidence arithmetic is also exact:
$$
64\cdot4=256,\qquad 14\cdot8=112,\qquad 256-112=144.
$$
Thus 144 is consistent as the number of tetrahedron faces not assigned to the 14 octahedral cavity boundaries, under the source's incidence convention.

The script scripts/audit_haramein_64tg_source_constraints.py performs all these calculations using exact rational arithmetic; no decimal tolerances are used.

## 4. Comparison with our current Q6 construction

Our connected Q6 chain has:
- 64 tetrahedra;
- 35 geometric vertices and 123 edges;
- 153 unique triangular faces, of which 50 are boundary triangles;
- tetrahedra with three squared edge lengths 1 and three squared edge lengths 2 (after the current normalization), not regular tetrahedra with all six edges equal.

The reported 64-TG instead specifies 63 nodes, 240 segments, 144 bare triangular faces, and tetrahedra of common edge $a/2$. The equal cell count 64 is therefore not enough to identify the constructions. The Q6 chain is a separate exact geometric model, not a reconstruction of the published 64-TG.

## 5. Required next reconstruction data

A genuine source-matching reconstruction must provide, in one coordinate system:
1. the 63 distinct vertex coordinates and 240 segment list;
2. the 64 tetrahedra, each with four vertex IDs and a proof that all six edge lengths equal $a/2$;
3. the 40+24 partition, with the two IVMs and the 24 vertex-associated additions identified;
4. the eight star units and their placements/orientations in the doubled cube;
5. the 14 octahedral cavities and 24 square-pyramidal cavities, including their incidences;
6. the 112 cavity-boundary triangular faces and 144 remaining tetrahedral faces;
7. a check that the resulting union has the reported volume and the claimed nested cuboctahedra.

Until those data are reconstructed, the 40+24, 8-star, and 14-cavity descriptions remain related source claims, not a single proven coordinate construction.

## 6. Epistemic classification

- **Exact arithmetic:** all volume identities, face-count arithmetic, and the conditional graph cycle-rank calculation above.
- **Reported source data:** 63 nodes, 240 segments, 64 tetrahedra, 14 octahedral cavities, 24 square-pyramidal cavities, 144 bare faces, and the 40+24 narrative.
- **Not established:** the exact coordinates/incidence realizing all reported data simultaneously; equivalence between the 40+24 and eight-star accounts; equivalence with the current Q6 chain.
