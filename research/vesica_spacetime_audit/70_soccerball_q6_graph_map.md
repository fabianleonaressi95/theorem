# Exploratory graph map: truncated icosahedron to Q6

## Purpose

After verifying the 12-degree intrinsic defect of the truncated icosahedron,
the next task is to make the combinatorial comparison with Q6 explicit without
pretending that the two geometries are already identified.

## Construction

The source is the 1-skeleton of the truncated icosahedron (60 vertices,
90 edges, 32 polygonal faces). The target is the Q6 hypercube graph (64
vertices, 192 edges).

For this first reproducible baseline, source vertex index i is assigned to
Q6 state i for i=0,...,59. Each source edge is routed between its endpoint
states by a deterministic shortest path: flip differing binary coordinates
in ascending axis order. Each polygon boundary is then replaced by the
concatenation of its routed edge paths.

The report records path lengths, Q6-edge congestion, and whether every
polygon boundary becomes a closed walk.

## What this map proves

It gives an explicit injective map on vertices and a graph-level path map
on edges. It verifies that all 32 source face boundaries become closed walks
in the Q6 graph.

## What it does not prove

This is not a cellular embedding or an immersion. Different source edges can
reuse Q6 edges; polygon boundaries are closed walks but are not supplied with
disjoint Q6 2-cell fillings. The vertex labeling is deliberately a baseline,
not a canonical geometric correspondence. In particular, it does not define
a pullback of the soccer-ball SO(2) connection to the Q6 SO(3) bundle.

Therefore the 12-degree Regge defect is still not identified with a Q6
plaquette holonomy or with the strict-interior Weitzenboeck residual. The
curvature comparison remains OPEN.

## Reproduction

Run: python -m pytest -q tests/test_soccerball_q6_graph_map.py

## Epistemic status

- Vertex injection and shortest-path routing: EXACT_CERTIFICATE for the
  declared deterministic combinatorial rule.
- Routing statistics and closed boundary walks: NUMERIC/finite combinatorial
  audit.
- Cellular embedding, bundle map, connection pullback, curvature comparison:
  OPEN.
