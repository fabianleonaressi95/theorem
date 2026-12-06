# HEUREKA M_T endpoint: second-order integrability audit

**Status:** NUMERICALLY_VERIFIED second-order compatibility result for the labelled one-sided endpoint model; not a finite-motion proof.

## Necessary compatibility test

For the three-dimensional internal kernel of the endpoint Jacobian, a necessary second-order condition along a kernel vector \(v\) is
\[
J a + D^2F[v,v]=0,
\]
where \(F\) is the nonlinear revolute-joint constraint map and \(a\) is a coordinate acceleration. Mixed directions require
\[
J a_{ij}+D^2F[v_i,v_j]=0.
\]
A nonzero least-squares residual is a second-order obstruction in the declared chart. A small residual is necessary but not sufficient for a finite motion.

## Constraint map and numerical method

Each of the 24 revolute-joint incidences contributes five residuals: three for hinge-point coincidence and two transverse components of the cross product of the transported axes. Body poses are perturbed by linearly translating each body origin and left-multiplying its rotation by \(\exp([\epsilon\omega]_\times)\).

Centered finite differences estimate the directional and mixed Hessian actions at \(2\cdot10^{-4},10^{-4},5\cdot10^{-5}\). The script independently checks that the finite-difference derivative of the nonlinear residual agrees with the assembled \(120\times120\) Jacobian. The JSON reports Hessian norms, least-squares obstruction norms, relative obstruction, and correction norms for all three kernel directions and all three mixed pairs.

## Results

The Jacobian rank is 111 and its internal kernel dimension is 3. The base nonlinear constraint residual is \(7.0\times10^{-16}\), and the relative finite-difference Jacobian discrepancy is \(1.16\times10^{-10}\).

The three coordinate basis vectors returned by the SVD are individually second-order obstructed: their relative obstruction ratios are approximately \(0.2732,0.5311,0.6172\). The three mixed pairs also have nonzero projected Hessians. This basis-wise observation alone does not imply that every linear combination is obstructed.

A deterministic multistart optimization over the unit sphere in the three-dimensional kernel finds a nontrivial candidate direction
\[
(x_1,x_2,x_3)\simeq(0.7620293,0.4922242,0.4207454),
\]
with projected cokernel obstruction norm \(1.62\times10^{-8}\) at \(h=10^{-4}\). Thus the quadratic obstruction map has at least one numerically near-zero direction, despite the basis vectors individually having nonzero obstruction. The candidate is independently compared with one-sided finite-difference tangents of the reconstructed interior M_T branch. The absolute alignment is (0.9999996700,0.9999999175,0.9999999794) for (delta=2cdot10^{-4},10^{-4},5cdot10^{-5}), respectively. This identifies the near-zero quadratic-obstruction direction with the limiting interior branch tangent to numerical precision. The candidate second-order relative obstruction is (4.75	imes10^{-8},5.59	imes10^{-8},7.31	imes10^{-7}) at the same steps. The multistart search is not a certified global classification of the zero set.
with projected cokernel obstruction norm \(1.62\times10^{-8}\) at \(h=10^{-4}\). Thus the quadratic obstruction map has at least one numerically near-zero direction, despite the basis vectors individually having nonzero obstruction. The candidate must be checked at all three step sizes; the search is not a certified global classification of the zero set.

## Reproduction

Run:
- python scripts/audit_vesica_jitterbug_mt_endpoint_integrability.py
- python -m unittest tests.test_vesica_jitterbug_mt_endpoint_integrability -v

The expanded HEUREKA workflow, including the branch-tangent comparison and regression test, passed on the updated branch.

## Epistemic limits

This tests second-order compatibility only for the labelled one-sided endpoint model. It does not choose between labelled and welded identifications, establish a smooth configuration-space stratum, prove convergence of finite continuation, or validate a physical prototype. A zero second-order obstruction is not an all-orders or finite-motion theorem.
