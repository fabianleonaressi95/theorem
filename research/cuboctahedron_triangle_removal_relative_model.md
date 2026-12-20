# Relative chain model of the cuboctahedral face-removal event

Williams's secondary-source description says the triangular faces are removed at the cuboctahedral phase (panel g), and square faces are positioned at panel h. The standard cuboctahedron has 8 triangles and 6 squares. The incidence model shows a stronger exact fact: **each of the 24 edges is incident with exactly one triangle and one square**.

Let X_g be the standard cuboctahedral boundary complex and let T consist of its full 1-skeleton together with the eight triangular 2-cells. Then T is a subcomplex and the relative cellular chain groups are

\[
C_2(X_g,T;\mathbb Z)\cong\mathbb Z^6,\quad C_1(X_g,T;\mathbb Z)=0,\quad C_0(X_g,T;\mathbb Z)=0.
\]

Consequently the relative boundary d2 is the zero 0-by-6 matrix and H2(X_g,T;Z) is isomorphic to Z^6. This is not a mysterious cancellation: every edge in the boundary of each retained square belongs to T, so it vanishes in the relative quotient.

This gives a precise algebraic representation of the triangle-removal stage. It does **not** give the panel-h kinematics. In particular, the six square generators are not yet identified with the six cube faces in panel l. A face-to-face map requires actual geometric correspondences and oriented vertex orders from the figure or Stuart's primary source.

## Files
- data/cuboctahedron_triangle_removal_relative_model.json
- scripts/audit_cuboctahedron_triangle_removal_relative_model.py
- tests/test_cuboctahedron_triangle_removal_relative_model.py

## Status
- **EXACT_COMBINATORIAL:** all 24 edge incidences, 8 triangular cells, 6 square cells, and relative chain groups.
- **SOURCE_SUPPORTED:** order of triangle removal then square positioning in Williams's description.
- **OPEN:** rigid motion of each panel, g-to-h transition, and h-to-l face correspondence.
