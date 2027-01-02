# GEOM-NARESSI-01O — A5, quaternionic Pappus obstruction, and the 600-cell

## Purpose

This bridge dossier keeps three mathematical objects separate and records exactly
what is known about their relationship:

1. the five conjugate binary tetrahedral subgroups (2T\leq 2I);
2. the degree-five permutation action of (A_5\cong 2I/\{\pm1\}), and its
   augmentation module (W_4\subset\mathbb Q^5);
3. the quaternionic projective plane (PG(2,\mathbb H)), in which Pappus fails.

## 1. The finite-group and representation side

The T037/T038 construction gives five conjugate subgroup objects and a faithful
degree-five action of (A_5). The permutation module splits as
\[
\mathbb Q^5=\mathbb Q(1,1,1,1,1)\oplus
W_4,\qquad W_4=\{x:\sum_i x_i=0\}.
\]
Its augmentation character is ((4,0,1,-1,-1)), with exact character norm
one. This is a representation-theoretic result. It does not by itself define
points, lines, incidence, or a projective plane.

## 2. The quaternionic incidence side

In (PG(2,\mathbb H)), use affine coordinates with left coefficients and
(ij=k,\ ji=-k). Take
\[
A_1=(1,0),\ A_2=(i,0),\ A_3=(j,0),\qquad
B_1=(0,1),\ B_2=(0,-i),\ B_3=(0,-j).
\]
The first two Pappus intersections are
\[
X=A_1B_2\cap A_2B_1=[1:i:0],\qquad
Y=A_1B_3\cap A_3B_1=[1:j:0].
\]
They are distinct points at infinity. For the third intersection,
\[
A_2B_3: y=kx-j,\qquad A_3B_2:y=-kx-i,
\]
so
\[
Z=\left(\frac{i+j}{2},-\frac{i+j}{2}\right)
\]
is affine. Thus (Z\notin XY), since (XY) is the line at infinity.
Pappus fails. The audit T039 verifies the Hamilton products and both
incidences using exact rational arithmetic.

## 3. The crucial non-identifications

- (A_5) is non-abelian, but non-abelianity of a group is not itself a
  Pappus counterexample.
- (2I) is a finite subgroup of the multiplicative group of unit quaternions;
  it is not a division ring and cannot be substituted as a coordinate
  division ring for (\mathbb H).
- (W_4) is a four-dimensional rational representation; dimension four does
  not make it a projective plane or a four-dimensional geometric subcomplex.
- The five (2T) subgroups are subgroup objects obtained from the 600-cell
  quaternion model. A canonical identification with five vertices, cells,
  axes, or a specific (W_4)-subspace of the 600-cell remains OPEN.

## 4. Epistemic ledger

| Claim | Status |
|---|---|
| Five conjugate (2T) subgroups and degree-five (A_5) action | EXACT_CERTIFICATE (T037) |
| (\mathbb Q^5=\mathbf1\oplus W_4), (W_4) irreducible | EXACT_CERTIFICATE, subject to T038 CI |
| Pappus fails in (PG(2,\mathbb H)) for the displayed configuration | EXACT_CERTIFICATE (T039) |
| The (A_5) action induces the displayed quaternionic incidence geometry | OPEN |
| Canonical realization of (W_4) as a 600-cell geometric object | OPEN |

## 5. Reproducibility

Run `python audits/t039_quaternionic_pappus_bridge.py`.

This dossier is a bridge and a separation-of-scopes audit. It does not claim
that the five-subgroup action causes the Pappus failure, nor that the
quaternionic plane is coordinatized by (2I).
