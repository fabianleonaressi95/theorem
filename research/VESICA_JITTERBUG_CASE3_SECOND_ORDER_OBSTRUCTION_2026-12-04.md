# Case-3 mechanism: analytic second-order obstruction

**Issue:** #789  
**Baseline:** merged PR #760  
**Model:** 20 rigid bodies, 24 ideal revolute joints, 120 scalar closure residuals.

## Purpose

The prior audit reconstructed the nonlinear closure map and its analytic first Jacobian, reconciled it with the legacy tangent matrix, and estimated the directional Hessian by central second differences. This follow-up independently derives the exact second directional derivative in the same body-twist chart.

## Pose chart

For each body, the chart is
\[
p(t)=p_0+t v,\qquad R(t)=\exp(t[\omega]_{\times})R_0.
\]
For a world-frame attachment vector \(r=R_0r_{local}\),
\[
r'(0)=\omega\times r,\qquad
r''(0)=\omega\times(\omega\times r).
\]

For the three point-coincidence residuals at a revolute joint, the second directional derivative is
\[
x_p''(0)-x_d''(0)
=\omega_p\times(\omega_p\times r_p)
-\omega_d\times(\omega_d\times r_d).
\]

For the two axis-alignment residuals, let \(a_p(0)=a_d(0)=a\), and let \(q_1,q_2\) be the fixed transverse basis used by the closure map. Then
\[
(a_p\times a_d)''(0)
=a_p''\times a+2a_p'\times a_d'+a\times a_d'',
\]
where
\[
a_p'=\omega_p\times a,\quad a_d'=\omega_d\times a,
\quad a_p''=\omega_p\times(\omega_p\times a),\quad
a_d''=\omega_d\times(\omega_d\times a).
\]
The two scalar second derivatives are the projections onto \(q_1,q_2\).

## Obstruction criterion

Let \(J\) be the 120x120 first Jacobian at the closed configuration, \(v\) its unique internal tangent modulo the six rigid-body modes, and \(Y\) a basis of the left nullspace. A twice differentiable exact motion with tangent \(v\) would require an acceleration \(a_2\) satisfying
\[
J a_2 + D^2F(q_0)[v,v]=0.
\]
Multiplication by \(Y^T\) gives the necessary condition
\[
Y^T D^2F(q_0)[v,v]=0.
\]
A nonzero projection therefore obstructs a C2 finite-motion branch with that tangent for this ideal DAP model.

## Validation

The implementation computes the directional Hessian analytically and compares it with the existing central second differences at \(h=2\times10^{-3},10^{-3},5\times10^{-4}\). Regression tests require the analytic/finite-difference relative discrepancy to remain below \(10^{-6}\), and require a nonzero left-null projection.

## Scope

This is an independently differentiated numerical obstruction, not yet a formal interval certificate for the tangent or left-null spaces. It excludes a C2 motion branch through this configuration with the computed internal tangent if the tests pass. It does not prove global rigidity, exclude other disconnected configurations, certify finite collision clearance, or validate non-ideal DAP thickness/offset details.
