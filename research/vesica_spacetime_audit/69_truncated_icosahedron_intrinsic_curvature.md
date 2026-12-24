# Pentagon-hexagon soccer-ball defect: intrinsic curvature audit

## Question

Verify whether the 12-degree wedge at each vertex of the pentagon-hexagon
construction is a genuine intrinsic curvature defect, and state precisely
what has and has not been connected to the Q6 Weitzenboeck programme.

## Construction and method

The audit starts from the 12 standard vertices of a regular icosahedron,
recovers its 30 edges from the convex hull, and truncates each edge at one
third from both endpoints. This creates 60 points. A second convex hull is
used to recover the maximal planar facets; coplanar triangulation facets are
grouped, and each polygon boundary is ordered in its plane.

At each vertex the code measures the three polygon corner angles. The expected
local sum is 108 + 120 + 120 = 348 degrees, so the intrinsic angle defect is
360 - 348 = 12 degrees = pi/15.

The vertex defect is the Regge/Gauss-Bonnet curvature concentrated at that
polyhedral vertex. In the two-dimensional tangent-plane description, its
local parallel-transport holonomy is an SO(2) rotation by the defect angle.

## Exact geometric expectations and numerical checks

The truncated icosahedron has 60 vertices, 90 edges, 12 pentagons and 20
hexagons. Every vertex has valence three. The 60 defects sum to
60 * 12 degrees = 720 degrees = 4 pi, which agrees with 2 pi * chi for the
sphere, where chi = V-E+F = 2. The script reconstructs the geometry from
coordinates and checks the angle histograms, local defects, Euler
characteristic, Gauss-Bonnet sum, and SO(2) holonomy product numerically.

## Relation to Q6: what is established

The soccer-ball construction has a well-defined two-dimensional intrinsic
SO(2) Regge curvature concentrated at its 60 vertices. The Q6 audits instead
currently use a six-dimensional cubical complex with a sampled SO(3) bundle
connection and independently proposed rough and curvature operators.

These are not the same geometric object or operator. In particular:

- the 12-degree surface defect is not itself a Q6 plaquette holonomy;
- the total 720-degree defect is a Gauss-Bonnet invariant, not a measured Q6
  residual;
- the K3 strict-interior Q6 residual cannot be identified with the soccer-ball
  defect by numerical resemblance.

A genuine comparison would require an explicit cellular map or immersion from
the pentagon-hexagon surface complex into a specified Q6 refinement, together
with a declared bundle/connection pullback and a comparison of holonomies or
curvature operators. That map is not supplied by this audit.

## Reproduction

Run: python -m pytest -q tests/test_truncated_icosahedron_curvature.py

## Epistemic status

- Polyhedral combinatorics: exact for the regular truncated icosahedron.
- Angle values, local defects, and Gauss-Bonnet numerical checks: NUMERIC
  reconstruction of exact regular-polyhedron values.
- Local SO(2) Regge interpretation: standard intrinsic polyhedral geometry.
- Identification with Q6 curvature or its interior Weitzenboeck residual: OPEN.
