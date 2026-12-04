# Q6-D5 periodic HMC / thermodynamic-integration pilot

**Status:** implementation and toy validation are submitted for CI; the Q6 run is an empirical pilot, not a certified fibre-sum evaluation.

## Geometry and target

The Smith transform of the saturated rank-124 fibre lattice gives
\[
H\simeq\mathbb T^{68},\qquad x=T\theta\pmod{2\pi},
\]
where \(T\in\mathbb Z^{192\times68}\) is the last 68 columns of the Smith right transform. The target at coupling \(t\) is
\[
\pi_t(\theta)\propto
\exp\left[t\left(\sum_{e=1}^{192}\cos((T\theta)_e)-192\right)\right].
\]
The potential and gradient are
\[
U_t(\theta)=t\left(192-\sum_e\cos((T\theta)_e)\right),\qquad
\nabla U_t=tT^T\sin(T\theta).
\]

## Metric preconditioning

The local Hessian at the aligned configuration is \(tG\), with
\[
G=T^TT.
\]
The HMC mass matrix is set to \(M=G\), so the small-oscillation frequencies are approximately equal in the whitened coordinates. This is a local preconditioner, not a claim that the global target is Gaussian or unimodal. The torus wrapping is performed after every position update.

## Thermodynamic integration

For
\[
I(t)=\int_H\exp\left[t\left(\sum_e\cos x_e-192\right)\right]d\mu_H,
\]
the identity
\[
\frac{d}{dt}\log I(t)
=\mathbb E_t\left[\sum_e\cos x_e-192\right]
\]
is exact. The first HMC pilot exposed severe autocorrelation and a violation of the exact lower bound, so its numerical TI estimate is rejected. The replacement uses parallel tempering: each independent ladder contains replicas at an increasing beta grid, HMC updates each replica, and adjacent configurations are exchanged with Metropolis probability based on the exact log-target ratio. Independent ladders provide between-chain TI dispersion.

The replica-exchange module reports per-temperature HMC acceptance, adjacent-swap acceptance, minimum ESS, independent-ladder TI estimates and their between-ladder standard error, plus the exact independent-edge Bessel lower bound. A deterministic guard rejects an estimate below that bound. Passing the guard is necessary but not sufficient evidence of convergence.

## Validation and limitations

A two-edge one-dimensional toy model has \(T=(1,1)^T\), so its exact marginal is proportional to \(e^{2t\cos\theta}\) and
\[
\mathbb E_t[\cos\theta]=I_1(2t)/I_0(2t).
\]
The tests compare HMC against this closed-form Bessel ratio, check the analytic gradient by finite differences, and exercise the TI diagnostic.

**Not claimed:** a certified MCMC error, a rigorous mixing-time bound, a certified TI quadrature error, or a numerical evaluation of the complete rank-124 Wilson fibre sum. Replica exchange is implemented and toy-tested, but Q6 mixing, ladder spacing, swap efficiency, and beta-grid refinement remain empirical questions. A Q6 pilot should be accepted only after independent-chain agreement, adequate ESS, stable acceptance/energy errors, and grid/burn-in/step-size sensitivity have been demonstrated.


## Q6-D5 empirical refinement record

The first parallel-tempering pilot (7 temperatures, 3 ladders, 120 retained sweeps) failed the exact lower-bound guard: its scaled log-TI estimate was approximately -273.04, versus the exact lower bound -225.79. Its minimum ESS was 2.46 and minimum adjacent-swap acceptance was 4.5%. This run is rejected.

A second run (13 uniformly spaced temperatures, 3 ladders, 300 retained sweeps, step size 0.12) passed the lower-bound guard, but still had minimum ESS 6.44 and a minimum swap rate of 2%. It is also insufficient.

A targeted 18-temperature schedule concentrated around beta 0.45–0.75 improved the third pilot:
- scaled log-TI estimate: -140.443;
- exact lower bound: -225.793 (guard passes);
- between-ladder standard error: 0.767;
- minimum ESS: 14.92;
- minimum adjacent-swap acceptance: 21.7%;
- HMC local-update acceptance: 94.8% minimum.

The targeted ladder removes the severe swap bottleneck, but the minimum ESS remains low and the estimate is not certified. A longer retained run is therefore being tested before any numerical value is promoted. The CI green status establishes execution and toy-test correctness only; it does not certify the Q6 integral.


The longer 18-temperature run (1,200 retained sweeps per ladder, 600 burn-in, three independent ladders) improved the diagnostics further:
- scaled log-TI estimate: -140.905;
- exact lower bound: -225.793 (guard passes);
- between-ladder standard error: 0.051;
- minimum ESS: 58.17;
- minimum adjacent-swap acceptance: 23%;
- minimum local-update acceptance: 95.9%.

The 300-sweep and 1,200-sweep estimates differ by about 0.46 log units; the latter's between-ladder standard error is much smaller. This is encouraging but does not establish a certified error. A denser 28-temperature schedule is now being run to check beta-grid sensitivity. The minimum ESS of 58 remains a reason to keep the result provisional.


The first 28-temperature refinement (1,200 retained sweeps, three ladders, independent seed) also passed the exact lower-bound guard:
- scaled log-TI estimate: -141.342;
- between-ladder standard error: 0.127;
- minimum ESS: 174.2;
- minimum adjacent-swap acceptance: 21.3%;
- minimum local-update acceptance: 96.1%.

Its estimate differs from the 18-temperature run (-140.905) by about 0.437, larger than the combined reported between-ladder standard errors. Therefore beta-grid/Monte-Carlo stability is **not yet demonstrated**. The 28-temperature run is being lengthened to separate quadrature sensitivity from residual sampling error; neither estimate is being promoted as the final Wilson weight.


An additional same-sample quadrature comparison can be made from the 28-temperature run itself: selecting the 18 nodes of the previous schedule from the 28-node observable table gives a coarse-grid trapezoid of -141.233, versus -141.342 on all 28 nodes. The same-run refinement shift is -0.109, within the reported between-ladder standard error 0.127. This is a more controlled quadrature check than comparing independent runs, but it remains an empirical estimate and does not address all MCMC bias.


The final longer 28-temperature run (2,400 retained sweeps, 1,200 burn-in, three independent ladders) gives:
- scaled log-TI estimate: -141.248;
- exact lower bound: -225.793 (guard passes);
- between-ladder standard error: 0.122;
- minimum ESS: 157.88;
- minimum adjacent-swap acceptance: 23.17%;
- minimum local-update acceptance: 95.97%.

The 1,200- and 2,400-sweep 28-node estimates differ by 0.093, below their combined reported between-ladder uncertainty. On the same 2,400-sweep sample, the 18-node subset gives -141.187 versus -141.248 on all 28 nodes, a quadrature shift of 0.061, also below the reported standard error. These are positive empirical stability checks. The provisional numerical estimate is therefore around
\[
\log I_{\mathrm{scaled}}(2)\approx -141.25,
\]
but it remains an MCMC/TI estimate, not a rigorous bound or certified Wilson fibre sum. No exact evaluation of the rank-124 integer fibre sum is claimed.
