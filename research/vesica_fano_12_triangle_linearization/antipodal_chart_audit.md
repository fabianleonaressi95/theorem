# Coordinate audit: antipodal action on the proposed six-square partition

**Status: EXACT_COMBINATORIAL obstruction for the stated chart partition.**

## 1. Spherical chart and bands

Use
\[
X(\theta,\varphi)
=R(\cos\varphi\cos\theta,\cos\varphi\sin\theta,\sin\varphi),
\]
with longitude \(\theta\in\mathbb R/2\pi\mathbb Z\) and two bands
\[
B_+ : 0\leq\varphi\leq\alpha,
\qquad
B_- : -\alpha\leq\varphi\leq0.
\]

The antipodal map is
\[
\mathcal A(X(\theta,\varphi))
=X(\theta+\pi,-\varphi).
\]

In the earlier rectangular chart, set
\[
s=\frac{3\alpha}{2\pi}\theta,
\qquad s\in\mathbb R/3\alpha\mathbb Z.
\]
Each band is represented by a rectangle of width \(3\alpha\) and height \(\alpha\), divided into three chart-squares:
\[
Q_i^+=[i\alpha,(i+1)\alpha]\times[0,\alpha],
\]
\[
Q_i^-=[i\alpha,(i+1)\alpha]\times[-\alpha,0],
\qquad i=0,1,2.
\]

Each chart-square may be divided along a chosen diagonal into two chart-triangles.

## 2. Antipodal action in chart coordinates

Since \(\theta\mapsto\theta+\pi\), the rescaled longitude changes by
\[
s\mapsto s+\frac{3\alpha}{2}\pmod{3\alpha}.
\]
At the same time \(\varphi\mapsto-\varphi\).

Therefore
\[
(s,\varphi)\mapsto
\left(s+\frac{3\alpha}{2}\pmod{3\alpha},-\varphi\right).
\]

The longitude shift is one and a half chart-square widths, not an integer number of widths. For example,
\[
[0,\alpha]\mapsto
[3\alpha/2,5\alpha/2],
\]
which crosses the boundary at \(2\alpha\). Thus a single square is sent to parts of two squares.

Equivalently, the grid boundary \(s=i\alpha\) is sent to
\[
s=(i+3/2)\alpha\pmod{3\alpha},
\]
which is not a boundary of the three-square grid.

## 3. Consequence

The six-square partition (three squares in each band) is **not invariant** under the spherical antipodal map. Consequently, the earlier identification
\[
\mathcal A(T_i^+)=T_i^-
\]
for six same-index triangle pairs does not follow from this partition. Nor is the six-dimensional antipodal quotient \(W/R\) yet a quotient induced by the geometry.

This corrects the earlier proposed geometric interpretation. The abstract quotient and the Fano linear certificate remain valid algebraic constructions, but their realization by these six chart-squares is OPEN and, with the stated indexing, the claimed pairwise action is false.

## 4. Two consistent repairs to investigate

### Repair A: refine the longitude grid

Use an even number \(N\) of equal longitude sectors per band. The antipodal shift is then \(N/2\) sectors, so the grid is preserved:
\[
i\longmapsto i+N/2\pmod N.
\]
For \(N=6\), the two bands give twelve chart-squares and six antipodal square-pairs. A diagonal pattern must additionally be chosen equivariantly so that the antipode maps each triangle to a triangle.

### Repair B: change the chart decomposition

Retain six total cells only if a different cell decomposition is designed whose boundaries are invariant under the half-turn \(\theta\mapsto\theta+\pi\). The rectangular three-by-two grid described above does not have this property.

## 5. Metric warning

These are squares in the parameter rectangle, not Euclidean squares on the sphere. The spherical metric is
\[
ds_{S^2}^2=R^2\bigl(d\varphi^2+\cos^2\varphi\,d\theta^2\bigr),
\]
so the chart rectangles are not isometric to planar squares in general.

## 6. Next exact task

Before constructing a triangle-incidence matrix, choose an antipodally invariant cellulation and a diagonal rule preserved by \(\mathcal A\). Then list its vertices and triangles, form the incidence matrices, and only afterwards test whether an induced binary quotient yields the seven Fano lines.
