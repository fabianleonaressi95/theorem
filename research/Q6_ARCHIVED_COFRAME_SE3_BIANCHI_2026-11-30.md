# Archive-backed Q6 coframe and SE(3) cubical Bianchi — 2026-11-30

## Objective

Combine the archived PSU connection and carrier-derived edge coframe with the exact cubical SE(3) Bianchi construction already tested on the site-SPD coframe. This is a separate run: it uses the original A13 fibre NPZ and RGS embedding NPZ.

## Finite construction

For each positively oriented Q6 edge, use the archived link in local radial frames,
\[
R_{gh}^{\rm loc}=F_h^T R_{gh}^{\rm PSU}F_g,
\]
and the carrier-derived coframe increment
\[
E_{gh}=\tfrac12\left(F_g^T(X_h-X_g)+(R_{gh}^{\rm loc})^{-1}F_h^T(X_h-X_g)\right).
\]
Package these into an affine link
\[
G_{gh}=(R_{gh}^{\rm loc},\,R_{gh}^{\rm loc}E_{gh})\in SE(3).
\]
The reverse edge is the exact group inverse.

For each of the 240 coordinate squares, the base-frame affine closure
\[
\tau_p=H_p^{-1}t_p=(R_p^{\rm loc})^Tt_p
\]
must agree with the archived coframe path sum. For each of the 160 elementary cubes, the six adjacent-swap face loops are transported to the cube base and multiplied in their non-Abelian order.

## Translation-sector identity

If the six transported face holonomies, all based at the cube origin, are
\[
\widehat H_k=(\widehat R_k,\widehat t_k),\qquad k=1,\ldots,6,
\]
and their ordered product is
\[
\widehat H_6\widehat H_5\cdots\widehat H_1=I,
\]
then the translation component gives the exact identity
\[
\widehat t_6+\widehat R_6\widehat t_5+
\widehat R_6\widehat R_5\widehat t_4+\cdots+
\widehat R_6\widehat R_5\widehat R_4\widehat R_3\widehat R_2\widehat t_1=0.
\]
Writing \(\widehat\tau_k=\widehat R_k^{-1}\widehat t_k\), equivalently,
\[
\widehat\tau_6+\widehat R_5\widehat\tau_5+
\widehat R_5\widehat R_4\widehat\tau_4+\cdots+
\widehat R_5\widehat R_4\widehat R_3\widehat R_2\widehat R_1\widehat\tau_1=0.
\]

This is an exact finite translation-sector consequence of the affine group identity. It is **not** by itself a proof of the continuum Cartan torsion identity \(D_\omega T=R\wedge e\): the face translations are affine closure observables, and a compatible continuum reconstruction/refinement theorem is still absent.

## Reproduction

    python scripts/audit_q6_archived_coframe_se3_bianchi.py

The script writes audits/Q6_ARCHIVED_COFRAME_SE3_BIANCHI_2026-11-30.json and fails if any of the face-closure, 160-cube Bianchi, translation-sector, or full-SE(3) gauge-covariance residuals exceed 1e-10.

## Evidence boundary

This is a finite archive-backed lattice identity. It does not establish a continuum Cartan torsion 2-form, the differential Bianchi identity, deWit–Nye dislocation density, a Burgers vector, a variational action, or a physical field equation.
