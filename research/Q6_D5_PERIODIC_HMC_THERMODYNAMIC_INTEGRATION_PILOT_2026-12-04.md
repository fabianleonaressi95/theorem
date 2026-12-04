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
