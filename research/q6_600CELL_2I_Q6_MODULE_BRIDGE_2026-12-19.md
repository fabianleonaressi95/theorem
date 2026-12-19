# 600-cell / binary icosahedral / Q6 module comparison

**Status: exact finite-group audit; equivariant bijection obstructed; incidence bridge OPEN.**

## 1. The 600-cell source

The 120 vertices of the 600-cell are the 120 unit quaternions forming
\[
2I\cong SL(2,5).
\]
The audit enumerates all determinant-one 2-by-2 matrices over \(\mathbb F_5\)
and verifies group order 120, the central subgroup \(\{I,-I\}\), and
60 central antipodal pairs. Left multiplication is the regular action of
\(2I\) on its 120 elements. On antipodal pairs, the action factors through
\[
2I/\{\pm I\}\cong PSL(2,5)\cong A_5,
\]
and is regular on 60 points.

## 2. Q6 target

The target consists of the 120 antipodal pairs among the 240 square 2-faces
of Q6. Under the exact signed icosahedral A5 action already audited in
dodeca_icosa_q6_equivariance_obstruction.py, the target orbit sizes are
\[
15,15,30,30,30,
\]
with stabilizer orders
\[
4,4,2,2,2.
\]
These are nontrivial stabilizers, unlike the regular 600-cell antipodal
quotient.

## 3. Exact obstruction

A regular 60-point A5-set cannot be A5-equivariantly bijective to a
120-point target. More strongly, even after comparing the 120 H3 flags
(two regular A5-orbits of size 60) with the 120 Q6 antipodal square pairs,
the orbit profiles are
\[
(60,60)\ne(15,15,30,30,30).
\]
Thus no A5-equivariant bijection exists for any isomorphism between the
abstract source and target copies of A5. This is an orbit-stabilizer
obstruction, not a numerical fit.

## 4. Linear intertwiners are not obstructed

For complex permutation modules, the dimension of
\[
\operatorname{Hom}_{A_5}(\mathbb C[X],\mathbb C[Y])
\]
equals the number of diagonal A5-orbits on \(X\times Y\). If \(X\) is
two copies of the regular A5-set and \(|Y|=120\), this dimension is
\[
2|Y|=240.
\]
Therefore equivariant linear maps exist in abundance. Group symmetry alone
does not select a unique map, and this calculation does not establish
incidence preservation, geometric compatibility, or a PSU interpretation.

## 5. Next discriminating experiment

A meaningful bridge must supply extra structure beyond A5-equivariance:
an incidence operator, metric, spectral operator, or a geometrically defined
kernel. The next test should ask whether such an independently specified
operator intertwines, then calculate its exact rank, kernel, image, and
incidence defect. No arbitrary basis ordering or vertex pairing is admissible.

## 6. Epistemic ledger

- **EXACT:** enumeration of \(SL(2,5)\), order 120, centre \(C_2\), and
  60 antipodal central cosets.
- **EXACT GROUP-THEORETIC:** regular A5 action on the 600-cell antipodal pairs.
- **EXACT COMPUTATIONAL:** Q6 antipodal-pair orbit profile under the signed
  A5 action, inherited from the existing finite signed-permutation audit.
- **PROVED:** no equivariant bijection from either the regular 60-point
  600-cell antipodal quotient or the two-regular-orbit H3 flag source to
  the Q6 target.
- **EXACT CHARACTER-THEORETIC:** complex intertwiner-space dimension 240
  for the two-regular-orbit H3 source and the 120-point Q6 target.
- **OPEN:** any canonical incidence-preserving or geometrically defined
  linear bridge; any connection to PSU–Anti-Twin.
