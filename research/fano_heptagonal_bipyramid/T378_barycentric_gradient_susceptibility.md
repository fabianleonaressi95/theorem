# T378 — Barycentric-gradient susceptibility on the heptagonal bipyramid

## Status and scope

This note transfers the already established finite-landmark identity
\[
\frac{dc}{d\tau}=\Sigma(\tau)g
\]
to the regular heptagonal bipyramid. It does **not** redefine BARYCENTER-GRADIENT-001 and does not identify the bipyramid with the Fano plane or the Heawood graph.

The model is a Euclidean regular heptagonal bipyramid with equatorial radius \(R>0\), apices \((0,0,\pm h)\), \(h>0\), and equatorial vertices
\[
v_i=(R\cos\theta_i,R\sin\theta_i,0),\qquad
\theta_i=2\pi i/7.
\]
The fourteen triangular faces are \(F_i^\pm=(a_\pm,v_i,v_{i+1})\), indices modulo seven. All faces are congruent, hence their area weights are equal. Their centroids are
\[
x_i^\pm=\frac13(a_\pm+v_i+v_{i+1})
       =(\rho\cos\phi_i,\rho\sin\phi_i,\pm h/3),
\quad
\rho=\frac{2R\cos(\pi/7)}3,\quad
\phi_i=2\pi(i+1/2)/7.
\]

## Global 14-landmark law

With equal face-area weights and exponential tilt
\[
p_i^\pm(\tau)=
\frac{\exp(\tau g\cdot x_i^\pm)}
{\sum_{j,\epsilon}\exp(\tau g\cdot x_j^\epsilon)},
\qquad
c(\tau)=\sum_{i,\epsilon}p_i^\epsilon(\tau)x_i^\epsilon,
\]
the inherited identity gives
\[
c'(\tau)=\Sigma_{14}(\tau)g,
\quad
\Sigma_{14}(\tau)=\sum_{i,\epsilon}p_i^\epsilon
(x_i^\epsilon-c)(x_i^\epsilon-c)^T.
\]
At zero tilt, the centroid is the origin and the covariance is exactly
\[
\boxed{
\Sigma_{14}(0)=
\operatorname{diag}\left(
\frac{2R^2\cos^2(\pi/7)}9,
\frac{2R^2\cos^2(\pi/7)}9,
\frac{h^2}9
\right).}
\]
Thus the global response has a two-dimensional isotropic equatorial sector and a one-dimensional pole-antisymmetric sector. The covariance commutes with the dihedral rotations/reflections of the equatorial heptagon and is invariant under north-south exchange.

## Local face-star laws

For an equatorial vertex \(v_i\), the four incident face centroids are \(x_{i-1}^+,x_i^+,x_{i-1}^-,x_i^-\). Their equal-weight local barycenter is
\[
c_{v_i}(0)=
(\rho\cos(\pi/7)e_i,0),
\]
where \(e_i=(\cos\theta_i,\sin\theta_i,0)\). In the orthonormal frame (radial, tangential, vertical), the local covariance is
\[
\boxed{
\Sigma_{v_i}(0)=
\operatorname{diag}\left(
0,\frac{R^2\sin^2(2\pi/7)}9,\frac{h^2}9
\right).}
\]
For either apex, its seven incident face centroids form a regular heptagon at constant height. The local covariance is
\[
\boxed{
\Sigma_{a_\pm}(0)=
\operatorname{diag}\left(
\frac{2R^2\cos^2(\pi/7)}9,
\frac{2R^2\cos^2(\pi/7)}9,0
\right).}
\]
These formulas are exact trigonometric identities, not fitted numerical tensors.

For nonzero tilt, every local star separately obeys the same exact susceptibility identity with its own normalized area-weighted exponential probabilities.

## North-south fold and the Fano seven-cycle

Let \(P:\mathbb R^{14}\to\mathbb R^7\) fold the two face orbits:
\[
(Pz)_i=z_i^++z_i^-.
\]
For probability weights this is pushforward of mass; the folded landmark is the common horizontal midpoint
\[
y_i=\frac{x_i^++x_i^-}{2}
=(\rho\cos\phi_i,\rho\sin\phi_i,0).
\]
At zero tilt the folded seven-landmark covariance is
\[
\boxed{
\Sigma_7(0)=
\operatorname{diag}\left(
\frac{2R^2\cos^2(\pi/7)}9,
\frac{2R^2\cos^2(\pi/7)}9,0
\right).}
\]
The lost variance is exactly the vertical term \(h^2/9\). The fold is equivariant for the Singer shift \(i\mapsto i+1\) and invariant under pole exchange. It therefore factors out the pole-antisymmetric mode while retaining the seven-cycle geometry.

This is a statement about the seven cyclic face labels. It does **not** make the seven-cycle incidence equal to the Fano incidence matrix, and it does not turn the fold into a cellular map from the bipyramid 2-complex to the Fano plane. The already established Fano–bipyramid operators (including the face fold and the edge-cochain operator) remain distinct typed maps.

## Coboundary null control

For any local displacement potential \(d_v=c_v(\tau)-c_v(0)\), define
\[
\eta(v,w)=d_w-d_v.
\]
Then \(\eta=\delta d\), so its sum around every oriented closed face boundary is zero. Consequently BARYCENTER-GRADIENT-001 alone creates no nonzero Burgers circulation or teleparallel torsion. A nonzero torsion claim requires an independently specified connection-covariant development/transport rule and its holonomy; it cannot be inferred from the ordinary coboundary.

## Relation to existing repository results

- T218 / PR #1145: global finite-landmark susceptibility law and Q6 barycentric subdivision.
- T219 / PR #1146: relative barycentric dual blocks and exact local covariance projector.
- T365–T368 / PRs #1909–#1914: Singer-equivariant bipyramid/Fano folding, edge operator, incidence-graph homology and integral kernel.
- T369–T373 / PRs #1915–#1919: Q6-state expansion to Heawood and normalized graph-Laplacian intertwining, explicitly distinct from cubical Hodge theory.
- T378 (this note): Euclidean regular-bipyramid specialization of the inherited barycentric-gradient law.

## Epistemic status

- **PROVED analytically:** global and local covariance formulas above, under the stated regular Euclidean model and equal face-area weights.
- **EXACT_CONSTRUCTION:** north-south fold on the seven cyclic face labels; its vertical variance loss is \(h^2/9\).
- **NUMERIC_REGRESSION:** the accompanying standard-library script checks the formulas at floating-point precision for a sample \((R,h)\).
- **NOT CLAIMED:** a Fano-incidence identification, a Heawood/bipyramid graph isomorphism, a Q6 cellular Hodge intertwiner, nonzero torsion, or a Bochner–Weitzenböck theorem.
