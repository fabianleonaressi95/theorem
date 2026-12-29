# Common and differential binocular coordinates: local rank audit

## Scope

This audit compares (i) disparity alone and (ii) disparity together with the common angular coordinates, in the ideal symmetric two-eye model. It is an analytic/geometric audit, not a physiological model or a validation of cortical processing.

Let the eyes be C_L=(-a,0,0), C_R=(a,0,0), fixation F=(0,0,f), with a,f>0 and z>0. Define alpha_L, alpha_R, beta_L, beta_R as in FIXATION_DISPARITY_SINGULARITY.md.

## Invertible common/differential split

Set

- delta_h = alpha_L - alpha_R - 2 atan(a/f)
- delta_v = beta_L - beta_R
- gamma_h = (alpha_L + alpha_R)/2
- gamma_v = (beta_L + beta_R)/2.

This is an invertible affine-linear change of the four angular measurements (within a fixed angular chart):

- alpha_L = gamma_h + (delta_h + 2 atan(a/f))/2
- alpha_R = gamma_h - (delta_h + 2 atan(a/f))/2
- beta_L = gamma_v + delta_v/2
- beta_R = gamma_v - delta_v/2.

Thus the split does not create information. It makes explicit which information is discarded if only disparities are retained.

## Fixation Jacobians

Write R^2=a^2+f^2. In coordinates (x,y,z), evaluated at F:

D(delta_h,delta_v)(F) =
[[0,0,-2a/R^2],
 [0,0,0]],

which has rank 1.

For the full split:

D(delta_h,delta_v,gamma_h,gamma_v)(F) =
[[0,0,-2a/R^2],
 [0,0,0],
 [f/R^2,0,0],
 [0,1/R,0]].

For a,f>0 this matrix has rank 3. Its three nonzero singular values are

f/R^2, 1/R, 2a/R^2

(up to ordering). Hence full local rank does not imply good conditioning: when the baseline 2a is small relative to fixation distance f, the depth-sensitive singular value 2a/R^2 is small.

## Three model comparison

1. Disparity-only: rank 1 at fixation; the vertical zero-disparity line and the second-order mixed term remain.
2. Common + differential coordinates: locally rank 3; this is ordinary calibrated binocular measurement information expressed in a different coordinate basis. It is not an extra sensor or a cortical effect.
3. Citti-Sarti association: an orientation-dependent cortical kernel may impose continuity/regularity or select among candidate associations. It cannot recover geometric information absent from its inputs. Any improvement must be tested against a baseline that already receives all four angular measurements, and must be measured on explicit matching/regularization tasks.

## Numerical audit

Run:

`python scripts/audits/binocular_common_differential_audit.py`

Tests:

`pytest -q tests/test_binocular_common_differential_audit.py`

The audit reports the analytic Jacobians, ranks, singular values, condition number, and reconstruction error for the common/differential coordinate transform.

## Epistemic status

- PROVED_ANALYTICALLY: invertibility of the common/differential split in a fixed angular chart.
- PROVED_ANALYTICALLY: rank 1 for disparity-only and rank 3 for the full four-angle map at fixation.
- EXACT_FOR_THIS_LINEARIZATION: singular values and condition number of the local Jacobian.
- OPEN: robustness under eye asymmetry, torsion, calibration noise, finite retinal fields, and realistic projection models.
- OPEN: whether a Citti-Sarti-type kernel improves matching beyond the full four-angle geometric baseline.
- OPEN: positive-semidefinite construction and physiological calibration of any binocular cortical kernel.

