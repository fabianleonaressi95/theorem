# Soccer-ball surface as a simplicial subcomplex of a refinement of K1

## Geometric setting

The previously constructed similarity embeds the truncated icosahedron into
the diagonal three-cube
[
D=\{(x,y,z,x,y,z):(x,y,z)\in[0,1]^3\}\subset[0,1]^6.
]
The Freudenthal triangulation of the six-cube restricts to the standard
six-tetrahedron Freudenthal triangulation of (D\). For each permutation
((i,j,k)) of ((1,2,3)), the tetrahedron is
[
0\le x_k\le x_j\le x_i\le1.
]
These six tetrahedra form a face-to-face triangulation of (D), and each is
a face of a 6-simplex in the Freudenthal triangulation of the 6-cube
(the six coordinate axes are added in the corresponding paired order).

## Common refinement

1. Triangulate each pentagonal and hexagonal source face by a fan. This gives
   (12(5-2)+20(6-2)=116) source triangles.
2. Intersect each source triangle with each of the six diagonal Freudenthal
   tetrahedra. Each intersection is a convex polygon, possibly empty.
3. Include all polygon edges, vertices, and their intersections across
   adjacent source triangles and adjacent tetrahedra. The resulting finite
   polyhedral overlay is face-to-face after taking the full common
   intersection arrangement.
4. Barycentrically subdivide this full overlay. The result is a simplicial
   complex in which the soccer-ball surface is a subcomplex and which
   refines the Freudenthal triangulation of (K_1).

This is the desired cellular/simplicial immersion route: the original
surface is not forced to map edge-for-edge to the 1-skeleton of Q6. Its
refined triangles lie in simplices of a refinement of the ambient K1
triangulation.

## Computational audit

The implementation clips every source fan triangle in barycentric
coordinates against all six tetrahedra. It records every positive-area
intersection polygon and verifies that the six clipped pieces cover each
source triangle (parameter area (1/2)) with a maximum numerical partition
error below the test tolerance.

The JSON report includes the intersection polygons, their source triangle
and face indices, and the tetrahedron axis order. The test checks all 116
source triangles and the full coverage condition.

## Exact versus numeric

- The finite common-refinement existence and the barycentric-subdivision
  argument are exact PL facts.
- The six-tetrahedron description and the 116-triangle source fan are exact.
- The computed polygon coordinates and area-coverage residual are NUMERIC
  floating-point checks.
- The result is a subcomplex of a simplicial refinement of the Freudenthal
  triangulation of (K_1), **not** a subcomplex of the original cubical
  2-skeleton and not an embedding into the 64-vertex Q6 graph.
- A compatible bundle map and pullback of the intrinsic Regge SO(2)
  connection to the Q6 SO(3) connection remain OPEN.
