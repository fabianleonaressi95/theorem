# Binocular SO(3) kinematics: exact six-dimensional factorization

**Status:** `EXACT_CERTIFICATE` for the stated Lie-group algebra; physiological interpretation `OPEN`.

## 1. Configuration space

An eye orientation is an element of (SO(3)), hence has three local degrees of freedom. A binocular orientation pair is
\[
(R_L,R_R)\in SO(3)_L\times SO(3)_R,
\qquad \dim=3+3=6.
\]
This agrees with the general configuration-space statement in Hess (2018), *On the role of ocular torsion in binocular visual matching*, DOI [10.1038/s41598-018-28513-8](https://doi.org/10.1038/s41598-018-28513-8).

The six-dimensional statement describes the general orientation configuration. It does not imply that all six dimensions are independently explored under fixation, fusion, or physiological oculomotor constraints.

## 2. A Lie-group midpoint/relative chart

Define the relative rotation in the left-eye body frame:
\[
D=R_L^{-1}R_R=R_L^TR_R.
\]
Use the principal logarithm (d=\operatorname{Log}(D)\in\mathbb R^3), with angle in ([0,\pi]). Define the geodesic midpoint:
\[
C=R_L\operatorname{Exp}(d/2).
\]
Then the pair is reconstructed exactly (away from the logarithm's usual branch ambiguity at angle (pi)) by
\[
R_L=C\operatorname{Exp}(-d/2),\qquad
R_R=C\operatorname{Exp}(d/2).
\]
Locally, (c=\operatorname{Log}(C)\) and (d=\operatorname{Log}(D)) provide six coordinates:
\[
(c,d)\in\mathbb R^3\times\mathbb R^3.
\]

This is a nonlinear group factorization. It is not the componentwise average and difference of Euler angles; rotations do not commute. The midpoint (C) is the common orientation mode and (D) the relative mode in this specified convention. These are geometric coordinates, not yet identified with the physiological cycloversion/cyclovergence signals in every reference frame.

## 3. Quaternion convention

The module accepts unit quaternions in ((w,x,y,z)) order and normalizes nonzero inputs before conversion to (SO(3)). A unit quaternion has four components subject to one norm constraint and the double-cover identification (q\sim -q); it therefore represents three, not four, rotational degrees of freedom.

## 4. Q6 pairing

The existing Q6 pair encoding is retained as a separate discrete layer:
\[
q=8z_L+z_R,\qquad z_L,z_R\in\{0,\ldots,7\}.
\]
Exhaustive enumeration gives:
\[
64=1+7_L+7_R+49_{LR}.
\]
This module only combines already-defined per-eye zone labels. It does **not** invent angular thresholds or quantize the new (SO(3)) coordinates. A scientifically justified quantizer for full 3D eye orientation remains `OPEN`.

## 5. Scope and non-claims

- Ocular torsion is a physiological rotation about an eye's visual axis; it must be extracted relative to a calibrated visual-axis/reference-frame convention.
- Cartan torsion (T^a) is the torsion 2-form of an affine connection.
- Curvature (R^a{}_b) is the curvature 2-form of that connection.
- The module computes neither Cartan form from eye rotations nor a Cartan connection on the viewed scene.
- The module does not claim one eye measures torsion and the other curvature.
- Cycloversion/cyclovergence are physiological conjugate/disconjugate torsional modes; the midpoint/relative (SO(3)) factorization is a general 3D group construction. A comparison requires calibrated data and a defined visual-axis frame.

## 6. Tests

`tests/test_q6_binocular_so3.py` checks:
1. exponential/logarithm round trips, including small and near-(\pi) rotations;
2. quaternion/matrix round trips;
3. exact reconstruction of a binocular pair from midpoint and relative coordinates;
4. non-commuting rotations;
5. exhaustive Q6 index coverage and the (1+7+7+49) partition.

The tests certify the implementation's declared algebra, not a physiological model.
