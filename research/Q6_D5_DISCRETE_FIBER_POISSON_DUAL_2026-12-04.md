# Q6→D5 discrete fiber: Skellam probability identity supplement

**Status: exact reformulation; no new Q6 numerical evaluation.**  
Date: 2026-12-04  
Baseline: issue #84 and the existing exact annihilator-torus treatment in `docs/Q6_D5_WILSON_FIVE_TORUS_MARGINAL.md`.

## 1. Scope and non-duplication

The exact annihilator-torus formula, its Smith-normal-form component analysis, the connected 68-torus result for the Q6 lattice, and the scaled scrambled-Sobol proposal are already documented in `docs/Q6_D5_WILSON_FIVE_TORUS_MARGINAL.md`. The saturated rank-124 kernel and global factorial Bessel majorants are already implemented in `src/rgs_q6_d5_saturated_kernel_bounds.py` and `src/rgs_q6_d5_fiber_bessel_majorant.py`.

This note adds one exact probabilistic interpretation of the same discrete marginal. It does not claim a new torus reduction or a computed value.

## 2. Exact Skellam probability identity

Let \(\Lambda\subset\mathbb Z^{192}\) be the rank-124 edge-flux fiber lattice and let \(x\in\mathbb Z^{192}\) be a representative. The exact positive fiber marginal is

\[
W_\beta(x)=\sum_{\ell\in\Lambda}
\prod_{e=1}^{192}\frac{I_{|x_e+\ell_e|}(\beta)}{I_0(\beta)},
\qquad \beta>0.
\]

Let \(N_e^+,N_e^-\) be independent Poisson variables of mean \(\beta/2\), independently for each edge, and define the Skellam variables \(X_e=N_e^+-N_e^-\). Their probability mass function is

\[
\Pr(X_e=n)=e^{-\beta}I_{|n|}(\beta).
\]

Therefore, with \(X=(X_1,\ldots,X_{192})\),

\[
\boxed{
W_\beta(x)=
\left(\frac{e^\beta}{I_0(\beta)}\right)^{192}
\Pr\{X-x\in\Lambda\}.
}
\]

**Proof.** Expand the event probability over its disjoint lattice points:
\[
\Pr\{X-x\in\Lambda\}
=\sum_{\ell\in\Lambda}\Pr(X=x+\ell)
=e^{-192\beta}\sum_{\ell\in\Lambda}
\prod_e I_{|x_e+\ell_e|}(\beta).
\]
Multiplication by \((e^\beta/I_0(\beta))^{192}\) gives the stated identity.

The identity is exact for every \(\beta>0\), every integer representative \(x\), and the complete lattice \(\Lambda\). It is equivalent to the Bessel fiber sum, not an approximation.

## 3. Computational interpretation

This representation suggests importance-sampling and rare-event methods, but it does not by itself solve the numerical problem. In particular:

- Naive iid Skellam sampling estimates a lattice-membership probability that may be extremely small.
- A zero-hit simulation is not evidence that \(W_\beta(x)=0\); strict positivity is already proved by the positive Bessel coefficients.
- Any estimator must report the proposal distribution, likelihood ratio, effective sample size, independent replication/scramble information, and a valid uncertainty interval.
- The exact annihilator-torus integral remains the deterministic Fourier-dual route. The Skellam identity supplies an independent probabilistic cross-check, not a replacement for certified quadrature.
- The existing global factorial majorant remains a rigorous upper bound, but not a narrow enclosure unless its numerical value is useful at the selected cutoff.

A practical next experiment is a small-dimensional toy lattice for which direct enumeration, the annihilator integral, and the Skellam event probability can all be compared. Only after that validation should a rare-event estimator be attempted on Q6.

## 4. Epistemic ledger

| Statement | Status |
|---|---|
| Skellam probability identity | Exact theorem, proof above |
| Existing annihilator-torus identity | Already established in `docs/Q6_D5_WILSON_FIVE_TORUS_MARGINAL.md` |
| Saturated rank-124 kernel and factorial global tail | Already implemented; see issue #84 |
| Actual Q6 value of \(W_\beta(x)\) with certified error | Open |
| Efficient certified Q6 quadrature / rare-event estimate | Open |
| Gaussian Schur integral equals exact discrete sum | Not claimed; requires a controlled asymptotic theorem |
| Physical coupling, \(\alpha\), Wyler/Pellis normalization, 3+1D limit | Open |

The underlying complex remains the original cubical Q6 2-skeleton, not the separate D4-orbit complex.
