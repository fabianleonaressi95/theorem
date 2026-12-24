# T236 — Exact codimension-one obstruction in the Q6 four-dimensional carrier

**Status:** `EXACT_CERTIFICATE` (finite incidence obstruction); a global manifold resolution remains `OPEN`.  
**Dependency:** T163 (the Q6 coordinate 4-carrier and its projected/Freudenthal realization).  
**Companion audit:** `rgs-qlg-quaternion-bridge`, `src/q6_four_dimensional_branch_obstruction.py`, PR [#261](https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/pull/261).

## 1. Statement

Let (X_4) be the coordinate 4-skeleton of the six-cube (Q_6=[0,1]^6), consisting of all coordinate 4-faces and their subfaces. Then:

1. (X_4) has 60 coordinate 4-cells and 160 coordinate 3-faces.
2. Every coordinate 3-face is incident to exactly three coordinate 4-cells; the total 3-to-4 incidence count is 480.
3. Consequently (X_4) is not a PL 4-manifold with boundary.
4. No subdivision of (X_4) that preserves its underlying PL space can turn it into a PL 4-manifold with boundary.

This theorem is an obstruction to **subdivision-only** WQ6-01. It is not a no-go theorem for a modified carrier with changed attaching maps, a cut-and-re-pair construction, or a controlled stratified/branched model.

## 2. Exact incidence proof

A coordinate 4-face is specified by choosing four free coordinate axes and fixing the other two coordinates to 0 or 1. Hence
[
f_4(X_4)=\binom64 2^2=60.
]
A coordinate 3-face is specified by three free axes and fixed values on the remaining three, so
[
f_3(X_4)=\binom63 2^3=160.
]

Fix one coordinate 3-face. It has three fixed axes. A coordinate 4-face containing it is obtained by releasing exactly one of these three fixed axes. These are three distinct coordinate 4-faces, and there are no others. Thus every such 3-face has incidence degree 3, and
[
I_{3,4}=160\cdot3=480.
]
Equivalently, each coordinate 4-cell has eight cubical facets, giving (60\cdot8=480), in agreement with the face enumeration.

The companion constructor enumerates the coordinate subsets and fixed bit strings directly. It verifies the 60, 160 and 480 counts, the constant incidence degree 3, and the eight facets per 4-cell. This is an exact integer enumeration, not a floating-point rank test.

## 3. PL local-link obstruction

Let (p) lie in the relative interior of one of the coordinate 3-faces (	au). Since (	au) is codimension one in each incident 4-cell, its normal link in (X_4) consists of one point for each incident 4-cell. It therefore consists of three points.

For a PL 4-manifold with boundary, the normal link at an interior point of a codimension-one face must be (S^0) (two points); at a boundary point it must be a 0-ball (one point). A three-point discrete link is neither. Hence (X_4) is not a PL 4-manifold with boundary.

A PL subdivision changes the triangulation but not the local PL homeomorphism type. In particular, points in the relative interior of the original 3-face retain the same three-sided normal branching. Subdivision can refine the branch locus into smaller faces; it cannot change the local link from three points to one or two. This proves item 4.

The known Freudenthal count of 1,440 4-simplices is therefore not a manifoldness certificate. Nondegeneracy of projected simplex Gram matrices and affine patch tests also do not alter this local topological obstruction.

## 4. WQ6-01 consequence and required repair data

A successful WQ6-01 construction must change the attaching data or change the declared category of the target. At minimum, a proposed manifold resolution must provide:

- an explicit cut/copy/re-pair rule for the three incident sectors along every branch 3-face;
- complete attaching maps for all new 4-cells, compatible on shared 2- and 1-faces;
- a proof that every new codimension-one face has incidence one or two;
- vertex-link certificates: (S^3) at interior vertices and (B^3) at boundary vertices;
- edge- and face-link checks, orientation and boundary compatibility;
- a geometric shape-regularity audit for the projected refinement.

A local triangular transverse link around a 2-dimensional core is not, by itself, a resolution of the present defect: the defect identified here is triple incidence along a 3-dimensional face. Any replacement by a lower-dimensional branch stratum must specify the global cut and re-pairing of those 3-dimensional attaching maps.

The carrier labels (64=1+7+7+49) must remain available throughout any repair. This obstruction certificate removes no Q6 states and assigns no homology rank to the mixed 49-sector.

## 5. Relation to T235 and physical scope

T235 constructs an exact finite 3-dimensional product collar (D\times I) from the T224 two-sheet pushout. It preserves the 90 shared (J(6,3)) diagonals and proves a relative interval-class isomorphism. T235 is not a 4-dimensional manifold resolution and is not used as one here.

**Not established:** a globally resolved PL 4-manifold; a Lorentzian coframe; an independent (SO^+(1,3)) Cartan connection; a PSU/Anti-Twin throat gluing; a spinorial connection; field equations; or a continuum limit.

The theorem closes only the following negative gate:

[
\boxed{\text{Q6 coordinate 4-skeleton + subdivision alone}
\;\not\Rightarrow\;\text{PL 4-manifold}.}
]
