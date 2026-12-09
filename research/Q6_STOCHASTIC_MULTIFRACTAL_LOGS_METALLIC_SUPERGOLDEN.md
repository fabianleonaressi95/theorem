# Stochastic multifractal log-scale algebra for metallic and supergolden sections

**Status:** finite stochastic construction and regression specification. The
section arrays are explicit inputs supplied by a caller; this module does not
invent metallic or supergolden geometric constants, nor does it identify a
random sample with a physical realization.

## 1. Why randomness acts on logarithms

For each supplied section/family (a) and direction (j), let
(r_{a,j}=L_{a,j}/L_*>0) and (ell_{a,j}=\log r_{a,j}). A seeded random
integer vector (c=(c_a)\in\mathbb Z^n\), sparse when desired, generates

\[
\ell_{\omega,j}=\sum_a c_{\omega a}\ell_{a,j},
\qquad
r_{\omega,j}=\exp(\ell_{\omega,j})
             =\prod_a r_{a,j}^{c_{\omega a}}.
\]

This single rule realizes the requested operations without leaving the
logarithmic representation:

- addition: \(\ell_a+\ell_b\) corresponds to \(r_a r_b\);
- subtraction: \(\ell_a-\ell_b\) corresponds to \(r_a/r_b\);
- integer multiplication: \(k\ell_a\) corresponds to \(r_a^k\);
- signed sparse combinations mix products, quotients and powers.

The original sections remain separately named and recoverable through the
coefficient vector. There is no averaging of the paired anisotropic triplets.

## 2. Admissibility and integrity

The implementation in `scripts/q6_logscale_stochastic_ensemble.py`:

1. accepts positive, finite, same-dimensional section arrays;
2. uses `numpy.random.default_rng(seed)` for reproducibility;
3. samples integer coefficients, optionally limiting the number of active
   sections;
4. computes the combination as a matrix product in log space;
5. reconstructs scales with the exponential map, guaranteeing positivity;
6. when contraction is required, **rejects** draws unless every directional
   logarithm is negative.

It never clips a log value, rescales a triplet, replaces anisotropy by a mean,
or silently changes a source section. Rejection rather than clipping is
important: clipping would create artificial atoms at the boundary and distort
the multifractal distribution. If too few contractions are found, the
sampler raises an error and asks the caller to alter the coefficient range or
admissibility constraint explicitly.

## 3. Coupling to the Q6 Cartan connection

For a generated edge scale, the existing independent rotational connection
can be evaluated with

\[
\Omega_{\omega,e}
=\exp\!\left(\epsilon_e\kappa\ell_{\omega,e}
[m_{a(e)}]_\times\right),
\qquad
\delta_{\omega,e}
=\epsilon_e L_*e^{\ell_{\omega,e}}m_{a(e)}.
\]

The axis assignment (a(e)), orientation convention, and 3+3 base/fibre
pairing remain fixed by the Q6 reconstruction. Randomness changes the
logarithmic scale only; it does not randomly relabel the frame or connection.
The existing face audit can then be applied to each generated realization
after mapping the generated directional scales to the relevant edge family.

## 4. What this establishes and what remains open

The tests establish deterministic reproducibility for a fixed seed, exact
log-product reconstruction to floating-point tolerance, positivity,
optional contraction, signed coefficients, sparsity, rejection of
invalid input, SO(3) orthogonality/determinant and exact reverse-link
inversion, plus oriented coframe reconstruction. They do **not** establish a universal multifractal spectrum,
a probability law derived from material physics, or persistent nonzero Cartan
torsion for every random realization.

The next audit should report, over a declared seed ensemble, the empirical
distribution of pressure roots / generalized dimensions and the proportion
of realizations with nonzero facewise torsion. The zero-torsion locus must be
measured rather than excluded by construction. Metallic and supergolden
families must be supplied with their actual section data and provenance.
