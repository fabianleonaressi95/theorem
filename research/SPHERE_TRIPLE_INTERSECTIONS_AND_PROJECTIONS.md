# Exact triple-sphere intersections and coordinate projections

## Scope
This extension adds two exact rational-algebraic operations to the sphere-family demonstrator:
1. Solve the common intersection of three rational spheres in R^3.
2. Project each pairwise intersection circle onto xy, xz, and yz exactly as an ellipse or a degenerate segment.

No floating-point square roots are used in the triple-point coordinates or projected conic coefficients.

## Three-sphere intersection
Subtracting the first sphere equation from the second and third produces two radical planes
n_1 dot x = k_1 and n_2 dot x = k_2, with rational coefficients. If n_1 and n_2 are independent, their intersection is a rational affine line x=p+t v, where v=n_1 cross n_2. Substitution into the first sphere gives

A t^2 + B t + C = 0,

with rational A,B,C and discriminant Delta=B^2-4AC. The real classification is exact:
- Delta>0: two common points;
- Delta=0: one tangent common point;
- Delta<0: no common real point.

Each coordinate is returned as a quadratic surd a+b sqrt(Delta), with rational a,b,Delta. If the two radical-plane normals are dependent, the implementation does not stop at a generic degeneracy label. It resolves the affine alternatives exactly:

| Radical-plane configuration | Exact classification of the common locus |
|---|---|
| Parallel, distinct planes | `empty` |
| Coincident planes, cutting the first sphere | `circle` |
| Coincident planes, tangent to the first sphere | `tangent_point` |
| Coincident planes, missing the first sphere | `empty` |
| One radical equation is `0=0` | Intersect the other plane with the first sphere: circle, tangent point, or empty |
| A concentric radical equation is `0=k`, with (k\\ne0) | `empty` |
| All three sphere equations coincide | `sphere` (or `point` when the common radius is zero) |

The result carries a separate `degeneracy` field, an explanatory `reason`, and, for plane/sphere intersections, the exact `CircleSection` component. Thus the geometric dimension is not conflated with the algebraic cause of degeneracy.

## Exact demonstration
Three unit spheres centered at (0,0,0), (1,0,0), and (0,1,0) have common points

(1/2, 1/2, +sqrt(2)/2), (1/2, 1/2, -sqrt(2)/2).

The discriminant in the line parameter is exactly 2.

A tangent example uses the unit sphere centered at the origin, the sphere centered at (0,3/4,0) with radius 5/4, and the sphere centered at (0,0,3/4) with radius 1/4. Their unique common point is exactly (0,0,1).

## Coordinate projection of an intersection circle
A circle with center C, plane normal n=(n_x,n_y,n_z), and squared radius rho^2 is the intersection of its plane and the sphere |x-C|^2=rho^2.

For projection onto a coordinate plane, if the dropped component of n is nonzero, eliminate the dropped coordinate. For example, projection onto xy (dropping z) gives

A U^2 + 2 B U V + C_0 V^2 = rho^2,

where U=x-C_x, V=y-C_y,
A=1+(n_x/n_z)^2, B=n_x n_y/n_z^2, C_0=1+(n_y/n_z)^2.

All coefficients are rational. This is a nondegenerate ellipse. If the dropped normal component is zero, the orthogonal projection collapses the circle to a closed line segment; the code returns its exact supporting line and squared half-length.

## API
- `triple_sphere_intersection(s1,s2,s3)`: exact real common-point classification and quadratic-surd coordinates.
- `analyze_triples(spheres)`: applies the triple solver to every unordered triple.
- `project_circle(section, "xy"|"xz"|"yz")`: exact ellipse or segment data.
- `analyze_pair_projections(spheres)`: computes all three coordinate projections for every pairwise intersection circle.

## Status
- **EXACT:** rational radical planes, triple-intersection discriminant, quadratic-surd point representation, pairwise circle data, projected ellipse/segment coefficients.
- **EXACT:** dependent radical-plane alternatives, including parallel-distinct, coincident, one-trivial-equation, inconsistent zero-normal, and all-three-coincident cases.
- **OPEN:** common intersection of four or more spheres as one simultaneous system; certified sign/octant predicates on quadratic surds; CAD and real-root isolation; interactive rendering; arbitrary oblique projectors beyond coordinate planes.
- **NUMERIC:** the earlier sampled circle octant audit remains numerical and is not upgraded by this extension.

## Reproducibility
Run `python -m pytest -q tests/test_sphere_triple_projection.py`.
