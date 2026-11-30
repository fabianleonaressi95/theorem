# Executable Q6 Fisher–Cartan bridge (T163/T169)

**Status:** finite-carrier numerical audit; not a continuum gravity result.

## Implemented model

The code reuses the already existing T163 Lorentzian cut-project coordinates and T169 finite (SL(2,\mathbb C)) edge links. It does not construct another time axis, lapse, tetrad, or cut-project map.

For the 64 projected vertex coordinates (X_v\in\mathbb R^{1,3}), the finite exponential family is
[
p_v(\theta)=\frac{e^{\theta_\mu X_v^\mu}}{Z(\theta)},\qquad
g^F_{\mu\nu}=\operatorname{Cov}_{p_\theta}(X^\mu,X^\nu).
]
The four natural parameters are dimensionless. Although the (X_v) are the coordinates of the existing Lorentzian chart, the Fisher covariance is positive definite on identifiable parameter directions; it is **not** identified with the Lorentzian metric.

At (	heta=0), the 64 Q6 vertices are uniform. Since the T163 frame rows are orthonormal and the six bits are independent Bernoulli(1/2),
[
g^F(0)=\frac14 I_4.
]
This is an exact baseline check.

## Cartan observables and response

For each of the 240 square faces, the implementation computes:
- the face Lorentz holonomy (H_f), with conjugacy-invariant trace defect (\operatorname{tr}(H_f)-4);
- the developed face torsion vector (\tau_f), with Lorentz-invariant signed norm (\tau_f^T\eta\tau_f).

Face values are averaged over the 15 incident square faces at each vertex to obtain two vertex observables (O_A(v)). The exponential-family identity then gives
[
\frac{\partial}{\partial\theta_\mu}\mathbb E_\theta[O_A]
=\operatorname{Cov}_\theta(X^\mu,O_A).
]
This produces a (4\times2) Fisher–Cartan response matrix. Its analytic entries are checked against central finite differences. A separate local-gauge test checks invariance of the face trace and torsion Minkowski square under the T169 (SL(2,\mathbb C)) gauge action.

## Reproduction

```bash
python -m audits.q6_fisher_cartan_bridge
pytest -q tests/test_q6_fisher_cartan_bridge.py
```

The test suite checks probability normalization, the exact uniform Fisher baseline, full-rank positive Fisher information at a nonzero tilt, analytic/finite-difference response agreement, and Lorentz-gauge invariance of the finite Cartan diagnostics.

## Interpretation boundary

The holonomy trace defect and torsion Minkowski square are finite-lattice Cartan diagnostics. They are not continuum Ricci or Kretschmann scalars. The audit does not derive a radial areal coordinate, Schwarzschild mass/lapse, Schwarzschild exterior, or Kruskal extension. Those require a resolved/refined spacetime carrier and a dynamical radial/causal solution. T163's branched 4-complex obstruction remains explicit.

**Epistemic label:** `NUMERICALLY_VERIFIED` for the stated finite-carrier identities and tests only; `OPEN` for Fisher-induced gravity, Schwarzschild matching, and Kruskal regularity.
