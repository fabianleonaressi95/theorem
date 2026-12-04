# Q6-D5 replica-exchange HMC / TI follow-up

**Status: exploratory implementation; not a certified Wilson fibre-sum evaluation.**

## Why this follow-up exists

The merged periodic-HMC pilot (PR #854) is executable, but its CI artifact is not statistically adequate for a numerical claim. It used two chains, 120 retained samples, five beta values and 80 burn-in transitions. The reported minimum chain ESS was approximately 2.44--5.89, while both chains had 100% acceptance. The trapezoidal estimate was
\[
\log I_{\rm scaled}(2)=-272.55.
\]
The exact vacuum lower bound is
\[
\log I_{\rm scaled}(2)\geq192\log(e^{-2}I_0(2))\simeq-225.79.
\]
The discrepancy is a rejection criterion for this pilot estimate, not evidence against the exact identity. Near-unit acceptance together with tiny ESS indicates that the sampler's trajectory length / exploration is inadequate for this diagnostic.

## Replica exchange

This follow-up implements independent replica ladders at uniformly spaced couplings
\[
0=\beta_0<\cdots<\beta_{R-1}=\beta_{\max},
\qquad
\pi_{\beta_r}(\theta)\propto
\exp\{\beta_r[\sum_e\cos((T\theta)_e)-192]\}.
\]
Each replica receives a periodic-HMC update. Neighbouring states are exchanged with the exact Metropolis ratio
\[
\alpha_{i,i+1}=\min\!\left(1,
\exp\{(\beta_i-\beta_{i+1})(S(\theta_{i+1})-S(\theta_i))\}\right),
\quad
S(\theta)=\sum_e\cos((T\theta)_e)-192.
\]
Adjacent swap bonds alternate even/odd. The TI derivative identity remains exact; its numerical estimate remains empirical.

## Diagnostics and acceptance gates

The report records per-beta observable means, between-ladder standard errors, minimum chain ESS, local HMC acceptance and per-bond swap rates. A successful CI run only establishes implementation and toy-model validation. It does not establish Q6 mixing.

A Q6 numerical estimate must remain **rejected** unless:
- ESS is adequate at every beta and increases under longer runs;
- independent ladders agree within their uncertainty;
- swap rates show communication across the ladder (not merely local acceptance);
- estimates are stable under burn-in, step-size, replica-count and beta-grid refinement;
- the exact vacuum lower bound is respected.

No automatic promotion of an underresolved estimate to a reported Wilson weight is permitted.
