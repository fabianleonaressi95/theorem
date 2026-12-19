# T241 — Rhombicuboctahedron-to-snub-cube vertex maps and metric obstruction

**Status:** finite incidence-map enumeration on coordinate-derived face lattices; exact conditional metric obstruction for the fixed-vertex split; continuous kinematics and chirality classification remain OPEN. The coordinate histograms are floating-point regression checks.

## 1. Question

T156 established that exactly two alternating diagonal assignments among the 4096 possible splits of the twelve lateral rhombicuboctahedron squares produce a vertex-face incidence structure isomorphic to the snub cube. T241 asks the next narrower question:

> Do those incidence isomorphisms induce a Euclidean similarity between the fixed-vertex split surface and the regular unit-edge snub cube?

The audit extracts actual vertex bijections from the incidence-graph isomorphisms and compares the intrinsic edge metrics.

## 2. Vertex-map extraction

For each T156 alternating pattern,
\[
010101010101,\qquad 101010101010,
\]
the audit builds the split face-incidence graph and enumerates its isomorphisms to the snub-cube face-incidence graph.

Each graph isomorphism induces a bijection
\[
\pi:\{0,\ldots,23\}_{RC}\longrightarrow
\{0,\ldots,23\}_{S}.
\]
The enumeration finds 24 incidence isomorphisms for each pattern. One representative map (0-based source vertex index to target vertex index) is recorded by the script for each pattern. The two representative maps are distinct; their orientation/chirality interpretation is not inferred from the index lists alone.

The map is a combinatorial vertex correspondence. It is not, by itself, a rigid transformation or a kinematic trajectory.

## 3. Metric obstruction independent of the chosen map

For a convex polyhedral surface, two vertices are adjacent precisely when they belong to two common faces. This recovers the surface edge set from the vertex-face incidence data without choosing an ordering of the vertices around a square.

In the fixed-vertex split, the 48 original rhombicuboctahedron edges have length 1, while the 12 inserted square diagonals have length \(\sqrt{2}\). Thus the split surface has edge-length multiset
\[
\underbrace{1,\ldots,1}_{48\ \mathrm{edges}},
\qquad
\underbrace{\sqrt{2},\ldots,\sqrt{2}}_{12\ \mathrm{edges}}.
\]

The regular snub cube, normalized to unit edge length, has
\[
\underbrace{1,\ldots,1}_{60\ \mathrm{edges}}.
\]

A Euclidean similarity multiplies every edge length by one common positive scalar. It cannot turn a two-valued edge-length spectrum into a one-valued spectrum. Therefore:

**The fixed-vertex split is not similar to the regular snub cube under any incidence-induced vertex bijection.**

This conclusion is independent of which graph isomorphism is selected. It strengthens T157 by expressing the obstruction as a global edge-spectrum invariant, rather than relying only on one split triangle. The metric argument itself is exact conditional on the stated unit-edge rhombicuboctahedron and regular unit-edge snub-cube endpoints; the coordinate histograms printed by the script are numerical regression checks, not interval-certified algebraic computations.

## 4. What T241 does not prove

T241 does not rule out a construction in which vertices move, panels rotate, edge lengths vary in a controlled way, or additional linkage elements are introduced.

It does not establish:
- a continuous path \(X_v(s)\);
- hinge axes or a body/hinge graph;
- closure equations for a moving-panel mechanism;
- collision freedom or face planarity along a path;
- an orientation-sensitive identification of the two complementary patterns with the two snub-cube enantiomorphs;
- the source's reported \(22.5^\circ\) as a local or global kinematic angle.

The next kinematic problem must therefore be posed as a new linkage model, not as a rigid similarity between the two static endpoint coordinate sets.

## 5. Reproducibility

Run:

\`\`\`bash
python3 scripts/audit_t241_rc_snub_vertex_metric.py
pytest -q tests/test_t241_rc_snub_vertex_metric.py
\`\`\`

The script reuses the coordinate and incidence constructions in T154 and T156. It uses NetworkX, already required by the T156 exhaustive graph-isomorphism audit.

Files:
- \`scripts/audit_t241_rc_snub_vertex_metric.py\`
- \`tests/test_t241_rc_snub_vertex_metric.py\`

**Validation:** GitHub Actions workflow `T241 RC-to-snub vertex metric audit` passed on commit `8118ba5530ff23105f71978dfc80187d99a81216`. The endpoint/incidence/metric regression suite reports 7 passed in 3.57 s, and the standalone audit exits successfully with `T241 RC-to-snub vertex-map/metric audit: PASS`. The explicit-dependency audit and T155 geometric/theorem-register audit also passed on this revision. The theorem master register was regenerated and contains this card as CONDITIONAL.
