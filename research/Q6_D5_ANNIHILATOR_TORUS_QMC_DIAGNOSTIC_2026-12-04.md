# Q6-D5 annihilator-torus QMC: rare-event diagnostic

**Date:** 2026-12-04  
**Status:** exact torus identity; randomized-QMC experiment is underresolved and must not be used as a fibre-sum estimate.

## Exact structure

The saturated rank-124 edge-flux lattice has Smith invariants
\[
d_1=\cdots=d_{124}=1.
\]
Thus its annihilator is a connected torus \(H\cong\mathbb T^{68}\). The SNF right transform has maximum absolute entry 2 in the audited instance. Only the 68 free coordinates are active; the 124 unit-invariant coordinates are fixed at zero. The Sobol sampler has therefore been reduced from a nominal 192D construction with 124 unused coordinates to a genuine 68D net.

For the zero quotient class, the exact Fourier/Haar identity is
\[
W_\beta(0)=\int_H \prod_{e=1}^{192}
\frac{e^{\beta\cos x_e}}{I_0(\beta)}\,d\mu_H(x).
\]
After removing the constant scale, the sampled amplitude is
\[
A_\beta(x)=\exp\!\left(\beta\left(\sum_e\cos x_e-192\right)\right),
\qquad 0<A_\beta\leq1.
\]
Since the Bessel Fourier coefficients are positive and the vacuum term equals one,
\[
W_\beta(0)\geq1.
\]
Consequently the scaled Haar integral must satisfy the exact lower bound
\[
\int_H A_\beta(x)\,d\mu_H(x)
\geq \left(e^{-\beta}I_0(\beta)\right)^{192}
=\operatorname{ive}(0,\beta)^{192}.
\]
This is an a-posteriori sanity check that any numerical integral estimate must pass.

## Reproducible QMC observations at beta=2

| Run | points per scramble | scrambles | raw reconstructed W estimate | relative across-scramble SE | vacuum bound |
|---|---:|---:|---:|---:|---|
| smoke | 256 | 4 | \(1.6851\times10^{-47}\) | 0.8356 | violated |
| refinement | 16,384 | 8 | \(1.1484\times10^{-34}\) | 0.99998 | violated |

For the refinement run, the scaled sample mean is \(9.9845\times10^{-133}\), while the exact scaled lower bound has logarithm \(-225.79324\). The QMC mean is therefore about 34 orders of magnitude below the mandatory lower bound. The code now flags this case as UNDERRESOLVED_QMC_ESTIMATE_VIOLATES_EXACT_VACUUM_LOWER_BOUND and suppresses the reconstructed estimate instead of presenting it as a valid result.

The across-scramble standard error is empirical, not a deterministic integration-error bound. The fact that the estimate violates an exact lower bound is decisive evidence that this uniform-measure Sobol run has not resolved the dominant contribution. Increasing the sample count from 256 to 16,384 did not cure the problem.

## Computational conclusion

- Exact: Fourier/Haar representation, connected 68-torus, 124 unit Smith invariants, active Sobol dimension 68, and the vacuum lower bound.
- Numerical: the two randomized-QMC runs above, including their empirical replicate dispersion.
- Negative result: direct uniform-Haar scrambled Sobol at beta=2 is severely underresolved at these budgets.
- Not evaluated: the full rank-124 Wilson fibre sum.
- Not claimed: a certified interval, a Gaussian/Schur identity, a Hua/Bergman identification, or a physical 3+1D limit.

The next computational route should target the tilted measure rather than sample uniform Haar and hope to hit the high-weight region. A candidate is thermodynamic integration:
\[
\log I(\beta)=\int_0^\beta
\mathbb E_t\!\left[\sum_e\cos x_e-192\right]dt,
\quad
I(\beta)=\int_H A_\beta(x)\,d\mu_H(x),
\]
with validated mixing diagnostics for periodic HMC or replica exchange. This is a proposed numerical strategy, not yet implemented or certified.