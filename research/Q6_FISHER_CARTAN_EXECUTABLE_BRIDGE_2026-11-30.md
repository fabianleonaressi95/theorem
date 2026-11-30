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

## CI-verified numerical result (2026-11-30)

The focused Q6 Cartan workflow completed successfully on commit `ffb12390817fab2c5fa126e4d5ffe53665ee8f29` (GitHub Actions run [46470136585](https://github.com/fabianleonaressi95/theorem/actions/runs/46470136585)). The four dedicated `unittest` cases passed, and the audit command completed with all eight checks true.

For the declared tilt
[
\theta=(0.20,-0.13,0.17,0.09),
]
the Fisher eigenvalues are
[
(0.24668317995188052,;0.2491896422397294,;
0.2495674138757044,;0.24984338009596735).
]
Thus this particular finite statistical family has rank four and a positive-definite Fisher matrix. At the uniform point, the computed matrix agrees with (\frac14 I_4) to residual (2.27\times10^{-16}).

The (4\times2) response matrix (rows: four natural parameters; columns: holonomy-trace defect and torsion Minkowski square) is
[
\begin{pmatrix}
-0.1260042844 & -0.0080177548\\
-0.1052417118 & -0.0078205402\\
 0.0153941531 &  0.0294720221\\
 0.0169259330 & -0.0876904242
\end{pmatrix}.
]
Its maximum absolute discrepancy from central finite differences is (4.804\times10^{-10}). The face diagnostics are Lorentz-gauge invariant in the dedicated test.

The full machine-readable output is stored at `results/json/q6_fisher_cartan_bridge_2026-11-30.json`.

These results validate only the finite Q6 exponential-family/Fisher–Cartan response calculation on the existing T163/T169 carrier. They do **not** derive a Schwarzschild radial metric, mass, lapse, horizon, or Kruskal extension.
