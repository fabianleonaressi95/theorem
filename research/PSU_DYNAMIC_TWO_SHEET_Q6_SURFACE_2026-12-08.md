# PSU–Anti-Twin: dynamical two-sheet Q6 surface action (effective ansatz)

**Status:** MODEL / CONDITIONAL. This PR adds an evaluable finite-dimensional action ansatz. It does not derive the action from a microscopic PSU theory and does not claim a Sakharov or Bekenstein–Hawking result.

## 1. Physical motivation

The Q6 surface is no longer treated as a fixed metric support. Each sheet has a time-dependent embedding
\[
X_s(t):V(Q6)\to\mathbb R^3,\qquad s=+,-,
\]
on the 480-triangle refinement. The induced triangle areas are
\[
A_{s,t}=\frac12\left|
(X_{s,j}-X_{s,i})\times(X_{s,k}-X_{s,i})
\right|.
\]
Thus the total discrete area
\[
A_s(t)=\sum_{t=1}^{480}A_{s,t}(t)
\]
can change continuously as the embedding evolves. A topological triangulation is fixed while its metric geometry is dynamical.

For a planar Euclidean square of side \(a\), either diagonal has length \(a\sqrt2\), and its two triangle areas sum to \(a^2\). For a non-planar quadrilateral, the two diagonal choices need not have the same total area; that difference is a geometric observable, not an algebraic contradiction.

## 2. Effective Lagrangian

Let \(W_{s,t}\in\{\pm1\}\) be triangle holonomies obtained from the Q6 link variables. Diagonal links are derived, not independent. Define lumped vertex areas
\[
A^{\rm dual}_{s,v}=\frac13\sum_{t\ni v}A_{s,t}.
\]
The implemented ansatz is
\[
L=K-V,
\]
\[
K=\frac{\rho}{2}\sum_{s,v}A^{\rm dual}_{s,v}|\dot X_{s,v}|^2,
\]
\[
V=\sigma\sum_{s,t}A_{s,t}
+\lambda\sum_{s,t}A_{s,t}\frac{1-W_{s,t}}2
+\frac{\kappa}{2}\sum_v\bar A^{\rm dual}_v
|X_{+,v}-X_{-,v}|^2,
\]
where \(\bar A^{\rm dual}_v=(A^{\rm dual}_{+,v}+A^{\rm dual}_{-,v})/2\). The coefficients are nonnegative phenomenological parameters. Their dimensions and values must be fixed by a microscopic theory or a calibration prescription.

The model returns the sheet angular momenta
\[
\mathbf J_s=\sum_v
(X_{s,v}-X_{s,\mathrm{cm}})\times
\rho A^{\rm dual}_{s,v}\dot X_{s,v}.
\]
It also returns the instantaneous areas, kinetic energy, inter-sheet energy and Lagrangian.

## 3. What the model does and does not say about rotation

The code computes angular momentum from an embedding and its velocity; it does not manufacture rotation. With rotationally invariant potentials and no external torque, total angular momentum is conserved. A solution starting with zero total angular momentum cannot acquire nonzero total angular momentum in isolation. Relative counter-rotation of the sheets can occur while total angular momentum remains zero, but it requires a dynamical mechanism and initial data or an instability that produces opposite sheet momenta.

Therefore the hypothesis “PSU–Anti-Twin exchange generates rotation” is a target for deriving the coupled equations and studying stability, not a result of this evaluator. The current action contains no explicit antisymmetric gyroscopic term or derived torque law.

## 4. Relation to Sakharov induced gravity

The present code evaluates a classical discrete membrane-like action. It does **not** integrate out Q6 variables. A Sakharov test requires a background spacetime/tetrad and a regulated effective action
\[
\Gamma[g]=S_{\rm bare}[g]+\frac12\operatorname{Tr}\log\mathcal O[g]+\cdots,
\]
then a controlled derivative expansion whose curvature coefficient can be extracted. The current finite graph has no established 4D Lorentzian continuum map, so no \(G_{\rm eff}\) or Einstein–Hilbert term is claimed.

## 5. Relation to horizon entropy

The geometric area is now dynamical, but the state count is not yet proportional to it. The exact cubical gauge quotient has \(2^{129}\) admissible flux configurations; that count is independent of the embedding area in this model. A Bekenstein–Hawking result would require an area-dependent constraint/measure or a derived density of states and a physical calibration of the elementary area.

## 6. Tests

Tests cover:
- \(a\sqrt2\) diagonal and exact reconstruction of a planar unit-square area;
- continuous area scaling under a uniform embedding rescaling;
- positive inter-sheet separation energy;
- nonzero angular momentum for prescribed rigid rotation;
- rejection of degenerate triangles.

These tests validate the implementation of the stated ansatz, not the physical PSU hypothesis.
