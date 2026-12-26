# Pascal compatibility audit: the hexagon lift and the antipodal quotient

**Status: EXACT_OBSTRUCTION for the naive quotient; NUMERIC/EXACT_COORDINATE_CHECK for one natural projection.**
This note separates the spherical six-point Pascal problem from the later Fano quotient.

## 1. The six vertices of a lifted hexagon

Use bit coordinates, with bit 0 represented by \(-1\) and bit 1 by \(+1\). One lifted hexagon is
\[
H_{ABC}: 000-001-101-111-110-010-000.
\]
Its six vertices are distinct points of the cube circumsphere \(x^2+y^2+z^2=3\). They occur in three antipodal pairs:
\[
000\sim111,\qquad001\sim110,\qquad101\sim010.
\]

## 2. Exact obstruction after antipodal quotient

The quotient map \(S^2\to\mathbb{RP}^2\) identifies each antipodal pair. Therefore the six vertices of \(H_{ABC}\) descend to only three distinct projective points.

Pascal's theorem requires six distinct points on a nondegenerate conic. Consequently the six vertices cannot be used as six distinct Pascal points **after** taking the antipodal quotient. This is a structural obstruction, independent of coordinates.

Thus the correct order of operations is:
1. construct and study the six-point configuration on the sphere (before quotient);
2. if a suitable conic and Pascal configuration are established, separately study how its data transform under antipodality;
3. only then pass to the \(K_4\) quotient and its binary cycle space.

## 3. One explicit stereographic test

For a reproducible coordinate check, project stereographically from the omitted cube vertex \(P=(-1,1,1)\) onto the plane tangent to the sphere at \(-P\). Use plane coordinates along
\[
u=(1,1,0),\qquad v=P\times u=(-1,1,-2).
\]
The six image points, in the order listed above, are
\[
(-3,3),\ (-6,-6),\ (0,-6),\ (6,-6),\ (3,3),\ (0,12).
\]
Substituting these into the general conic equation
\[
aX^2+bXY+cY^2+dX+eY+f=0
\]
gives a \(6\times6\) coefficient matrix of rank 6. Hence no nonzero conic passes through all six points in this particular stereographic chart.

This is a coordinate-specific test, not a proof that no other projective projection or alternative six-point selection can produce a conic. It does show that the most immediate choice (the six vertices of the cube-lifted hexagon under this natural stereographic projection) is not already a Pascal hexagon.

## 4. Consequence for the research construction

We must not label the four cube-lifted hexagons as Pascal hexagons without further work. The exact facts currently established are:
- each is a six-edge spherical geodesic cycle;
- each is antipodally invariant as a set;
- each contains three antipodal vertex pairs;
- the antipodal quotient gives a triangle, not a six-point configuration;
- one natural stereographic projection does not put its six vertices on a conic.

The next viable construction must introduce a genuinely distinct six-point set on a conic before quotienting—possibly using intersections of the two Vesica circles with a selected projective plane or a conic section of the sphere. The six cube vertices alone do not provide that conic data.

## 5. Pascal, Pappus, Desargues and Fano must remain logically distinct

Pascal, Pappus and Desargues are incidence theorems in projective geometry over a field. Fano is \(PG(2,\mathbb F_2)\). The real projective plane cannot contain a Fano subplane: its characteristic is zero, whereas Fano's diagonal-point configuration encodes characteristic two.

The valid bridge currently available is therefore not an embedding of Fano into the real projective plane. It is the combinatorial construction
\[
Q_3/\text{antipodes}\cong K_4,\qquad
Z_1(K_4;\mathbb F_2)\setminus\{0\}=PG(2,\mathbb F_2).
\]
Any connection to Pascal/Pappus/Desargues must be an explicitly defined map between incidence data or a separately justified algebraic reduction, not an identification of the two projective planes.
