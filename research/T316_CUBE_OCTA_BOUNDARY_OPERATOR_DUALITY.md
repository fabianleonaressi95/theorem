# T316 — Cube/octahedron boundary-operator duality

## Scope

This audit makes the local face-poset duality from the stella-octangula work explicit at the level of **unsigned incidence matrices** for the boundary of a 3-cube and the boundary of its dual octahedron. It does not repeat the homology or \(\partial^2=0\) audits.

## Cell correspondence

For the cube boundary, the cell counts by dimension are \((8,12,6)\). For the octahedron boundary they are \((6,12,8)\). The duality reverses dimensions:

- cube vertex \(v\) ↔ octahedron triangular face indexed by \(v\);
- cube edge ↔ octahedron edge;
- cube square face \(x_i=\varepsilon\) ↔ octahedron vertex \(\varepsilon e_i\).

An octahedron edge joins two signed coordinate vertices on distinct axes. Its dual cube edge is the intersection of the corresponding two cube faces. The octahedron triangle indexed by a cube vertex \(v=(v_1,v_2,v_3)\) has vertices \(v_1e_1,v_2e_2,v_3e_3\).

## Incidence-operator identities

Let \(B_0\) be the cube vertex–edge incidence matrix (8×12) and \(B_1\) its edge–face incidence matrix (12×6). Let \(O_1\) be the octahedron face–edge incidence matrix (8×12) and \(O_0\) its edge–vertex incidence matrix (12×6), with rows/columns indexed by the dual cells above. The exact audit checks:

\[
O_1=B_0,\qquad O_0=B_1,
\]

after canonical dual reindexing. In the usual boundary-operator convention (columns are source cells, rows are target cells), the corresponding boundary matrices are the transposes of these incidence arrays. Thus the same incidence data are read as boundary on one side and coboundary on the dual side.

The script enumerates all cells and checks every entry, not just the matrix dimensions or total counts. It also checks the expected incidence degrees and totals.

## Classification and limits

**EXACT_CERTIFICATE:** the unsigned incidence duality for the local cube boundary and octahedron boundary.

**Not claimed:** a signed chain isomorphism, a choice of compatible orientations, a global Q6 chain equivalence, or a physical identification. A signed statement requires explicit orientation conventions and incidence signs. The Q6 interpretation is factorwise and local: it concerns each selected 3-cube factor, not a geometric embedding of all 64 Q6 states into the octahedron.

## Reproduction

```bash
python scripts/audits/t316_cube_octa_boundary_operator_duality.py
python -m unittest tests.test_t316_cube_octa_boundary_operator_duality -v
```

Python standard library only; no Lean and no third-party dependencies.
