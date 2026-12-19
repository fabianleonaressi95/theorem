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

## CI verification

The exact finite-group workflow completed successfully on 2026-12-19:
[run 50483532978](https://github.com/fabianleonaressi95/theorem/actions/runs/50483532978),
run number 23, PR head `acb0a056d023907f39719983f16e44ab7b186ee6).

- Standalone SL(2,5)/2I and Q6 orbit audit: **success**.
- 2I/Q6 permutation-module tests: **5 passed**.
- 600-cell/Q6 incidence graph tests: **5 passed**.
- Existing Q6 QAT regression workflow: [run 50483533038](https://github.com/fabianleonaressi95/theorem/actions/runs/50483533038), **15 passed**; this includes the two new bridge integration tests.

The computed orbit profile is ((15,15,30,30,30)), with stabilizers
((4,4,2,2,2)). The intertwiner-space dimension is 240. The 600-cell
1-skeleton has 720 edges and degree 12; the specified Q6 antipodal-square
pair graph has 960 edges and degree 16. The Laplacian spectra are numerical
eigensolver outputs, while the degree obstruction is exact.
