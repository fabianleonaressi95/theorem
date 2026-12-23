# T312 — Candidate tetrahedral coordinate model for the Stachel M_T branch

## Source construction and modelling boundary

H. Stachel, “The HEUREKA-Polyhedron,” pp. 456–457, Fig. 7–8, defines M_T by a symmetric pair of regular triangles inscribed in each face of a regular tetrahedron. The opposite panel planes coincide in four tetrahedral planes; their oriented normals alternate as described on p. 456. The endpoint ratios are r=0 (twofold-covered tetrahedron) and r=1:1 (octahedral endpoint with a twofold covering of half the faces); r=1:2 gives the truncated tetrahedron.

## Candidate coordinate realization

Use the regular tetrahedron with vertices proportional to (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1). For each oriented face cycle (A,B,C), define the two panel triples

    P_plus = ((1-r)A+rB, (1-r)B+rC, (1-r)C+rA)
    P_minus = (rA+(1-r)B, rB+(1-r)C, rC+(1-r)A).

The common scale is chosen so that the panel side length is one: the tetrahedron edge length is 1/sqrt(3*r^2-3*r+1). Adjacent tetrahedral faces induce opposite orientations on their shared edge. Consequently, the two fractions r and 1-r identify exactly two shared hinge points on each of the six tetrahedron edges: 12 DAP sectors in total.

The panel normal is outward for the plus panel and reversed for the minus panel. Thus the two oriented DAP axes have dot product 1/3, matching the Stachel special-joint convention. Each DAP is located at a shared edge point and its two axes pass through that point.

## Audit of the candidate model

` t312_stachel_mt_finite_pose.py ` samples the complete open parameter interval and checks eight unit triangular panels, twelve shared DAP points, and 24 revolute incidences. It checks the fixed panel-normal data and the DAP axis angle in floating-point arithmetic.

## Epistemic boundary

- **NUMERICALLY CHECKED:** the candidate coordinate construction, counts, unit panel side, shared-edge incidence, and fixed DAP axis angle over 100 sampled parameter values.
- **OPEN:** identify this candidate with Stachel’s signed trace-coordinate M_T branch; match M_T body poses to M_O at the exact trace-coordinate intersection; tangent compatibility; a closed path of all 20 labelled bodies; global SU(2) holonomy.
- **OPEN:** CAD tolerances, actuation, loads, collision clearance, and physical realization.

The construction is a plausible coordinate realization of the broad “symmetric pair of triangles in each tetrahedron face” description, and its own finite joint geometry is numerically consistent. **It is not yet certified as Stachel’s M_T parameterization.** In particular, the audit has not derived the map from its unsigned edge-fraction parameter r to Stachel’s signed trace variables a_i,b_i,d, nor checked the exact branch relations a2=-b1 and b2=-a1 in those coordinates. The model must not be used as evidence that the M_O and M_T pose curves already meet.
