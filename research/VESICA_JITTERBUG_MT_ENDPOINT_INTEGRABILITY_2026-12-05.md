# HEUREKA M_T endpoint: second-order integrability audit

**Status:** NUMERICALLY_VERIFIED audit of second-order compatibility for the labelled one-sided endpoint model; not a finite-motion proof.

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

## Reproduction

Run:
- python scripts/audit_vesica_jitterbug_mt_endpoint_integrability.py
- python -m unittest tests.test_vesica_jitterbug_mt_endpoint_integrability -v

## Epistemic limits

This tests second-order compatibility only for the labelled one-sided endpoint model. It does not choose between labelled and welded identifications, establish a smooth configuration-space stratum, prove convergence of finite continuation, or validate a physical prototype. A zero second-order obstruction is not an all-orders or finite-motion theorem.
