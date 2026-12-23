# T311 — Jessen–Kabai incidence and symmetry obstruction

**Status:** CONDITIONAL / OPEN. This note records exact combinatorial facts and a reproducible audit script. It does not claim a projective or Möbius equivalence.

## 1. Scope

T310 established a Euclidean-similarity obstruction for a Jessen Vesica circle versus a Kabai circle. T311 asks a different question: can the complete circle configurations, or a carefully selected subconfiguration, be related by a projective or Möbius map?

The first necessary test is the exact normal/axis data. A projective transformation of the ambient projective plane is bijective on lines and preserves incidence; a Möbius transformation of the sphere is bijective and maps generalized circles to generalized circles. Neither can give a bijection between complete finite circle families of different cardinalities.

## 2. Exact input configurations

### Jessen family

The Jessen vertex set is
\[
V_J=\{\text{all distinct permutations of }(\pm2,\pm1,0)\},
\qquad |V_J|=24,\quad |v|^2=5.
\]
For each oriented vertex \(v\), the equal-sphere intersection circle is cut out by
\[
|x|^2=5,\qquad x\cdot v=\frac52.
\]
Thus there are 24 oriented plane sections. Replacing \(v\) by \(-v\) changes the plane to the opposite parallel plane; it does **not** give the same circle. The 24 sections therefore form 12 antipodal axis-pairs, not 12 identical circles.

### Kabai family

Take the four tetrahedral normals
\[
u_1=(1,1,1),\ u_2=(1,-1,-1),\
u_3=(-1,1,-1),\ u_4=(-1,-1,1),
\qquad |u_i|^2=3.
\]
On \(|x|^2=3\), the eight sections are
\[
u_i\cdot x=+1\quad\text{or}\quad u_i\cdot x=-1.
\]
There are four unoriented normal axes and eight distinct circles.

## 3. Exact obstruction for the complete families

The complete families have cardinalities 24 (Jessen) and 8 (Kabai). Therefore:

- **PROVED:** no bijection of the complete circle families can be induced by a projective or Möbius transformation.
- **PROVED:** the normal-axis families have cardinalities 12 and 4, respectively, so there is no bijection of all axes either.
- **OPEN:** this does not exclude a map between an eight-circle Jessen subfamily and the eight Kabai circles, a many-to-one correspondence, a map preserving only selected incidences, or a non-bijective projection.

## 4. Gram-data audit

For unit normal axes, the absolute Gram entry is
\[
g([v],[w])=\frac{|v\cdot w|}{|v|\,|w|}.
\]
This is independent of the choice of sign representative of each unoriented axis and invariant under orthogonal transformations. It is not, by itself, a complete projective invariant, but it is a useful exact diagnostic.

For the Kabai tetrahedral axes, every distinct pair has
\[
g=\frac13.
\]
For Jessen, the 12 axes have a non-constant absolute Gram distribution. The accompanying script computes the complete rational distribution directly from the integer vectors; it deliberately does not hard-code a numerical histogram.

The differing axis counts and Gram distributions rule out identifying the *entire normal-axis configurations by an orthogonal map*. They do not rule out projective maps, Möbius maps, or selected subsets.

## 5. Next exact tests

1. Compute all pairwise circle-intersection types from the two sphere equations and plane equations, keeping the oriented signs.
2. Build the circle-intersection graph (vertices = circles; edges = nonempty intersections, with multiplicity/type labels).
3. Enumerate Jessen eight-circle subsets up to the signed-permutation symmetry group and compare their exact incidence signatures with Kabai.
4. Only after a matching incidence signature exists, test Möbius invariants (cross-ratios of suitable intersection points) and the induced \(S_4\)-action.

## 6. Epistemic status

| Claim | Status |
|---|---|
| Jessen has 24 oriented sections / 12 axes | EXACT_CERTIFICATE (integer-vector construction) |
| Kabai has 8 sections / 4 axes | EXACT_CERTIFICATE |
| No bijection of the complete families | PROVED (cardinality) |
| No orthogonal identification of full axis sets | PROVED (cardinality; Gram audit is diagnostic) |
| A selected 8-to-8 Möbius/projective correspondence | OPEN |
| An \(S_4\)-equivariant selected correspondence | OPEN |

No physical interpretation, PSU identification, or full Anti-Twin equivariance is asserted here.
