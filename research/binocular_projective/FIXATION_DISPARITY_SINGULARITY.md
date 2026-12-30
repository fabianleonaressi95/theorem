# Fixation singularity and the local 3D Panum region

## Scope

Ideal symmetric model: C_L=(-a,0,0), C_R=(a,0,0), F=(0,0,f). The chart is z>0; angular coordinates are azimuth/elevation relative to each eye's fixation direction. This is not a physiological calibration and does not characterize the full empirical horopter.

## Exact disparity

delta_h = atan((x+a)/z) - atan((x-a)/z) - 2 atan(a/f)

delta_v = atan(y/sqrt((x+a)^2+z^2)) - atan(y/sqrt((x-a)^2+z^2)).

The vertical component vanishes exactly when y=0 or x=0. The horizontal zero locus in the xz-plane is the Vieth-Muller circle. Hence the full zero-disparity set in this model is the union of:
1. the Vieth-Muller circle in y=0;
2. the vertical line x=0,z=f, with arbitrary y.

The second component is a symmetry-induced degeneracy of this two-component angular-disparity map, not a claim about the full empirical 3D horopter.

## Full second-order Taylor jet at fixation

Let R^2=a^2+f^2 and (x,y,z)=(dx,dy,f+dz). The complete second-order jet is

delta_h = -2a/R^2 * dz + 2af/R^4 * (dz^2-dx^2) + O(3)

delta_v = -2a/R^3 * dx*dy + O(3).

The dz^2 term in delta_h is part of the quadratic Taylor jet and must not be discarded in an unrestricted multivariable expansion. If one uses the parabolic scaling dz=O(dx^2) along the local Vieth-Muller branch, dz^2 is fourth order and the familiar branch approximation becomes
delta_h = -2a/R^2 * (dz + f*dx^2/R^2) + higher order under that scaling.

Therefore Ddelta(F) = [[0,0,-2a/R^2],[0,0,0]] and rank Ddelta(F)=1. The first nonzero vertical-disparity jet is mixed quadratic, not a pure dy^2 term. Along dx=0,dz=0 both disparities vanish exactly for every dy.

## Local Panum confidence region

For Sigma=diag(sigma_h^2,sigma_v^2), inserting the full second-order disparity jet into delta^T Sigma^-1 delta <= k^2 gives the leading-jet model

[(-2a/R^2)*dz + (2af/R^4)*(dz^2-dx^2)]^2/sigma_h^2
+ [(-2a/R^3)*dx*dy]^2/sigma_v^2 <= k^2.

This is not generically an elliptic cross-section or a constant-radius Euclidean tube. It is degenerate along the vertical zero-disparity line. sigma_h, sigma_v and k require empirical calibration.

## Status

- PROVED_ANALYTICALLY: exact vertical zero-disparity line in this symmetric model.
- PROVED_ANALYTICALLY: Vieth-Muller circle is a zero-disparity locus in the horizontal plane.
- PROVED_ANALYTICALLY: rank-one fixation Jacobian and full displayed second-order Taylor jet.
- OPEN: physiological Panum covariance and threshold calibration.
- OPEN: asymmetric eyes, torsion, realistic retinal coordinates, and full empirical 3D horopter.

## Reproducibility

Run the audit script at scripts/audits/binocular_fixation_disparity_singularity.py and tests at tests/test_binocular_fixation_disparity_singularity.py. Tests are not claimed as passed until CI reports success for the corresponding commit.
