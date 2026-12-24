# T312 — Finite coordinate reconstruction of Stachel's tetrahedral branch M_T

## Source construction

H. Stachel, “The HEUREKA-Polyhedron,” pp. 456–457, Fig. 7–8, defines M_T by a symmetric pair of regular triangles inscribed in each face of a regular tetrahedron. The opposite panel planes coincide in four tetrahedral planes; their oriented normals alternate as described on p. 456. The endpoint ratios are r=0 (twofold-covered tetrahedron) and r=1:1 (octahedral endpoint with a twofold covering of half the faces); r=1:2 gives the truncated tetrahedron.

## Coordinate realization and signed trace map

Use the regular tetrahedron with vertices proportional to (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1). For each oriented face cycle (A,B,C), define the two panel triples

    P_plus = ((1-r)A+rB, (1-r)B+rC, (1-r)C+rA)
    P_minus = (rA+(1-r)B, rB+(1-r)C, rC+(1-r)A).

The common scale is chosen so that the panel side length is one: the tetrahedron edge length is L=1/sqrt(q(r)), where q(r)=3*r^2-3*r+1. Here r is the normalized directed edge-fraction parameter; the physical branch is 0<=r<=1/2. At r=0 one has the twofold-covered tetrahedron; r=1/2 gives the octahedron with four faces doubly covered; r=1/3 gives the truncated tetrahedron because the two hinge points divide every tetrahedron edge into three equal parts. The interval 1/2<=r<=1 merely reverses the complementary triangle labels. Adjacent tetrahedral faces induce opposite orientations on their shared edge. Consequently, the two fractions r and 1-r identify exactly two shared hinge points on each of the six tetrahedron edges: 12 DAP sectors in total.

The panel normal is outward for the plus panel and reversed for the minus panel. Thus the two oriented DAP axes have dot product 1/3, matching the Stachel special-joint convention. Each DAP is located at a shared edge point and its two axes pass through that point.

## Signed trace-coordinate identification

On a representative trace side, the two complementary edge fractions give a1=rL and b1=(1-r)L. The opposite oriented trace plane has a2=-b1 and b2=-a1, exactly Stachel's M_T equations. Consequently d=a1-b1=a2-b2=(2r-1)L, and both unit-side forms are L^2(3*r^2-3*r+1)=1. The script verifies these polynomial identities exactly, in addition to the finite body/joint geometry numerically.

## Epistemic boundary

- **EXACT_TRACE_PARAMETERIZATION:** the coordinate edge fractions map to Stachel's signed a_i,b_i,d and satisfy the M_T branch equations and unit-side constraints identically.
- **NUMERICALLY CHECKED:** eight unit triangular panels, twelve shared DAP points, and 24 revolute incidences over 100 parameter samples.
- **EXACT_OBSTRUCTION:** the physical M_T interval 0<=r<=1/2 has a1,b1>=0, whereas the algebraic M_O/M_T intersection requires a1=-b1!=0. The algebraic intersection is outside the physical M_T branch; there is no direct physical splice along these two branch families.
- **OPEN:** CAD tolerances, actuation, loads, collision clearance, and physical realization.

This identifies the tetrahedral coordinate construction with Stachel's M_T signed trace equations, but it does **not** identify M_T with M_O at a physical configuration. The previous algebraic common point is a point of the signed algebraic continuation only; the physical segment-fraction domain 0<=r<=1/2 excludes it. The two constrained motions must therefore be treated as separate branches unless a different physical continuation or a different identification of the trace signs is established.


## Exact comparison of the octahedral endpoint with M_O

At r=1/2, q(r)=1/4 and the tetrahedron edge scale is L=2. The four tetrahedron face planes carrying the M_T panels have outward normals
\[
n_s=(s_x,s_y,s_z)/\sqrt3,\qquad s_xs_ys_z=-1,
\]
and each plane carries two coincident triangular panels with opposite material normals. Their common plane equation is
\[
n_s\cdot x=1/\sqrt6.
\]

At the M_O octahedral endpoint t→0+ (equivalently t→1−), the eight triangular panels are indexed by all sign triples s in {±1}^3 and occupy the eight planes with the same equation n_s·x=1/√6. There is one M_O panel on each plane. The midpoint t=1/2 of M_O is instead the cuboctahedral configuration, and is not the endpoint used in this comparison.

Therefore the M_T endpoint support is exactly four of the eight M_O face planes, with multiplicity two on each selected plane; the other four M_O planes are absent. This is an exact plane-incidence/multiplicity obstruction to identifying the two endpoints as the same 8-panel pose, even before comparing DAP origins or the full 24 joint incidences.

The octahedral *polyhedron* is common as an underlying geometric object, but the panel covering is not: M_O distributes eight panels over eight face planes, whereas M_T double-covers four face planes. Thus equality of the endpoint polyhedral name does not imply equality of the articulated 20-body configuration.

- **EXACT_PLANE_INCIDENCE:** 8 M_O support planes with multiplicity 1 versus 4 M_T support planes with multiplicity 2.
- **EXACT_OBSTRUCTION:** no bijection of the eight panel bodies can identify these endpoint plane supports while preserving coincidence and incidence.
- **OPEN:** whether another continuation, involving a different singular assembly or additional reconfiguration, connects the two mechanisms while respecting all DAP and revolute constraints.


## DAP comparison at the same octahedral endpoint

The DAP origins have the same six-point support: the six octahedron vertices (equivalently, the six tetrahedron-edge midpoints). Each vertex carries two DAP sectors in either branch. Their axis-pair incidence, however, is different.

- In M_O, the two DAPs at a fixed octahedron vertex use **two distinct pairs** of adjacent octahedral face-normal lines. The pairs are obtained by fixing one of the other coordinate signs and varying the remaining sign.
- In M_T, the two DAPs at the midpoint of a tetrahedron edge use the **same pair** of tetrahedron-face normal lines twice. The two coincident sectors arise from the complementary hinge fractions r and 1-r at r=1/2; reversing the material normal on both incident panels does not change the underlying unoriented axis lines.

For a concrete representative, at the octahedron vertex on the positive x-axis the M_O DAP line pairs are
\[
\{(+++,++-)\},\qquad \{(+-+,+--)\},
\]
where sign triples denote unit face-normal directions. The M_T edge through that vertex has adjacent tetrahedron-face normals with sign triples
\[
(+-+),\qquad (++-),
\]
and its two coincident DAP copies repeat this same pair. Thus the M_T pair cross-connects one line from each of the two M_O pairs; it is not either M_O DAP pair. The same distinct-versus-repeated pattern holds at all six vertices by cyclic symmetry.

Consequently, although the DAP origin support and multiplicity (two sectors per octahedron vertex) agree, the local DAP axis-pair multiset does not. This supplies a second exact obstruction, independent of the panel-plane multiplicity obstruction, to identifying the two endpoint 20-body configurations by a rigid motion and body permutation.

- **EXACT_DAP_INCIDENCE:** two distinct DAP axis pairs per M_O vertex versus one repeated pair (multiplicity two) per M_T vertex.
- **EXACT_OBSTRUCTION:** no endpoint bijection can preserve the DAP axis-pair multiset.
