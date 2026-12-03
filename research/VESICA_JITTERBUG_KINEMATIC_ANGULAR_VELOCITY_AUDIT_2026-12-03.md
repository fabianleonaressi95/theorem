# Kinematic angular-velocity reconstruction at the Vesica/Jitterbug C6 contacts

**Date:** 3 December 2026  
**Status:** NUMERICALLY RECONSTRUCTED ON THE DECLARED GRAY CONTINUATION; PHYSICAL-TIME INTERPRETATION OPEN

## Question

Can the actual Jitterbug motion select a transport law at the six point-joint contacts, instead of choosing a static centroid-ray or edge-ray convention?

## Construction

The existing constraint continuation supplies the twelve vertex positions along a numerical pseudo-arclength parameter (s). For each rigid triangular panel (a), let (c_a(s)) be its centroid, (x_i(s)) its three vertices, and differentiate the sampled trajectories numerically. Reconstruct the panel spatial angular velocity (omega_a(s)) from

[
dot x_i=dot c_a+omega_a	imes(x_i-c_a),qquad i=1,2,3.
]

This is an overdetermined (9	imes3) least-squares system for each panel and sample. Independently estimate the spatial angular velocity from the ordered panel frame, (dot R_aR_a^T), and compare the two reconstructions.

At a shared point joint (x) between panels (a,b), test

[
dot c_a+omega_a	imes(x-c_a)
=
dot c_b+omega_b	imes(x-c_b).
]

The parameter differentiated here is the numerical continuation parameter, not physical time. The audit therefore reconstructs the tangent to the computed configuration path; it does not assert a physical rate.

## Local underdetermination

With (dot c_a,dot c_b) fixed by the sampled path, the joint equality is a linear system in the six components ((omega_a,omega_b)):

[
egin{bmatrix}
-[x-c_a]_	imes & [x-c_b]_	imes
end{bmatrix}
egin{bmatrix}omega_a\omega_bend{bmatrix}
=dot c_b-dot c_a.
]

For generic nonzero joint-to-centroid vectors, this (3	imes6) matrix has rank three and nullity three. Thus one shared-point velocity constraint leaves three angular-velocity degrees of freedom, even after the centroid translations are fixed. Point-joint incidence and the equality of joint velocity do not, by themselves, determine a unique relative angular velocity.

The complete trajectories of all three vertices of each rigid panel do select a numerical angular velocity along the chosen Gray path. That selection comes from the full mechanism path and its rigid-panel kinematics, not from the point-joint contact alone.

## What this establishes

- A reproducible least-squares spatial angular velocity can be reconstructed for each rigid panel from its three vertex trajectories.
- The independent frame derivative (dot R R^T) provides a cross-check.
- Adjacent panels predict the same velocity for their shared joint, up to numerical differentiation error.
- The local point-joint constraint has three unconstrained angular-velocity degrees of freedom under the stated data.

## What it does not establish

- No physical clock or physical time parametrization is supplied by pseudo-arclength continuation.
- No unique mechanical hinge axis exists at a point joint.
- No constitutive law, action principle, or physical Cartan connection has been derived.
- The reconstructed angular velocities are not yet a gauge-covariant discrete connection on Q6 or the 64-TG complex.

## Next discriminating step

To promote the path tangent into a physically meaningful transport law, add independent mechanical information: a specified actuator/drive law, inertia and force balance, a variational principle, or additional constraints that remove the three-dimensional local angular-velocity nullspace. Then compare the resulting connection with the centroid-ray and edge-ray candidates without treating either candidate as ground truth.


## Numerical validation

GitHub Actions run **47139953566** completed successfully. It passed the exact C6 audit, the existing 3D frame audit, the centroid/edge-ray transport checks at three step sizes, the new kinematic angular-velocity audit, and the Vesica/Jitterbug regression suite.

At ds=0.02 (38 continuation samples), the reported residuals were:
- maximum rigid-panel velocity fit: (3.9632\times10^{-4});
- independent frame-derivative versus vertex-fit angular velocity: (1.44\times10^{-14});
- maximum shared-joint velocity mismatch: (3.5423\times10^{-4}).

The frame-derivative comparison is at floating-point precision because both constructions differentiate the same ordered panel frame and rigid vertex data. The larger rigid-fit and shared-joint residuals are consistent with finite-difference differentiation of the sampled continuation; they are below the declared (10^{-3}) acceptance threshold and should be refined before interpreting small angular effects.

Across all six selected cycle contacts and all sampled configurations, the local (3\times6) angular-velocity constraint had rank exactly 3 and nullity exactly 3. The maximum reconstructed relative angular-velocity norm along the path was 2.83350 per unit pseudo-arclength parameter. This is not a physical angular speed because the continuation parameter is not physical time.

## Conclusion

The new audit does not produce a unique hinge law. It verifies the local three-dimensional angular-velocity nullspace and reconstructs the actual path tangent from the full three-vertex rigid-panel trajectories. To obtain a physically selected connection, the next model must supply additional mechanics (for example a specified actuator law, inertia/force balance, or a variational principle) and a physical time parametrization.
