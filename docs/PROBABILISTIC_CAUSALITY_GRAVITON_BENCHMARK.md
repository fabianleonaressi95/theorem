# Probabilistic causal structure — thermal graviton benchmark

**Status: NUMERICAL BENCHMARK OF A PUBLISHED FORMULA; NOT A Q6 DERIVATION.**

## Continuum reference

Cintia, Piazza and Ramos, *Probabilistic Causality from Graviton Fluctuations*,
accepted in **Physical Review D** (2 November 2026), DOI
[10.1103/v7p6-qcq3](https://doi.org/10.1103/v7p6-qcq3), obtain for the thermal
graviton contribution at large elapsed time:

\[
\operatorname{Var}(\delta x)=\frac{4G_N Tt}{3},
\qquad
\sigma_{\delta x}=\sqrt{\frac{4G_N Tt}{3}}.
\]

The formula uses natural units \(c=\hbar=k_B=1\). Its dimensions are
consistent: \([G_N]=L^2\), \([T]=L^{-1}\), and \([t]=L\), so the variance
has dimension \(L^2\). Variance is linear in temperature and elapsed time;
standard deviation grows as \(\sqrt{t}\).

## Executable audit

Run:

    python scripts/audit_probabilistic_causality_gravitons.py
    python -m pytest -q tests/test_probabilistic_causality_gravitons.py

The script evaluates the target variance and samples its zero-mean Gaussian
effective displacement distribution. It compares sample and target variance
using a conservative six-standard-error tolerance and reports a reproducible
seed. This validates the implementation and sampling only. It does not
reproduce the underlying perturbative QFT calculation or independently
establish the published formula.

## Physical scope

The source calculation studies a massless scalar minimally coupled to
perturbative Einstein gravity around Minkowski spacetime, with a relational
proper-time/geodesic dressing tied to an observer prescription. The commutator
becomes operator-valued in the fluctuating metric. The thermal state yields
the finite late-time contribution above. The universal vacuum contribution
is ultraviolet divergent in the calculation and is not included here.

This is not evidence for superluminal signalling, reversal of cause and effect,
or violation of operational causality. The black-hole/information-paradox
discussion is a proposed application, not a demonstrated black-hole solution.

## RGS–PSU–Q6 research bridge: staged open programme

1. **Continuum baseline (this audit):** preserve the coefficient \(4/3\),
   natural-unit convention, thermal-only scope and observer dressing.
2. **Discrete kinematics (OPEN):** define a Lorentzian discrete complex, a
   coframe, an observer worldline and a discrete relational proper-time
   dressing. Euclidean graph distance alone is insufficient.
3. **Discrete dynamics (OPEN):** specify the graviton-like perturbation and
   its state/covariance; derive the retarded scalar response and dressed
   commutator instead of imposing a Gaussian displacement by hand.
4. **Continuum limit (OPEN):** establish convergence of the discrete
   covariance/commutator to the continuum expression, including coefficient
   \(4/3\) and its regime of validity.
5. **Independent connection and torsion (OPEN):** compare a torsion-free
   connection with a specified independent connection and matter coupling.
   Torsion is not automatically equivalent to causal uncertainty.
6. **Sakharov/SUSY extension (HYPOTHESIS):** only after the previous steps,
   compute the induced effective gravitational action from the microscopic
   spectrum. Supertraces and boson/fermion cancellations require an explicit
   spectrum and regulator; a formal SUSY label is not sufficient.

## Epistemic boundary

The script and tests validate software arithmetic and sampling against an
already-published target formula. They do not derive a Q6/PSU continuum limit,
identify a physical graviton bath in the RGS model, or establish a wormhole
or black-hole interpretation.
