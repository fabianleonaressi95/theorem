# Covariant affine development for binocular landmark barycentres

## Why T171 alone is not affine development

For a finite landmark ensemble, T171 gives the exact local response
\[
\partial_\tau c=\Sigma g
\]
for an affine scalar potential, and its moving-configuration extension gives
\[
\partial_q c=\mathbb E_p[\partial_q X]
+\operatorname{Cov}_p\!\left(X,\partial_q\log a+
\tau\partial_q\phi\right).
\]
These are derivatives of a barycentre in a chosen affine coordinate chart.
They do not identify tangent spaces at different configurations, define
parallel transport, or produce connection holonomy.

In particular, binocular disparity is observation data; it is not itself a
connection coefficient. Nor can a covariance matrix be relabelled as torsion.

## Affine-bundle convention

Let \(q(t)\) be a path in the joint material/observation configuration space.
The reconstructed barycentre \(c(t)\in\mathbb R^d\) is represented in a local
affine frame. Supply a linear connection \(A_t\in\mathfrak{gl}(d)\) and an
affine translational part \(b_t\in\mathbb R^d\), both evaluated on \(\dot q\).
Use the convention
\[
D_t c=\dot c+A_t c+b_t.
\]
Let \(U(t)\) identify the initial vector frame with the current one:
\[
\dot U=-A_tU,\qquad U(0)=I.
\]
The affine development into the initial fibre is
\[
\xi(T)=\int_0^T U(t)^{-1}
\left(\dot c+A_tc+b_t\right)\,dt.
\]
The implementation uses piecewise-constant midpoint connection data and
matrix-exponential transport. It is a numerical integrator for a supplied
connection, not a connection estimator.

## How to connect it to the ball experiment without forcing a result

1. Keep material configuration \(q_m\), eye poses \(q_e\), and image data
   separate. Reconstruct common 3-D landmarks with calibrated stereo.
2. Compute the T171 barycentre and covariance on material landmarks and on
   reconstructed landmarks separately. Carry correspondence/visibility
   confidence as observational weights, not physical mass.
3. Define local frames from the reconstructed surface geometry on overlapping
   patches. A surface Levi-Civita connection transports tangent vectors;
   affine normal-offset data, if used, must be specified separately.
4. Compute transition functions on patch overlaps and test their cocycle
   consistency. The sphere has no global smooth tangent frame, so a single
   global tangent-frame gauge is not admissible.
5. Evaluate path-dependent affine development along at least two independent
   paths between the same configurations. Their difference probes curvature/
   holonomy of the chosen connection. A one-parameter inflation path alone
   cannot establish nontrivial curvature.
6. Only after the connection is independently defined should one compare
   its translational closure with a Burgers-type quantity. T171 response,
   Levi-Civita curvature, and teleparallel torsion remain distinct observables.

## Epistemic status

- T171 finite-landmark response: PROVED in its stated finite-dimensional
  assumptions.
- Affine-development formula: exact definition for a supplied affine
  connection.
- This module's midpoint/exponential integrator: NUMERIC; covered by limiting
  and constant-connection tests.
- A physically justified connection extracted from binocular ball data,
  nontrivial path holonomy, and nonzero teleparallel torsion: OPEN.

## Reproducibility

\`python -m unittest tests.test_soccerball_affine_development -v\`
