# HEUREKA rigid-body incidence reconstructed from Stachel

**Date:** 3 December 2026  
**Status:** geometry-derived reference assembly reconstructed; Case 3 lift remains untested.  
**Source:** H. Stachel, *The HEUREKA-Polyhedron*, pp. 448-450, especially the definition of the special joints on p. 450.

## 1. What the source actually specifies

Stachel's construction gives more than a generic count of links and joints:

1. There are eight equilateral triangular panels, one associated with each face of a regular octahedron.
2. There are twelve DAP sectors, one associated with each edge of the octahedron (equivalently, each pair of adjacent triangular panels).
3. Each DAP sector connects the two perpendicular lines to the adjacent panel planes through their common vertex.
4. The sector's two revolute axes therefore intersect at that common vertex.
5. The angle between the two unoriented axes is
   \[
   \alpha=\pi-\varphi,\qquad \cos\varphi=-\frac13,\qquad
   \cos\alpha=\frac13.
   \]
6. Each triangular panel has three revolute axes parallel to its face normal, passing through its three vertices. Since the panel is equilateral, these three parallel axes are equidistant.

This gives exactly 8 ternary panel bodies, 12 binary DAP bodies, and 24 revolute joints (two per DAP sector).

## 2. Reconstructed incidence graph

Let the octahedron vertices be
\[
\{\pm e_x/\sqrt2,\ \pm e_y/\sqrt2,\ \pm e_z/\sqrt2\},
\]
so every octahedron edge has length one.

The eight triangular panels are indexed by sign triples
\[
(s_x,s_y,s_z)\in\{-1,+1\}^3.
\]
Their outward normals are
\[
n_{s_xs_ys_z}=\frac{1}{\sqrt3}(s_x,s_y,s_z).
\]
Two panels are adjacent exactly when their sign triples differ in one coordinate. Thus the panel-adjacency graph is the cube graph \(Q_3\), with 8 panel vertices and 12 adjacency edges.

The spherical-knot labels used in the Case 3 graph audit are attached to the panels by:

| Spherical knot | Sign triple | Panel |
|---|---|---|
| K123 | (-,-,-) | P01 |
| K124 | (+,-,-) | P05 |
| K236 | (-,+,-) | P03 |
| K246 | (+,+,-) | P07 |
| K135 | (-,-,+) | P02 |
| K145 | (+,-,+) | P06 |
| K356 | (-,+,+) | P04 |
| K456 | (+,+,+) | P08 |

(The panel IDs are deterministic enumeration IDs; the sign triple and knot label are the geometric identifiers.)

For each of the 12 octahedron edges, the two incident octahedron faces determine one DAP sector. That sector is joined to each of the two incident panels by one revolute joint. Hence the body-joint incidence is generated directly from the octahedron, not guessed from a free 20-body graph.

## 3. Exact rigid geometry of the reference assembly

The script \`scripts/build_vesica_heureka_rigid_reference.py\` constructs a reference configuration as follows.

### Triangular panels

For a parameter \(0<t<1\), Stachel's inscribed-triangle construction places one panel vertex on each edge of an octahedron face. Adjacent faces use complementary directed edge ratios, so the two panel triangles select the same physical point on their common edge.

The unscaled panel side is
\[
\ell(t)=\sqrt{3t^2-3t+1}.
\]
All coordinates are then scaled by \(1/\ell(t)\), making every panel an exact unit equilateral triangle.

### DAP sectors

For an octahedron edge shared by panels \(P_i,P_j\), let \(p\) be their common panel vertex. The corresponding DAP has both revolute pivots at \(p\), and its local axes are chosen to map to the two outward panel normals \(n_i,n_j\). Since adjacent octahedron face normals satisfy
\[
n_i\cdot n_j=\frac13,
\]
the DAP axis angle is exactly \(\alpha=\arccos(1/3)\), as required.

The panel-side local pivot is the corresponding panel vertex expressed in the panel frame; the DAP-side local pivot is the origin. Both joint axes are stored in their respective body frames.

## 4. Executable validation

Run:

\`\`\`bash
python scripts/build_vesica_heureka_rigid_reference.py --t 0.5
python -m unittest tests.test_vesica_heureka_rigid_reference -v
\`\`\`

The tests check:
- 20 bodies = 8 panels + 12 DAP sectors;
- 24 revolute joints;
- unit side lengths for all panels;
- coincidence of both pivot descriptions at every joint;
- alignment of panel and DAP axes at every joint;
- intersecting DAP axes with dot product \(1/3\);
- preservation of panel rigidity at several non-midpoint values of \(t\).

## 5. Crucial limitation: this is an M_O reference, not a Case 3 solution

The construction above reconstructs the *labelled body/joint incidence and local reference frames* from Stachel's octahedral construction. It supplies the missing mechanical data that the earlier graph-only analysis did not contain.

It does **not** solve the Case 3 lift. The reference pose has the eight distinct octahedral panel normals. Case 3 instead requires the two normal coincidences
\[
K_{145}=K_{123},\qquad K_{236}=K_{456}.
\]
Those are additional nonlinear conditions on a mechanism configuration. They are not satisfied by this generic octahedral reference.

The next computation is now well-defined: use the 20 body poses and 24 joint records generated by the script, gauge-fix one panel, impose the two Case 3 normal-coincidence conditions, and solve the complete joint-closure equations. Then compute the full mechanical Jacobian and test second-order compatibility. Until that is done, no Case 3 rigid-body mobility is claimed.
