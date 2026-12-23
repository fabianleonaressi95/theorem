# T312 — Finite rigid-body reconstruction of Stachel tetrahedral branch M_T

## Source construction

H. Stachel, “The HEUREKA-Polyhedron,” pp. 456–457, Fig. 7–8, defines M_T by a symmetric pair of regular triangles inscribed in each face of a regular tetrahedron. The opposite panel planes coincide in four tetrahedral planes; their oriented normals alternate as described on p. 456. The endpoint ratios are r=0 (twofold-covered tetrahedron) and r=1:1 (octahedral endpoint with a twofold covering of half the faces); r=1:2 gives the truncated tetrahedron.

## Coordinate realization

Use the regular tetrahedron with vertices proportional to (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1). For each oriented face cycle (A,B,C), define the two panel triples

    P_plus = ((1-r)A+rB, (1-r)B+rC, (1-r)C+rA)
    P_minus = (rA+(1-r)B, rB+(1-r)C, rC+(1-r)A).

The common scale is chosen so that the panel side length is one: the tetrahedron edge length is 1/sqrt(3*r^2-3*r+1). Adjacent tetrahedral faces induce opposite orientations on their shared edge. Consequently, the two fractions r and 1-r identify exactly two shared hinge points on each of the six tetrahedron edges: 12 DAP sectors in total.

The panel normal is outward for the plus panel and reversed for the minus panel. Thus the two oriented DAP axes have dot product 1/3, matching the Stachel special-joint convention. Each DAP is located at a shared edge point and its two axes pass through that point.

## Audit

` t312_stachel_mt_finite_pose.py ` samples the complete open parameter interval and checks eight unit triangular panels, twelve shared DAP points, and 24 revolute incidences. It checks the fixed panel-normal data and the DAP axis angle in floating-point arithmetic.

## Epistemic boundary

- **NUMERICALLY CHECKED:** finite coordinate construction, counts, unit panel side, shared-edge incidence, and fixed DAP axis angle over the sampled parameter interval.
- **OPEN:** matching the M_T body poses to the M_O endpoint at the exact trace-coordinate intersection; tangent compatibility at the splice; a closed path of all 20 labelled bodies; global SU(2) holonomy.
- **OPEN:** CAD tolerances, actuation, loads, collision clearance, and physical realization.

The construction follows Stachel’s stated geometric definition; the numerical audit is not a symbolic proof of the branch splice.
