# Jitterbug ridge-coordinate quadrature for near-parallel mutual pairs

Date: 2026-12-05

## Problem

The regularized segment-pair Neumann kernel is
\[
I_{ij}= (u\cdot v)\int_0^1\!\int_0^1
\frac{ds\,dt}{\sqrt{|p_0+s u-q_0-t v|^2+a^2}}.
\]
For nearly parallel segments, the integrand's near-field set is elongated along a diagonal ridge in the \((s,t)\) square. A point-centred two-dimensional Duffy map is not the appropriate chart for this geometry.

## Coordinate reduction

Set \(L=|u|\), \(e=u/L\), and decompose
\[
v=v_\parallel e+v_\perp,\qquad
b=p_0-q_0=b_\parallel e+b_\perp.
\]
At fixed \(t\), use
\[
x=b_\parallel+Ls-v_\parallel t,\qquad
\rho(t)^2=a^2+|b_\perp-t v_\perp|^2.
\]
Then
\[
|p_0+s u-q_0-t v|^2+a^2=x^2+\rho(t)^2,
\]
and the integral in \(s\) is exact:
\[
\int_0^1\frac{ds}{\sqrt{x(s,t)^2+\rho(t)^2}}
=\frac{1}{L}\left[
\operatorname{asinh}\!\left(\frac{x_{hi}(t)}{\rho(t)}\right)
-\operatorname{asinh}\!\left(\frac{x_{lo}(t)}{\rho(t)}\right)
\right].
\]
The remaining scalar integral in \(t\) is evaluated with composite Gauss-Legendre quadrature. Its partition is refined around the transverse closest point
\[
t_* = \operatorname{clip}_{[0,1]}
\frac{b_\perp\cdot v_\perp}{|v_\perp|^2},
\]
with local scale \(\rho(t_*)/|v_\perp|\).

For exactly parallel segments, \(v_\perp=0\) and \(\rho\) is constant. The remaining integral also has a closed form using
\[
F(x)=x\,\operatorname{asinh}(x/\rho)-\sqrt{x^2+\rho^2},
\qquad F'(x)=\operatorname{asinh}(x/\rho).
\]
The implementation uses this closed form instead of a numerical ridge integral in the exactly parallel limit.

## Solver routing

For inter-winding segment pairs selected by the existing geometric near-pair screen and with centreline distance \(d\leq4a\):
- \(\sin\theta\leq0.05\): ridge-coordinate integration;
- \(\sin\theta>0.05\): analytic-reduced integration (one segment parameter integrated in closed form, composite Gauss over the other), which covers interior, endpoint and residual near-parallel minima without a midpoint fallback.

Pairs farther than \(4a\) continue to use the adaptive tensor-product Gauss kernel from the existing near-pair path. The earlier point-centred Duffy chart is no longer used on this path: the analytic-reduced kernel subsumes its interior-minimum regime and additionally covers the boundary minima that Duffy rejected.

## Regression evidence

The test suite checks:
1. exactly parallel segments against the closed-form double integral;
2. a near-parallel pair against an independent unsplit 2048-point one-dimensional Gauss reference;
3. reciprocity under exchanging segments;
4. sign reversal under reversing one segment orientation;
5. the actual solver route for a near-parallel pair.

The dedicated near-diagonal workflow passes. The Jitterbug refinement workflow has passed its unit-test stages; paired audit stages are still running at the time of this note.

## Limits and epistemic status

This is a finite-dimensional numerical quadrature implementation. The panel-doubling criterion is a posteriori and is not a rigorous error bound. The Duffy boundary-minimum case remains untreated by a dedicated boundary chart. No continuum convergence theorem, global passivity theorem, finite-conductor model, or experimental validation follows from these tests.
