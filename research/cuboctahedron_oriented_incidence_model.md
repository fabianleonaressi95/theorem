# Canonical cuboctahedron face identities and oriented boundaries

## Result

A reproducible combinatorial model now labels all 12 vertices, 24 edges, eight triangular faces and six square faces of the standard cuboctahedron. Every face has an explicit cyclic vertex boundary and a signed edge-boundary expression in one global edge basis.

The model is an exact coordinate realization: vertices are the permutations of \\( (\\pm1,\\pm1,0) \\), and edges join pairs at distance \\(\\sqrt2\\). Face orientations are induced by outward normals. The resulting cellular boundary satisfies \\(\\partial_1\\partial_2=0\\); every edge is incident with exactly two faces; \\(V-E+F=2\\).

## Crucial scope limitation

These labels provide the missing *standard cuboctahedron incidence data*, not the historical identities of the moving panels in Williams's Figure 6-18. The source does not identify which of the eight triangular faces is removed by name, nor the cyclic vertex order of each square as it is repositioned. Thus this is a canonical reference labelling against which a digitised panel can be compared, not a reconstruction of the actual Stuart linkage.

In particular, no map from the six square faces to the six cube faces is asserted. Equality of the count six is not a face correspondence. The panel g-to-h transition remains **OPEN** until the figure geometry or Stuart's original diagrams determine the rigid motions and identifications.

## Files

- `data/cuboctahedron_oriented_incidence.json`: labelled vertices, edges, faces, and signed boundaries.
- `scripts/audit_cuboctahedron_oriented_incidence.py`: invariant and boundary audit.
- `tests/test_cuboctahedron_oriented_incidence.py`: regression test.

## Epistemic status

- **EXACT_COMBINATORIAL_MODEL:** standard cuboctahedron face and edge incidence with oriented boundaries.
- **SOURCE_SUPPORTED:** Williams's reported removal/repositioning event order.
- **OPEN:** identification of the canonical labels with the actual moving faces in panels g/h; all transition maps to panel l.

## Audit execution status

The generated incidence data was checked during construction: 12 vertices, 24 distinct edges, 14 faces (8 triangles and 6 squares), 48 face-edge incidences, every edge in exactly two faces, Euler characteristic 2, and zero boundary at every vertex for each oriented face boundary. The repository Python audit and regression test have been added but have **not** been executed in this session; no GitHub Actions run was returned for the latest test commit. Do not mark the test suite as passed until it is actually run.
