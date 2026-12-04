# Case-3 second-order obstruction: interval certification plan

**Tracking issue:** #795  
**Numerical baseline:** merged PR #792  
**Status:** NOT YET INTERVAL-CERTIFIED

## 1. Numerical baseline

The current ideal DAP reconstruction has 20 rigid bodies, 24 revolute joints, and 120 scalar closure residuals. The analytic first Jacobian has floating-point rank 113. After removing the six global SE(3) modes, the numerical nullspace has one internal direction. The analytic directional Hessian along that direction has norm approximately 0.1925551725, and its floating-point left-null projection has norm approximately 0.07110570984.

The analytic Hessian agrees with central second differences at three step sizes to relative errors below (8\times10^{-9}). These checks validate the derivative implementation, but they do not certify the tangent or left-null subspaces.

## 2. Rank-based alternative to an interval SVD

A verified left-null basis is not strictly necessary. Let (J\in\mathbb R^{120\times120}) be the closure Jacobian and (H=D^2F(q_0)[v,v]\).

The desired statement follows from
\[
\operatorname{rank}(J)=113,\qquad
\operatorname{rank}([J\;H])\ge114.
\]
The first equality says the compatibility cokernel has dimension seven. The second says (H\notin\operatorname{Col}(J)), so no acceleration solves (Ja+H=0\).

A possible interval proof is:

1. Reconstruct the exact ideal configuration from its algebraic/radical definitions, or first enclose an exact root with interval Newton/Krawczyk.
2. Enclose every entry of (J) and the internally normalized tangent (v) using outward-rounded interval arithmetic.
3. Enclose (H) using the analytic second directional derivative formula from PR #792.
4. Certify a nonzero 113x113 minor of (J) and a nonzero 114x114 minor of ([J\;H]), using interval Gaussian elimination or a verified determinant method.
5. Establish the matching upper bound \(\operatorname{rank}(J)\le113\) by exact structural null identities, not by observing small singular values.

Floating-point pivoting may select candidate minors, but the selected interval determinants must independently exclude zero.

## 3. The unresolved logical bottleneck

The tangent (v) is not an independent input: it must be an exact null vector of the exact closure Jacobian, modulo the six rigid modes. A floating-point SVD vector followed by interval widening is not enough.

Likewise, the base configuration must be an exact zero of the closure map. A residual of order (10^{-16}) is excellent numerical evidence but is not an exact closure proof.

Therefore the implementation must not claim certification until it supplies either:

- exact algebraic identities proving closure and the required null-vector identities; or
- a validated interval-Newton/Krawczyk enclosure of a true closed configuration and its normalized internal tangent, with all remaining equations validated.

If these conditions cannot be established, the correct output is INCONCLUSIVE, while retaining the numerical result as a separate evidence class.

## 4. Second-order consequence and scope

Once the rank statements and exact tangent are certified, \(H\notin\operatorname{Col}(J)\) proves that no twice differentiable exact motion through the certified configuration can have that tangent, for the specified ideal revolute-joint/DAP model.

This would not prove global rigidity, exclude other disconnected configurations, establish collision clearance, or validate thickness/offset details absent from the model.

## 5. Acceptance tests

- Exact/validated closure is established.
- The tangent is enclosed and satisfies all 120 linearized constraints.
- The six rigid modes are verified independently.
- A 113x113 Jacobian minor interval excludes zero.
- The rank upper bound is established structurally.
- A 114x114 augmented minor interval excludes zero.
- Every interval pivot/determinant is reproducible and excludes zero.
- Any failed enclosure returns INCONCLUSIVE, never PASS.
